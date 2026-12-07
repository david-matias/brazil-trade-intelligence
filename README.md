# Brazil Trade Intelligence

[![CI — Quality & Tests](https://github.com/david-matias/brazil-trade-intelligence/actions/workflows/ci.yml/badge.svg)](https://github.com/david-matias/brazil-trade-intelligence/actions/workflows/ci.yml)

End-to-end **Commercial Intelligence Platform and PostgreSQL Data Warehouse** built on official Brazilian foreign trade microdata (**MDIC — Comex Stat**).

> **Portfolio Showcase:** [portfolio.davidmatias8.workers.dev/projects/brazil-trade-intelligence](https://portfolio.davidmatias8.workers.dev/projects/brazil-trade-intelligence)  
> **Status:** Active MVP Development

---

## 1. Project Overview

Industrial sourcing, international pricing, and export expansion decisions require clean, structured foreign trade data. This project ingests raw customs files published by Brazil's Ministry of Development, Industry, Trade and Services (**MDIC**), enforces data quality rules, models a dimensional **Star Schema Data Warehouse** in **PostgreSQL**, and delivers a catalog of **30 hand-crafted analytical SQL queries**, `EXPLAIN ANALYZE` performance benchmarks, and an executive **Power BI** dashboard.

## 2. Business Questions & Core KPIs

- Which industrial sectors exhibit the highest import volumes and structural momentum?
- Which product groups show sustained export growth across recent years?
- How has **Ceará's** monthly and year-to-date (YTD) trade balance evolved?
- How concentrated are export destination markets per product category (**Herfindahl-Hirschman Index — HHI**)?
- How do weighted unit values (**US$ FOB / net kg**) shift across periods and destinations?

## 3. Data Sources & Governance

- **Source:** [Comex Stat — MDIC Raw Database](https://www.gov.br/mdic/pt-br/assuntos/comercio-exterior/estatisticas/base-de-dados-bruta) (Open Brazilian Government Data).
- **MVP Temporal Scope:** 3-year rolling window (`2023–2025`), expandable to full historical series (`1997+`).
- **Datasets:** Monthly NCM export (`EXP_YYYY.csv`) and import (`IMP_YYYY.csv`) files paired with official auxiliary classification tables (`NCM.csv`, `NCM_SH.csv`, `NCM_UNIDADE.csv`, `PAIS.csv`, `UF.csv`, `VIA.csv`).
- **Analytical Caveats:** Aggregated unit value (`VL_FOB / KG_LIQUIDO`) is affected by intra-NCM product mix, quality heterogeneity, and unit differences — it must not be interpreted blindly as spot market price.

## 4. Architecture

```mermaid
flowchart LR
    A["MDIC Comex Stat<br/>(Public CSVs)"] --> B["Python Ingestion<br/>(src/ingestion)"]
    B --> C["PostgreSQL: staging<br/>(Raw & Typed Tables)"]
    C --> D["PostgreSQL: dw<br/>(Star Schema Fact & Dims)"]
    D --> E["30 SQL Business Queries<br/>& EXPLAIN ANALYZE Tuning"]
    D --> F["Power BI<br/>Executive Dashboard"]
```

Architectural decisions are recorded in [`docs/adr/`](./docs/adr/).

## 5. Data Model

Detailed raw schema mappings and dimensional grain specifications are documented in [`docs/data-dictionary.md`](./docs/data-dictionary.md).

## 6. Getting Started

### Prerequisites
- Docker & Docker Compose
- Python `3.11+`

### Local Setup

```bash
# 1. Clone repository and create local environment variables
cp .env.example .env

# 2. Start PostgreSQL 16 container
docker compose up -d

# 3. Create virtual environment and install dependencies
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
pip install -e ".[dev]"

# 4. Run test suite and linters
ruff check src tests
pytest
```

## 7. Data Quality & Testing

- Referential integrity checks between monthly trade facts and MDIC auxiliary lookup tables.
- Financial total reconciliation (`SUM(vl_fob)` and `SUM(kg_liquido)`) between `staging` raw loads and `dw` analytical marts.
- Automated Python tests (`pytest`) and SQL style/syntax linting (`sqlfluff`).

## 8. SQL Analytics Catalog

Located in [`sql/queries/`](./sql/queries/), covering 30 progressive analytical problems across 8 technical tiers (aggregations, CTEs, window functions `LAG`/`RANK`/`ROW_NUMBER`, 12-month moving averages, YTD totals, HHI concentration index, and reconciliation checks).

## 9. Results & Dashboard

Power BI screenshots, walkthrough video link, and key trade findings will be published in [`dashboards/`](./dashboards/) upon Gold layer validation. The `.pbix` artifact is distributed via **GitHub Releases**.

## 10. Performance & Query Optimization

Execution plan analyses (`EXPLAIN (ANALYZE, BUFFERS)`) comparing sequential scans, composite indexes, and materialized views are documented in [`sql/optimization/`](./sql/optimization/).

## 11. Roadmap

- [x] Repository scaffold, Docker PostgreSQL 16 setup, and GitHub Actions CI
- [ ] Automated Python downloader & `COPY` loader for MDIC Comex Stat CSVs
- [ ] Dimensional Star Schema (`dw`) DDL & staging-to-mart reconciliation
- [ ] Complete 30 business SQL queries & `EXPLAIN ANALYZE` index benchmarks
- [ ] Build Power BI dashboard & publish walkthrough video
- [ ] Phase 2 expansion: migrate SQL transformations to `dbt Core` and expand historical range
