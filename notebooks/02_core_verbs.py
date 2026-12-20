# Day 2: Core verbs
# select, filter, withColumn, col, lit, when/otherwise, alias.
# SSIS analogy: Derived Column = withColumn,
#               Conditional Split = filter / when().otherwise().
#
# Task: band claims by payable_amount, tag the source system,
# keep HIGH + STANDARD only.
# Expected: claim 1 HIGH, claim 3 STANDARD, claim 4 filtered out.

from pyspark.sql.functions import col, upper, coalesce, lit, when

claims = spark.createDataFrame(
    [
        (1, 101, 100.0, "PAID"),
        (2, 102, 250.0, "DENIED"),
        (3, 101, 50.0, "paid"),
        (4, 103, None, "PAID"),
    ],
    ["claim_id", "member_id", "claim_amount", "status"],
)

result = (
    claims.filter(upper(col("status")) == "PAID")
    .withColumn("payable_amount", coalesce(col("claim_amount"), lit(0)) * 0.9)
    .select("claim_id", "member_id", "payable_amount")
)

result1 = result.withColumn(
    "claim_band",
    when(col("payable_amount") >= 90, "HIGH")
    .when(col("payable_amount") > 0, "STANDARD")
    .otherwise("ZERO_OR_NULL"),
)

result2 = result1.withColumn("source_system", lit("SSIS_MIGRATION_LAB"))

filtered = result2.filter(
    (col("claim_band") == "HIGH") | (col("claim_band") == "STANDARD")
)

final = filtered.select(
    "claim_id", "member_id", "payable_amount", "claim_band", "source_system"
)

final.show()
print(final.count())
