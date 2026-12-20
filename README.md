# SSIS to Databricks Migration Lab

A hands-on migration project: rebuilding a legacy SSIS healthcare-claims
load as a modern Databricks lakehouse pipeline, one concept at a time.

**Synthetic data only.** No client code, names, or data are used anywhere
in this repository.

## Why this project

Many data teams still run SSIS packages that need to move to Databricks.
This lab documents that migration the way it happens in practice:
understand the SSIS pattern, rebuild it with PySpark and Delta Lake,
and prove the output matches with reconciliation checks.

## SSIS to Databricks mapping

| SSIS pattern | Databricks / PySpark |
|---|---|
| Derived Column | `withColumn` / `select` expressions |
| Conditional Split | `filter` / `when().otherwise()` |
| Lookup | `join` (broadcast for small dimensions) |
| Aggregate | `groupBy().agg()` |
| Union All | `unionByName` |
| Script Component | Native PySpark functions first, UDF last |
| Execute SQL Task | `spark.sql` |
| ForEach Loop | Lakeflow Jobs `for_each` |
| Package variables | Job parameters / config |
| SCD | Delta `MERGE` |
| CDC | Auto CDC |
| Error output | Quarantine table with reason codes |

## Target architecture

- **Bronze:** raw claims landed with Auto Loader, ingestion metadata kept.
- **Silver:** cleaned and deduplicated claims, SCD2 member/provider
  dimensions via Delta `MERGE`, bad records quarantined with reasons.
- **Gold:** member claim summary, provider performance, monthly
  paid-claims trend.
- **Governance:** Unity Catalog, column masking, row filters.
- **Orchestration:** Lakeflow Jobs parameterized by `load_date` and
  environment, idempotent reruns.
- **Quality:** pytest tests and reconciliation checks in CI.

## Progress

| Day | Topic | Notebook |
|---|---|---|
| 1 | DataFrame mental model: lazy evaluation, transformations vs actions | `notebooks/01_dataframe_model.py` |
| 2 | Core verbs: select, filter, withColumn, when/otherwise | `notebooks/02_core_verbs.py` |
| 3 | Strings, dates, nulls: cleansing a messy member file | `notebooks/03_strings_dates_nulls.py` |
| 4 | groupBy and aggregations | planned |

## Key lessons so far

- A DataFrame is a recipe (schema + plan); transformations are lazy,
  actions execute.
- DataFrames are immutable: assign every transformation result.
- Spark string comparison is case-sensitive; normalize with `upper()`.
- Null propagates through arithmetic and date math; use `coalesce()`
  and `try_cast` deliberately, then flag bad rows instead of crashing.

## Repository layout

```text
notebooks/   Day-by-day Databricks notebooks (thin, runnable)
src/         Reusable transformation functions (from Week 3)
tests/       pytest unit and reconciliation tests
data/        Synthetic data generator
docs/        Design notes and decisions
```
