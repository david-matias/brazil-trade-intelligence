# Analytical SQL Catalog — 30 Business Exercises (`sql/queries/`)

Organize authored queries clearly (e.g., `q01_annual_exports.sql` … `q30_index_benchmark.sql` or grouped by tier).

## Exercise Checklist

### Levels 1–3: Aggregations, Joins, CTEs & Reconciliation
- [ ] **01.** Total exports by year (`US$ FOB` and net `kg`).
- [ ] **02.** Total imports by year (`US$ FOB`, freight, insurance, and net `kg`).
- [ ] **03.** Annual trade balance (`exports - imports` and total trade corrente).
- [ ] **04.** Total exports by Brazilian state (`UF`).
- [ ] **05.** Monthly export series for **Ceará (`CE`)**.
- [ ] **06.** Top export destination countries ranking.
- [ ] **07.** Top exported products (`NCM` / `SH4`) by FOB value.
- [ ] **08.** Exported physical volume by product and compatible statistical unit.
- [ ] **09.** Weighted unit values (`SUM(vl_fob) / NULLIF(SUM(kg_liquido), 0)`) by product.
- [ ] **10.** Share (`%`) of each `UF` in national exports.

### Levels 4–5: Window Functions, Growth, Concentration & Time Series
- [ ] **11.** Year-over-Year (`YoY`) export growth by `UF` (`LAG`).
- [ ] **12.** Year-over-Year (`YoY`) export growth by product.
- [ ] **13.** Month-over-Month (`MoM`) variation of the trade balance.
- [ ] **14.** 12-month rolling average of exports.
- [ ] **15.** Year-to-Date (`YTD`) cumulative exports by year and month.
- [ ] **16.** Top 5 exported products per `UF` using `RANK()`.
- [ ] **17.** Top 3 destination countries per product using `ROW_NUMBER()`.
- [ ] **18.** Products exported in year `T` that had zero exports in year `T+1` (churned products).
- [ ] **19.** Newly entered destination countries within the analyzed period.
- [ ] **20.** Product classification into growth tiers (`CASE WHEN` over YoY rates).
- [ ] **21.** Combined market share of Top 5 destinations (`CR5`).
- [ ] **22.** Destination market concentration index (**HHI** — Herfindahl-Hirschman Index).
- [ ] **23.** Products whose share in total national exports increased year-over-year.
- [ ] **24.** Side-by-side comparison of exports and imports across a shared product hierarchy (`SH4` / `NCM`).
- [ ] **25.** Months with trade deficit (`balance < 0`) per `UF`.

### Levels 6–8: Data Quality, Views & Performance Tuning
- [ ] **26.** Temporal gap detection across monthly loads.
- [ ] **27.** End-to-end financial reconciliation between `staging` and `dw`.
- [ ] **28.** Analytical `VIEW` encapsulating monthly trade KPIs.
- [ ] **29.** `MATERIALIZED VIEW` creation and query latency comparison.
- [ ] **30.** Before/after `EXPLAIN (ANALYZE, BUFFERS)` comparison for a targeted index.
