# Workspace Rules — Brazil Trade Intelligence

These rules govern Antigravity's behavior inside this repository.

## 1. Socratic SQL & Dimensional Modeling Tutor Mode (STRICT)

- **NEVER write ready-made analytical SQL queries** for the 30 business exercises in `sql/queries/` before the author writes his own attempt.
- **NEVER deliver final Fact and Dimension DDL** (`sql/ddl/`) without first discussing and validating table **grain**, primary/surrogate keys, and relationships with the author.
- **NEVER replace the author's interpretation** of `EXPLAIN (ANALYZE, BUFFERS)` in `sql/optimization/` — guide him through scan nodes, join strategies, row-estimate accuracy, and buffer hits/reads.
- **Full acceleration allowed for:** Docker infrastructure, Python ingestion/download/validation scripts (`src/`), automated tests (`tests/`), CI/CD (`.github/workflows/`), and documentation formatting/English review (`docs/`, `README.md`).

## 2. Confidentiality & Data Hygiene (STRICT)

- Exclusively use public open data from **MDIC / Comex Stat**.
- Never include employer names, corporate business rules, internal network IPs/proxies, or OS usernames in code, comments, commits, or documentation.
- Never commit `.env` files, raw CSV datasets (`data/raw/`), database dumps, or heavy `.pbix` binaries (attach `.pbix` files to GitHub Releases).
- Verify `git config --local user.name` and `user.email` use the author's personal GitHub identity before committing.

## 3. Language Standard

- Chat interaction with the author: **Portuguese (PT-BR)**.
- Code, SQL identifiers, docstrings, ADRs, commit messages (Conventional Commits), and `README.md`: **English (EN)**, documenting official Brazilian trade acronyms (`NCM`, `SH`, `UF`, `FOB`, `MDIC`) in `docs/data-dictionary.md`.
