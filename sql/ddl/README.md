# Dimensional DDL (`sql/ddl/`)

Place your PostgreSQL schema and Star Schema DDL scripts here in execution order (e.g., `01_schemas.sql`, `02_dimensions.sql`, `03_facts.sql`, `04_constraints_indexes.sql`).

## Design Checklist Before Writing DDL
1. What is the exact **grain** of the fact table(s)?
2. Will Exports and Imports live in **one unified trade fact table** (with a `trade_flow` indicator and nullable freight/insurance columns) or **two separate fact tables**? What are the query trade-offs for trade balance calculations?
3. Which codes require leading-zero preservation (`VARCHAR`/`CHAR` vs `INTEGER`, e.g., `CO_NCM` with 8 digits)?
4. How are special/unallocated codes in `UF` or `PAIS` handled so no `staging` dollars are silently dropped by `INNER JOIN`s?
