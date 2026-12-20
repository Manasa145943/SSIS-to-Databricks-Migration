# Day 4: Aggregations
# groupBy, agg, count, sum, avg, max, alias, orderBy.
# SSIS analogy: Aggregate transformation = groupBy().agg().
# Filter before agg = WHERE, filter after agg = HAVING.
#
# Q1 paid claims by member: 102 total 400, 101 total 150,
#    103 total 0 with avg/max null.
# Q2 by status: PAID 5/550, PENDING 1/500, DENIED 2/275.
# Q3 HAVING total_amount > 100 keeps members 102 and 101.

from pyspark.sql.functions import col, upper, coalesce, lit, count, sum, avg, max

claims = spark.createDataFrame(
    [
        (1, 101, 100.0, "PAID"),
        (2, 101, 50.0, "PAID"),
        (3, 101, 200.0, "DENIED"),
        (4, 102, 300.0, "PAID"),
        (5, 102, 100.0, "paid"),
        (6, 103, None, "PAID"),
        (7, 103, 75.0, "DENIED"),
        (8, 104, 500.0, "PENDING"),
    ],
    ["claim_id", "member_id", "claim_amount", "status"],
)

# Q1: paid claims grouped by member
paid = claims.filter(upper(col("status")) == "PAID")

by_member = paid.groupBy("member_id").agg(
    count("*").alias("claim_count"),
    sum(coalesce(col("claim_amount"), lit(0))).alias("total_amount"),
    avg("claim_amount").alias("avg_amount"),
    max("claim_amount").alias("max_amount"),
).orderBy(col("total_amount").desc())

by_member.show()

# Q2: all claims grouped by normalized status
by_status = claims.groupBy(upper(col("status")).alias("status_clean")).agg(
    count("*").alias("claim_count"),
    sum(coalesce(col("claim_amount"), lit(0))).alias("total_amount"),
).orderBy(col("total_amount").desc())

by_status.show()

# Q3: HAVING, filter after aggregation
high_value_members = by_member.filter(col("total_amount") > 100)
high_value_members.show()
