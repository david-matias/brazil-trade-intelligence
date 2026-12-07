# Business Requirements & Analytical Scope

## Target Audience

Industrial procurement leads, foreign trade analysts, regional economic researchers, and executive stakeholders evaluating Brazilian trade competitiveness and Ceará's export/import dynamics.

## MVP Scope

- **Geographic Scope:** Brazil nationwide (all Federative Units / `UF`), enabling dedicated deep-dives into **Ceará (`CE`)** and the Northeast region.
- **Flows:** Exports (`EXP`) and Imports (`IMP`).
- **Classification Level:** NCM 8-digit (*Nomenclatura Comum do Mercosul*) rolled up through Harmonized System (`SH6`, `SH4`, `SH2` / Sections) and economic categories where applicable.
- **Initial Time Horizon:** 3 complete/recent calendar years (`2023–2025`) for agile local iteration (~millions of rows, realistic index tuning), designed for seamless historical backfill.

## Core Analytical Questions

1. **Trade Balance & Momentum:** Annual and monthly export, import, and net trade balance evolution (national and Ceará-specific).
2. **Product & Sector Dynamics:** Growth rates, product mix share changes, and unit value (`US$ FOB / net kg`) variations across compatible measurement units.
3. **Market Diversification & Risk:** Destination/origin rankings, Top-5 partner share (`CR5`), newly entered export markets, and **Herfindahl-Hirschman Index (HHI)** concentration metrics.
4. **Data Reliability:** Financial total reconciliation between `staging` and `dw` and detection of temporal gaps in monthly loads.
