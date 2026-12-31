"""Day 15: Auto Loader incremental file ingestion.

Dec27 file claims1,2. Dec28 file claims3,4. Auto Loader loads only new files.
Checkpoint remembers processed files, prevents duplicates.
SSIS Foreach Loop + processed table manual; Auto Loader built in.
SchemaLocation saves inferred schema. CheckpointLocation saves progress.
"""
# Read stream example. Uncomment in Databricks with real paths.
# claims_stream = (
#     spark.readStream
#     .format("cloudFiles")  # Auto Loader format
#     .option("cloudFiles.format", "csv")  # files are CSV
#     .option("cloudFiles.schemaLocation", "/Volumes/main/claims_db/checkpoints/claims_schema")
#     .option("header", "true")  # first row column names
#     .load("/Volumes/main/claims_db/landing/claims/")
# )

# Schema evolution modes, choose ONE option line in readStream:
# .option("cloudFiles.schemaEvolutionMode", "addNewColumns")
#   New provider_id added to schema, old rows null. Business wants provider.
# .option("cloudFiles.schemaEvolutionMode", "rescue")
#   Main schema unchanged, provider values saved in _rescued_data.
# .option("cloudFiles.schemaEvolutionMode", "failOnNewColumns")
#   Stream stops error, person investigates surprise column.
# .option("cloudFiles.schemaEvolutionMode", "none")
#   Provider_id ignored and values dropped.

# Write stream example:
# query = (
#     claims_stream.writeStream
#     .format("delta")
#     .option("checkpointLocation", "/Volumes/main/claims_db/checkpoints/claims_bronze")
#     .option("mergeSchema", "true")  # target table accepts new column
#     .trigger(availableNow=True)  # process available files then stop, daily job
#     .toTable("main.claims_db.claims_bronze")
# )
# query.awaitTermination()  # wait writing finish

# Checkpoint rules: delete -> reload all duplicates. Share -> corrupt progress.
# Each stream separate checkpoint. Schema location != checkpoint location.
