# Day 6 - Window functions
# groupBy: 1 row per person. Window: keep every bill, add new column.
# partitionBy = separate group per person. orderBy = order inside group.

from pyspark.sql import Window
from pyspark.sql.functions import col, coalesce, lit, row_number, rank, dense_rank, lag, lead, sum

# Latest bill per person
w = Window.partitionBy("member_id").orderBy(col("claim_date").desc())
result = claims.withColumn("rn", row_number().over(w))
latest = result.filter(col("rn") == 1)

# rank tie skips next number, dense_rank does not skip
w_amount = Window.partitionBy("member_id").orderBy(col("claim_amount").desc())
result = claims.withColumn("rnk", rank().over(w_amount))
result = result.withColumn("dnk", dense_rank().over(w_amount))

# lag previous amount, lead next amount, date ascending
w_date = Window.partitionBy("member_id").orderBy(col("claim_date").asc())
result = claims.withColumn("prev_amount", lag("claim_amount").over(w_date))
result = result.withColumn("next_amount", lead("claim_amount").over(w_date))

# Running total
w_run = Window.partitionBy("member_id").orderBy("claim_date").rowsBetween(Window.unboundedPreceding, Window.currentRow)
result = claims.withColumn("running_total", sum(coalesce(col("claim_amount"), lit(0))).over(w_run))
