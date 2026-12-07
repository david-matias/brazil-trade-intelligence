# ADR 0001: Initial MVP Stack Using PostgreSQL Schemas, Python, and Docker Compose

- **Status:** Accepted
- **Date:** 2026-12-07

## Context

`brazil-trade-intelligence` is the foundational Analytics Engineering project of the portfolio. Its primary learning and demonstration goals are:
1. Deep, hands-on mastery of **PostgreSQL**, **dimensional modeling (Star Schema)**, **advanced analytical SQL**, and **`EXPLAIN (ANALYZE, BUFFERS)` performance tuning**.
2. Full local reproducibility at zero cloud infrastructure cost.

Introducing distributed engines (Spark), orchestrators (Airflow), or transformation frameworks (`dbt Core`) on Day 1 risks obscuring raw SQL fundamentals, physical storage behavior, indexing trade-offs, and DDL constraints.

## Decision

For the MVP release (`v0.1.0` – `v1.0.0`):
- Use **PostgreSQL 16** running locally via **Docker Compose** as the single storage and analytical compute engine.
- Implement logical data layers via database schemas (`staging` for raw/cleaned ingestion and `dw` for the Star Schema Data Warehouse).
- Use **Python (`httpx` + `psycopg` v3 `COPY`)** exclusively for reproducible HTTP retrieval, file verification, and fast bulk loading into `staging`.
- Author all dimensional DDL, data quality reconciliations, 30 analytical queries, views, materialized views, and indexes in **pure PostgreSQL SQL** linted by `SQLFluff`.
- Defer `dbt Core` refactoring to Phase 2 (`v1.1.0`), once pure SQL transformations and execution plans are thoroughly benchmarked.

## Consequences

- **Positive:** Zero cloud cost, fast single-command local setup (`docker compose up -d`), and transparent visibility into PostgreSQL query planner behavior, indexes, and buffer reads.
- **Negative / Trade-off:** Lineage graphs and declarative schema tests provided natively by `dbt` must initially be handled via explicit SQL scripts and `pytest` assertions until Phase 2.
