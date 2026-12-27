# Day 10 - Schema handling
# Schema = column list + type each column.
# Enforcement strict: new file extra/missing/wrong type fails, table unchanged.
# Evolution: new column added, old rows null, new rows value.
# Rescued data: bad value saved _rescued_data JSON, row not lost.
# Add column safe. Rename/drop breaking downstream code.

from pyspark.sql.functions import col, lit

# Old claims: claim_id, member_id, claim_amount, status
# New file extra plan, claim 5 amount abc bad.
# Evolution write:
# new_df.write.format("delta").mode("append").option("mergeSchema", "true").saveAsTable("claims")

# SQL add column:
# ALTER TABLE claims ADD COLUMNS (plan STRING);

# DataFrame typed null column:
# result = claims.withColumn("plan", lit(None).cast("string"))

# Rename DataFrame column:
# result = df.withColumnRenamed("status", "claim_status")
# Alias select expression:
# result = df.select(col("status").alias("claim_status"))

# Rescued example:
# 5, 103, null, PAID, Silver, {"claim_amount":"abc"}
