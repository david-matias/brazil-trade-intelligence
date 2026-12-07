# Data Dictionary — MDIC Comex Stat & Dimensional Model

## Brazilian Foreign Trade Glossary

| Term / Acronym | Meaning |
| :--- | :--- |
| **MDIC** | *Ministério do Desenvolvimento, Indústria, Comércio e Serviços* (Brazilian Ministry of Trade & Industry). |
| **Comex Stat** | Official Brazilian foreign trade statistics portal and raw microdata repository. |
| **NCM** | *Nomenclatura Comum do Mercosul* — 8-digit regional product code extending the 6-digit international Harmonized System (`SH6`). |
| **SH (HS)** | Harmonized Commodity Description and Coding System (`SH2` Chapter, `SH4` Heading, `SH6` Subheading). |
| **UF** | *Unidade da Federação* — 2-letter Brazilian state code (e.g., `CE` for Ceará, `SP` for São Paulo), plus special customs codes (`ND`, `ZN`, `EX`). |
| **US$ FOB** | *Free On Board* value in US Dollars — price of goods loaded at the frontier of the exporting country, excluding international freight and insurance. |
| **KG_LIQUIDO** | Net physical weight in kilograms, excluding packaging. |

---

## Raw Source Files (MDIC Comex Stat — Monthly NCM Base)

Delimiter: `;` (semicolon) | Quote char: `"` | Typical Encoding: `UTF-8` / `ISO-8859-1` (verify per file).

### 1. Monthly Exports (`EXP_YYYY.csv`)
| Column | Raw Meaning | Notes |
| :--- | :--- | :--- |
| `CO_ANO` | Reference year (`YYYY`) | Integer |
| `CO_MES` | Reference month (`1–12`) | Integer |
| `CO_NCM` | 8-digit NCM product code | Preserve leading zeros (`CHAR(8)` / `VARCHAR(8)`)! |
| `CO_UNID` | Statistical unit code | Foreign key to `NCM_UNIDADE.csv` |
| `CO_PAIS` | Partner country code (destination) | Foreign key to `PAIS.csv` |
| `SG_UF_NCM` | State (`UF`) of production/origin | 2-char code (`UF.csv`) |
| `CO_VIA` | Transport mode code | Foreign key to `VIA.csv` |
| `CO_URF` | Customs clearance unit (*Unidade da Receita Federal*) | Optional auxiliary lookup (`URF.csv`) |
| `QT_ESTAT` | Quantity in the product's statistical unit | Numeric |
| `KG_LIQUIDO` | Net weight in kilograms | Numeric |
| `VL_FOB` | Export value in US$ FOB | Numeric |

### 2. Monthly Imports (`IMP_YYYY.csv`)
Includes all columns from `EXP_YYYY.csv` (where `CO_PAIS` is country of origin and `SG_UF_NCM` is importing state), **plus**:
| Column | Raw Meaning | Notes |
| :--- | :--- | :--- |
| `VL_FRETE` | International freight value (US$) | Present only in Imports |
| `VL_SEGURO` | International insurance value (US$) | Present only in Imports |

---

## Dimensional Model (`dw` Schema — To Be Designed)

> This section will document the finalized Star Schema (`grain`, primary/surrogate keys, and dimension tables) following architectural design validation.
