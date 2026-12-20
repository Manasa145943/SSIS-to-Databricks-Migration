# Day 1: DataFrame mental model
# Lazy evaluation, transformations vs actions, schema, explain().
# SSIS analogy: designing a data flow is not executing the package.
#
# Task: keep paid claims case-insensitively, add payable_amount with
# null treated as 0, select final columns, inspect schema and plan.
# Expected: count 3, claim_ids 1/3/4, payable 90.0/45.0/0.0.

from pyspark.sql.functions import col, upper, coalesce, lit

claims = spark.createDataFrame(
    [
        (1, 101, 100.0, "PAID"),
        (2, 102, 250.0, "DENIED"),
        (3, 101, 50.0, "paid"),
        (4, 103, None, "PAID"),
    ],
    ["claim_id", "member_id", "claim_amount", "status"],
)

# Transformations (lazy, each returns a new DataFrame)
filtered = claims.filter(upper(col("status")) == "PAID")
enriched = filtered.withColumn(
    "payable_amount", coalesce(col("claim_amount"), lit(0)) * 0.9
)
result = enriched.select("claim_id", "member_id", "payable_amount")

# Not actions: schema and plan only, no rows processed
result.printSchema()
result.explain()

# Actions: Spark processes rows here
result.show()
print(result.count())
