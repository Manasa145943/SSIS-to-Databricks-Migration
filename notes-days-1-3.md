# Notes: Days 1-3

## Day 1: DataFrame mental model
- A DataFrame is a recipe: schema + transformation plan.
- Transformations (`filter`, `withColumn`, `select`, `join`, `groupBy`)
  are lazy and return new DataFrames.
- Actions (`show`, `count`, `collect`, writes) execute the plan.
- `printSchema()` and `explain()` are not actions.
- DataFrames are immutable: an unassigned transformation is lost.
- String comparison is case-sensitive: `"paid" != "PAID"`.
- Null propagates: `None * 0.9` is null. Use `coalesce()` on purpose.

## Day 2: Core verbs
- `col("x")` references a column, `lit(v)` is a constant column,
  `alias()` renames in a select.
- `when/otherwise` is if / else-if / else; first match wins.
- Filter conditions combine with `&` and `|`, each side parenthesized.
- Null checks use `isNull()` / `isNotNull()`, never `== None`.
- A null filter condition drops the row.

## Day 3: Strings, dates, nulls
- `trim`, `upper`, `regexp_replace` for text cleansing:
  `"\\s+"` collapses spaces, `"[^0-9]"` keeps digits only,
  `"[$,]"` strips currency symbols.
- `to_date` with explicit formats; `coalesce` two attempts for
  mixed-format columns; bad dates become null.
- Clean before casting; `try_cast` returns null on garbage instead
  of failing the job.
- Date math on null stays null: flag bad rows, do not crash.
- Data-quality flags are an ordered `when` chain; first match wins.
