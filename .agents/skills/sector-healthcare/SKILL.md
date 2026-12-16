---
name: sector-healthcare
description: 'Healthcare sector ontology (GICS 35: Health Care, Yahoo ^YH206) with 11 mapped industries, valuation/macro KPIs, accounting traps, benchmark ETFs, and Top 20 US-listed equities (2026-12-11). Use when screening, analyzing, or running TradingAgents on Healthcare stocks or Health Care industry sub-groups.'
---
# Healthcare Sector Ontology (GICS 35: Health Care)

Parent router skill: `market-sector-ontology` | Snapshot date: `2026-12-11` | Primary US exchanges (`NMS`/`NYQ`/`ASE`/`NGM`/`NCM`/`BTS`/`PCX`), deduplicated per corporate issuer.

## 1. Sector Classification & Benchmark Footprint

- **Taxonomy:** GICS `35` (*Health Care*) ↔ Yahoo Sector `Healthcare` (key `healthcare`, index `^YH206`)
- **Market Footprint:** Market cap $8.67T | Market weight `10.45%` | Tracked companies `1118` (US screen matches `1088`) | Industries `11`
- **Economic Role & Macro Regime:** *Defensive Core + Patent/Pipeline Innovation Barbell* — Large-cap pharma, biotech, medical devices/instruments, diagnostics, managed care insurers, hospitals, and drug distributors.
- **Benchmark ETFs:** `XLV` (State Street Health Care Select), `VHT` (Vanguard Health Care ETF), `IBB` (iShares Biotechnology ETF), `XBI` (State Street SPDR S&P Biotech E), `IXJ` (iShares Global Healthcare ETF)

## 2. Sub-Sector Value Chain & All Yahoo Industries

- **Biopharma & Drug Discovery:** Drug Manufacturers - General (^YH20620010, `43.9%`); Drug Manufacturers - Specialty & Generic (^YH20620020, `2.7%`); Biotechnology (^YH20610010, `13.3%`)
- **MedTech, Tools & Diagnostics:** Medical Devices (^YH20650010, `9.0%`); Medical Instruments & Supplies (^YH20650020, `5.5%`); Diagnostics & Research (^YH20660010, `10.6%`)
- **Care Delivery, Payers & Distribution:** Healthcare Plans (^YH20630010, `7.8%`); Medical Care Facilities (^YH20645010, `2.7%`); Medical Distribution (^YH20670010, `3.1%`); Pharmaceutical Retailers (^YH20645020, `0.0%`); Health Information Services (^YH20645030, `1.4%`)

## 3. Primary KPIs, Accounting Traps & FRED Macro Drivers

### Valuation & Operating KPIs
- Patent-cliff LOE schedule vs. Phase 3 pipeline NPV for Biopharma; procedure volume growth for MedTech
- Medical loss ratio (MLR) for managed care (`Healthcare Plans`) vs. gross/operating margin and FCF conversion
- Forward P/E, R&D-to-sales intensity, and post-M&A leverage (D/E)

### Accounting & Screening Traps
- Acquired IPR&D write-offs and milestone charges distort pharma GAAP trailing P/E and operating margins.
- Medical distributors (`Medical Distribution`) carry huge revenue with ~1–2% operating margins; focus on ROIC and working-capital FCF.
- Early-stage Biotech often shows negative FCF/margins and depends on FDA readouts and capital markets rather than TTM ratios.

### Macro Drivers (`TradingAgents` FRED Aliases)
- `cpi`: Medical cost inflation vs. Medicare/commercial reimbursement pricing power.
- `payrolls`: Employer-sponsored commercial health plan enrollment tracks formal labor market health.
- `10y_treasury`: Long-duration pre-profit biotech valuations move inversely with real yields.

## 4. Top 20 US-Listed Equities by Market Cap (`2026-12-11`)

*Limits: figures in USD (non-USD `financialCurrency` revenue/FCF converted via Yahoo FX pairs); unaudited TTM/consensus via `yfinance`; includes US-listed foreign ADRs (see `Ctry` column); single share class retained per corporate issuer.*

| # | Ticker | Company | Industry | Ctry | Mkt Cap | Rev TTM | Rev YoY | Op Mgn | Fwd P/E | FCF | D/E | Price / Target | Rating |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `LLY` | Eli Lilly and Company | Drug Manufacturers - General | US | $1.22T | $86.5B | 39% | 51% | 26.9 | $9.3B | 123% | 1370 / 1510 | `buy` |
| 2 | `JNJ` | Johnson & Johnson | Drug Manufacturers - General | US | $619.1B | $99.3B | 6% | 27% | 22.8 | $18.5B | 55% | 257 / 285 | `buy` |
| 3 | `ABBV` | AbbVie Inc. | Drug Manufacturers - General | US | $518.0B | $66.0B | 10% | 37% | 18.1 | $17.7B | n/a | 293 / 320 | `buy` |
| 4 | `MRK` | Merck & Company, Inc. | Drug Manufacturers - General | US | $343.9B | $67.4B | 5% | 35% | 15.6 | $14.0B | 120% | 139 / 161 | `buy` |
| 5 | `UNH` | UnitedHealth Group Incorporated | Healthcare Plans | US | $310.0B | $450.1B | -0% | 6% | 14.8 | $26.5B | 70% | 346 / 472 | `buy` |
| 6 | `NVS` | Novartis AG | Drug Manufacturers - General | CH | $287.2B | $57.4B | 5% | 34% | 15.3 | $11.3B | 129% | 152 / 157 | `hold` |
| 7 | `AZN` | AstraZeneca PLC | Drug Manufacturers - General | UK | $285.2B | $62.4B | 7% | 26% | 16.3 | $5.6B | 66% | 184 / 212 | `buy` |
| 8 | `AMGN` | Amgen Inc. | Drug Manufacturers - General | US | $255.1B | $38.9B | 8% | 34% | 18.7 | $7.4B | 376% | 472 / 445 | `hold` |
| 9 | `TMO` | Thermo Fisher Scientific Inc | Diagnostics & Research | US | $249.7B | $47.4B | 9% | 19% | 24.3 | $6.4B | 75% | 674 / 762 | `strong_buy` |
| 10 | `GILD` | Gilead Sciences, Inc. | Drug Manufacturers - General | US | $210.1B | $31.0B | 7% | 38% | 16.7 | $10.7B | 202% | 169 / 177 | `buy` |
| 11 | `ABT` | Abbott Laboratories | Medical Devices | US | $178.7B | $48.2B | 14% | 16% | 17.4 | $6.1B | 61% | 103 / 119 | `buy` |
| 12 | `NVO` | Novo Nordisk A/S | Drug Manufacturers - General | DK | $178.7B | $48.3B | 6% | 51% | 11.6 | $4.7B | 62% | 41 / 45 | `hold` |
| 13 | `PFE` | Pfizer, Inc. | Drug Manufacturers - General | US | $159.9B | $63.6B | -0% | 29% | 9.5 | $13.0B | 71% | 28 / 30 | `buy` |
| 14 | `DHR` | Danaher Corporation | Diagnostics & Research | US | $156.3B | $25.6B | 8% | 22% | 23.9 | $4.7B | 52% | 222 / 263 | `strong_buy` |
| 15 | `ISRG` | Intuitive Surgical, Inc. | Medical Instruments & Supplies | US | $137.1B | $11.6B | 22% | 32% | 31.7 | $3.4B | n/a | 396 / 488 | `buy` |
| 16 | `VRTX` | Vertex Pharmaceuticals Incorpor | Biotechnology | US | $133.0B | $13.0B | 12% | 38% | 26.3 | $2.3B | 31% | 525 / 596 | `buy` |
| 17 | `SNY` | Sanofi | Drug Manufacturers - General | FR | $125.4B | $55.1B | 16% | 22% | 9.6 | $8.9B | 27% | 52 / 62 | `buy` |
| 18 | `MCK` | McKesson Corporation | Medical Distribution | US | $124.9B | $418.8B | 8% | 2% | 20.6 | $7.4B | n/a | 1082 / 1174 | `buy` |
| 19 | `BMY` | Bristol-Myers Squibb Company | Drug Manufacturers - General | US | $124.7B | $50.0B | 7% | 32% | 9.1 | $6.4B | 191% | 61 / 65 | `buy` |
| 20 | `SYK` | Stryker Corporation | Medical Devices | US | $112.3B | $26.3B | 8% | 24% | 18.1 | $3.7B | 66% | 295 / 340 | `buy` |

## 5. Next-Run Verification Flags (`Lessons slot` Targets)

- `AMGN` (Amgen Inc.): high D/E 376%; consensus target below price (-6%).
- `GILD` (Gilead Sciences, Inc.): high D/E 202%.
- `MCK` (McKesson Corporation): thin/negative op margin 1.6%.
- `BMY` (Bristol-Myers Squibb Company): high D/E 191%.

## 6. Refresh & Deep-Research Workflow

1. **Refresh this sector live:** `~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --sector healthcare --top 20 --out-dir ~/.gemini/skills`
2. **Verify SEC filings:** Cross-check outlier leverage, FCF, AFFO, or margin items against `https://data.sec.gov/api/xbrl/companyfacts/CIK<10-digit>.json` (with a descriptive `User-Agent` header).
3. **Run multi-agent analysis:** Invoke `tradingagents` CLI or `TradingAgentsGraph` (`~/Cazador0/TradingAgents_main`) using the FRED aliases in Section 3 for macro grounding.