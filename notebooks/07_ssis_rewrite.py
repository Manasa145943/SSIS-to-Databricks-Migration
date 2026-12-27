# Day 7 - SSIS rewrite test
# Lookup = join, Derived Column = withColumn, Conditional Split = filter,
# Aggregate = groupBy + agg, latest row = row_number window.

from pyspark.sql import Window
from pyspark.sql.functions import col, coalesce, lit, count, sum, row_number

inner = claims.join(members, on="member_id", how="inner")   # 7 rows
left = claims.join(members, on="member_id", how="left")     # 8 rows
anti = claims.join(members, on="member_id", how="left_anti")  # claim 8

result = claims.withColumn("amount_clean", coalesce(col("claim_amount"), lit(0)))
joined = result.join(members, on="member_id", how="inner")
filtered = joined.filter(col("amount_clean") > 0)  # 6 rows

totals = joined.groupBy("member_id").agg(
    count("*").alias("bill_count"),
    sum("amount_clean").alias("total_amount"),
)
# Asha 3 / 350, Ravi 2 / 400, Meena 2 / 75

w = Window.partitionBy("member_id").orderBy(col("claim_date").desc())
latest = claims.withColumn("rn", row_number().over(w)).filter(col("rn") == 1)
