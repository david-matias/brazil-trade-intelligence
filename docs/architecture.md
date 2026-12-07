# Architecture Overview

## Layered Schema Design in PostgreSQL

1. **`staging` Schema (Bronze / Raw Landing):**
   - Mirrors the exact column structure of MDIC Comex Stat CSV files (`EXP_YYYY.csv`, `IMP_YYYY.csv`, and auxiliary lookup tables).
   - Loaded via bulk `COPY` in Python (`src/ingestion/`) with batch metadata (`ingested_at`, `source_file`).
2. **`dw` Schema (Gold / Dimensional Star Schema):**
   - Houses conformed dimensions and trade fact tables designed for BI and analytical SQL queries without join fan-out.
   - Includes analytical views and materialized views for monthly KPIs.

## Quality & CI Pipeline

Every commit pushed to `main` triggers `.github/workflows/ci.yml`:
- Repository hygiene gate rejecting files `> 10 MB` (preventing accidental CSV or `.pbix` commits).
- Python static analysis and formatting (`ruff`).
- PostgreSQL SQL linting (`sqlfluff`).
- Automated unit tests (`pytest`).
