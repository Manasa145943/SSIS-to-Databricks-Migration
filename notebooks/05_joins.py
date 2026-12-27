# Day 5 - Joins
# claims = bills, members = people list
# inner: matched bills only. left: all bills, blank person if no match.
# left_anti: bills with no person, claims columns only.
# left_semi: people who have bills, each once, members columns only.
# fanout: duplicate person copies bills; count(*) > countDistinct(claim_id).

from pyspark.sql.functions import col, coalesce, lit, count, countDistinct, sum

inner = claims.join(members, on="member_id", how="inner")
left = claims.join(members, on="member_id", how="left")
anti = claims.join(members, on="member_id", how="left_anti")
semi = members.join(claims, on="member_id", how="left_semi")

# Fanout proof: Asha duplicated -> 10 rows, 7 distinct claims, total 1175
joined = claims.join(members_dup, on="member_id", how="inner")
joined.agg(
    count("*").alias("row_count"),
    countDistinct("claim_id").alias("distinct_claims"),
    sum(coalesce(col("claim_amount"), lit(0))).alias("total_amount"),
).show()
