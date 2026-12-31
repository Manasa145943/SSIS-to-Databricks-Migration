"""Day 14: Refactor notebooks into functions, config, logging.

Claims are bills. Members are people list.
Example claims: 1,101,100,PAID; 2,101,50,PAID; 3,101,200,DENIED;
4,102,300,PAID; 5,102,100,paid; 6,103,None,PAID; 7,103,75,DENIED; 8,999,500,PENDING.
Members: 101 Asha Gold; 102 Ravi Silver; 103 Meena Gold; 105 Kiran Bronze.
Refactor cleans code without changing result. Functions reuse logic.
Config avoids hardcoded catalog/schema. Logging saves job history.
SSIS analogy: function reusable package, config parameter/environment.
"""
import logging
from pyspark.sql import DataFrame
from pyspark.sql.functions import col, upper, coalesce, lit, when

logger = logging.getLogger(__name__)

CONFIG = {
    "claims_table": "dev.claims_db.claims",
    "members_table": "dev.claims_db.members",
}

def load_table(spark, table_name: str) -> DataFrame:
    """Read one table by full name and return DataFrame."""
    # table_name input, dev/test/prod config changes, function same.
    logger.info("Loading table %s", table_name)
    return spark.table(table_name)

def paid_claims(df: DataFrame) -> DataFrame:
    """Return only PAID claims ignoring letter case."""
    # upper makes paid -> PAID. Result claims 1,2,4,5,6.
    return df.filter(upper(col("status")) == "PAID")

def amount_band(amount: float) -> str:
    """Return HIGH >=200, MEDIUM >=100, else LOW for one amount."""
    # -> str declares text return. return sends text.
    if amount >= 200:
        return "HIGH"
    elif amount >= 100:
        return "MEDIUM"
    else:
        return "LOW"

def add_amount_band(df: DataFrame) -> DataFrame:
    """Add amount_band column to every claim row."""
    # when chain first true wins. Claim3 HIGH, claim1 MEDIUM, claim2/null LOW.
    return df.withColumn(
        "amount_band",
        when(col("amount") >= 200, "HIGH")
        .when(col("amount") >= 100, "MEDIUM")
        .otherwise("LOW"),
    )

def add_members(claims_df: DataFrame, members_df: DataFrame) -> DataFrame:
    """Keep claims with known member and add member columns."""
    # Inner join removes claim8 member999. Kiran no claim absent.
    return claims_df.join(members_df, on="member_id", how="inner")

def clean_amount(df: DataFrame) -> DataFrame:
    """Replace null amount with zero in amount_clean."""
    logger.info("Cleaning claim amounts")
    result = df.withColumn("amount_clean", coalesce(col("amount"), lit(0)))
    logger.info("Amount cleaning finished")
    return result

# Example pipeline, uncomment in Databricks:
# claims = load_table(spark, CONFIG["claims_table"])
# members = load_table(spark, CONFIG["members_table"])
# result = add_amount_band(clean_amount(add_members(paid_claims(claims), members)))
# result.show()

# USE CASES
# 1. Paid claims report: paid_claims filters PAID for finance report.
# 2. Amount band: add_amount_band categorizes HIGH/MEDIUM/LOW for review queue.
# 3. Dev to prod: CONFIG changes table names, same functions run both environments.
# 4. Known members only: add_members removes unmatched claim999 before totals.
# 5. Null amount: clean_amount makes amount_clean zero for safe sum.
# 6. Scheduled job audit: logging records start/finish/table in job history.
# 7. Testing: small test DataFrame passed to paid_claims, assert claims 1,2,4,5,6.
# 8. Reuse: same clean_amount used bronze-to-silver and silver-to-gold pipelines.
