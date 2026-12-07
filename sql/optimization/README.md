# Query Optimization & Execution Plans (`sql/optimization/`)

Store `EXPLAIN (ANALYZE, BUFFERS)` experiments and indexing benchmarks here.

## Recommended Benchmark Template

For each optimization experiment, record:
1. **Target Query & Access Pattern:** (e.g., filtering Ceará monthly exports by date range and grouping by SH4).
2. **Baseline Plan (Before Index / MV):** Paste full `EXPLAIN (ANALYZE, BUFFERS)` output, noting execution time, scan node (`Seq Scan`), rows removed by filter, and `shared hit` / `shared read` buffers.
3. **Hypothesis & Change Applied:** Exact `CREATE INDEX` or `CREATE MATERIALIZED VIEW` statement and why those key columns/order were chosen.
4. **Optimized Plan (After):** Paste new `EXPLAIN (ANALYZE, BUFFERS)` output and summarize the trade-off (read latency reduction vs. index storage/write overhead).
