# Day 3: Strings, dates, nulls
# trim, upper, regexp_replace, to_date, date_add, datediff,
# coalesce, try_cast, data-quality flags.
# SSIS analogy: a messy flat file where every column lands as text
# and half the rows need cleansing before they can join anything.
#
# Expected dq_status counts: OK=2, BAD_DATE=2, MISSING_NAME=1.
# First matching flag wins.

from pyspark.sql.functions import (
    col, upper, coalesce, when, trim, regexp_replace,
    to_date, date_add, datediff, current_date, expr,
)

messy_members = spark.createDataFrame(
    [
        (101, "  asha rao ", "12/01/2026", "$1,250.00", "(312) 555-0141"),
        (102, "VIKRAM   SHAH", "2026-12-05", "$980", "312.555.0199"),
        (103, "  Meena Iyer", "not-a-date", None, "3125550110"),
        (104, None, "11/30/2026", "$2,000.50", " 312-555-0177 "),
        (105, "arjun patel", "2026-13-40", "abc", ""),
    ],
    ["member_id", "member_name", "enroll_date_raw", "balance_raw", "phone_raw"],
)

cleaned = (
    messy_members
    .withColumn(
        "member_name_clean",
        upper(trim(regexp_replace(col("member_name"), "\\s+", " "))),
    )
    .withColumn(
        "enroll_date",
        coalesce(
            to_date(col("enroll_date_raw"), "MM/dd/yyyy"),
            to_date(col("enroll_date_raw"), "yyyy-MM-dd"),
        ),
    )
    .withColumn("balance_text", regexp_replace(col("balance_raw"), "[$,]", ""))
    .withColumn("balance", expr("try_cast(balance_text as double)"))
    .withColumn("phone_digits", regexp_replace(col("phone_raw"), "[^0-9]", ""))
    .withColumn("follow_up_date", date_add(col("enroll_date"), 30))
    .withColumn("days_since_enroll", datediff(current_date(), col("enroll_date")))
    .withColumn(
        "dq_status",
        when(col("member_name").isNull(), "MISSING_NAME")
        .when(col("enroll_date").isNull(), "BAD_DATE")
        .when(col("balance").isNull(), "BAD_BALANCE")
        .otherwise("OK"),
    )
)

cleaned.select(
    "member_id", "member_name_clean", "enroll_date", "balance",
    "phone_digits", "follow_up_date", "days_since_enroll", "dq_status",
).show()

cleaned.groupBy("dq_status").count().show()
