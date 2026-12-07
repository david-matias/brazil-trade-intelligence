# Data Directory (`data/`)

Raw and processed data files are intentionally **excluded from Git** (`.gitignore`).

## Directory Layout

- `data/raw/` — Unmodified CSV files downloaded directly from MDIC Comex Stat (`EXP_YYYY.csv`, `IMP_YYYY.csv`, `NCM.csv`, `PAIS.csv`, `UF.csv`, `VIA.csv`, `NCM_SH.csv`, `NCM_UNIDADE.csv`).
- `data/processed/` — Optional local staging artifacts or validation summaries.

## Source & Terms of Use

All raw files originate from Brazil's official open data portal for foreign trade:
- **Portal:** https://www.gov.br/mdic/pt-br/assuntos/comercio-exterior/estatisticas/base-de-dados-bruta
- **License:** Brazilian Open Government Data (*Dados Abertos Governamentais* — Decreto nº 8.777/2016), permitting public reuse with source attribution to **Comex Stat / MDIC**.
