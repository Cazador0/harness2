---
name: sector-real-estate
description: 'Real Estate sector ontology (GICS 60: Real Estate, Yahoo ^YH104) with 12 mapped industries, valuation/macro KPIs, accounting traps, benchmark ETFs, and Top 20 US-listed equities (2026-12-11). Use when screening, analyzing, or running TradingAgents on Real Estate stocks or Real Estate industry sub-groups.'
---
# Real Estate Sector Ontology (GICS 60: Real Estate)

Parent router skill: `market-sector-ontology` | Snapshot date: `2026-12-11` | Primary US exchanges (`NMS`/`NYQ`/`ASE`/`NGM`/`NCM`/`BTS`/`PCX`), deduplicated per corporate issuer.

## 1. Sector Classification & Benchmark Footprint

- **Taxonomy:** GICS `60` (*Real Estate*) ↔ Yahoo Sector `Real Estate` (key `real-estate`, index `^YH104`)
- **Market Footprint:** Market cap $1.75T | Market weight `2.12%` | Tracked companies `255` (US screen matches `393`) | Industries `12`
- **Economic Role & Macro Regime:** *Rate-Sensitive Yield & Tangible Asset Inflation Hedge* — Industrial, data-center/tower, retail, healthcare, residential, office, and mortgage REITs plus real-estate brokerage/services.
- **Benchmark ETFs:** `VNQ` (Vanguard Real Estate ETF), `SCHH` (Schwab U.S. REIT ETF), `DFAR` (DFA Real Estate Securities Port), `XLRE` (State Street Real Estate Select), `REET` (iShares Global REIT ETF)

## 2. Sub-Sector Value Chain & All Yahoo Industries

- **Core Commercial & Industrial REITs:** REIT - Industrial (^YH10420030, `16.5%`); REIT - Retail (^YH10420060, `14.8%`); REIT - Office (^YH10420040, `2.1%`); REIT - Diversified (^YH10420090, `3.5%`)
- **Secular & Specialized REITs:** REIT - Specialty (^YH10420080, `22.1%`); REIT - Healthcare Facilities (^YH10420010, `18.1%`); REIT - Residential (^YH10420050, `10.8%`); REIT - Hotel & Motel (^YH10420020, `2.9%`)
- **Mortgage REITs & Services:** REIT - Mortgage (^YH10420070, `2.7%`); Real Estate Services (^YH10410020, `5.8%`); Real Estate - Development (^YH10410010, `0.5%`); Real Estate - Diversified (^YH10410030, `0.2%`)

## 3. Primary KPIs, Accounting Traps & FRED Macro Drivers

### Valuation & Operating KPIs
- FFO / AFFO per share growth and Price/AFFO (never rely on GAAP P/E alone)
- Dividend yield, AFFO payout ratio, same-store NOI growth, and occupancy / lease spreads
- Net debt / EBITDA, weighted-average debt maturity, and fixed-rate debt share

### Accounting & Screening Traps
- Real estate depreciation artificially depresses GAAP net income, making trailing and forward GAAP P/E look deceptively high vs. cash AFFO.
- Mortgage REITs (`REIT - Mortgage`) rely on short-term repo leverage; high headline dividend yields often mask book-value erosion.
- Development-heavy REITs show compressed or negative FCF after growth capex; separate maintenance capex from expansion.

### Macro Drivers (`TradingAgents` FRED Aliases)
- `10y_treasury`: Primary valuation benchmark for REIT cap-rate spreads and debt refinancing costs.
- `fed_funds_rate`: Controls floating-rate credit lines, construction loans, and mREIT repo funding spreads.
- `cpi`: Supports contractual rent escalators in industrial, retail, and residential leases.
- `housing_starts`: Tracks residential supply additions and commercial brokerage transaction activity.

## 4. Top 20 US-Listed Equities by Market Cap (`2026-12-11`)

*Limits: figures in USD (non-USD `financialCurrency` revenue/FCF converted via Yahoo FX pairs); unaudited TTM/consensus via `yfinance`; includes US-listed foreign ADRs (see `Ctry` column); single share class retained per corporate issuer.*

| # | Ticker | Company | Industry | Ctry | Mkt Cap | Rev TTM | Op Mgn | EV/EBITDA | Fwd P/E | FCF | D/E | Div Yld | Price / Target |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `WELL` | Welltower Inc. | REIT - Healthcare Facilities | US | $184.0B | $13.8B | 7% | 55.3 | 84.3 | $8.7B | 42% | 1.4% | 251 / 267 |
| 2 | `PLD` | Prologis, Inc. | REIT - Industrial | US | $121.1B | $9.9B | 42% | 22.9 | 34.6 | $5.7B | 62% | 3.4% | 125 / 152 |
| 3 | `EQIX` | Equinix, Inc. | REIT - Specialty | US | $96.8B | $10.1B | 25% | 25.8 | 48.0 | $3.2B | 181% | 2.1% | 978 / 1232 |
| 4 | `AMT` | American Tower Corporation (REI | REIT - Specialty | US | $87.2B | $11.0B | 45% | 19.3 | 26.9 | $3.0B | 464% | 3.8% | 188 / 217 |
| 5 | `SPG` | Simon Property Group, Inc. | REIT - Retail | US | $85.6B | $7.2B | 46% | 19.5 | 32.5 | $2.8B | 540% | 4.1% | 226 / 243 |
| 6 | `DLR` | Digital Realty Trust, Inc. | REIT - Specialty | US | $62.3B | $7.1B | 19% | 25.0 | 55.9 | $3.9B | 69% | 3.0% | 162 / 224 |
| 7 | `PSA` | Public Storage | REIT - Industrial | US | $61.8B | $5.0B | 44% | 22.4 | 37.4 | $3.0B | 80% | 3.6% | 331 / 347 |
| 8 | `O` | Realty Income Corporation | REIT - Retail | US | $55.9B | $6.2B | 47% | 16.5 | 37.7 | $1.6B | 75% | 5.6% | 59 / 64 |
| 9 | `VMRK` | Vivmark Residential | REIT - Residential | US | $51.0B | $3.5B | 14% | 33.3 | 163.4 | $1.6B | 48% | 4.3% | 66 / 72 |
| 10 | `VTR` | Ventas, Inc. | REIT - Healthcare Facilities | US | $46.6B | $6.7B | 15% | 24.2 | 139.9 | $1.5B | 77% | 2.4% | 88 / 100 |
| 11 | `CBRE` | CBRE Group Inc | Real Estate Services | US | $38.2B | $45.0B | 3% | 21.8 | 14.9 | $1.3B | 113% | 0.0% | 133 / 170 |
| 12 | `CCI` | Crown Castle Inc. | REIT - Specialty | US | $36.7B | $4.1B | 48% | 22.5 | 29.3 | $1.0B | n/a | 4.9% | 86 / 94 |
| 13 | `EXR` | Extra Space Storage Inc | REIT - Industrial | US | $34.4B | $3.5B | 45% | 20.7 | 32.2 | $1.6B | 103% | 4.1% | 158 / 166 |
| 14 | `IRM` | Iron Mountain Incorporated (Del | REIT - Specialty | US | $30.4B | $7.8B | 21% | 19.4 | 37.6 | -$0.5B | n/a | 3.9% | 102 / 139 |
| 15 | `VICI` | VICI Properties Inc. | REIT - Diversified | US | $26.3B | $4.2B | 77% | 13.8 | 8.0 | $0.4B | 61% | 7.7% | 24 / 30 |
| 16 | `BEKE` | KE Holdings Inc | Real Estate Services | CN | $20.6B | $13.0B | 8% | -2.9 | 14.0 | $0.9B | 19% | 1.5% | 19 / 25 |
| 17 | `SBAC` | SBA Communications Corporation | REIT - Specialty | US | $18.8B | $2.9B | 52% | 18.5 | 22.7 | $0.7B | n/a | 2.8% | 180 / 222 |
| 18 | `ESS` | Essex Property Trust, Inc. | REIT - Residential | US | $18.5B | $2.0B | 34% | 18.7 | 42.6 | $1.1B | 121% | 3.9% | 269 / 296 |
| 19 | `HST` | Host Hotels & Resorts, Inc. | REIT - Hotel & Motel | US | $17.6B | $6.3B | 15% | 12.7 | 21.6 | $1.4B | 86% | 3.2% | 25 / 27 |
| 20 | `KIM` | Kimco Realty Corporation (HC) | REIT - Retail | US | $16.6B | $2.2B | 35% | 18.4 | 28.2 | $0.9B | 83% | 4.5% | 25 / 27 |

## 5. Next-Run Verification Flags (`Lessons slot` Targets)

- `WELL` (Welltower Inc.): rich EV/EBITDA 55.3x.
- `EQIX` (Equinix, Inc.): elevated D/E 181% (check debt maturity ladder & interest coverage); rich EV/EBITDA 25.8x.
- `AMT` (American Tower Corporation (REI): elevated D/E 464% (check debt maturity ladder & interest coverage).
- `SPG` (Simon Property Group, Inc.): elevated D/E 540% (check debt maturity ladder & interest coverage).
- `VMRK` (Vivmark Residential): rich EV/EBITDA 33.3x.
- `CBRE` (CBRE Group Inc): low/missing Div Yld (0.0%).
- `IRM` (Iron Mountain Incorporated (Del): negative FCF -$0.5B (separate growth/grid capex from maintenance).

## 6. Refresh & Deep-Research Workflow

1. **Refresh this sector live:** `~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --sector real-estate --top 20 --out-dir ~/.gemini/skills`
2. **Verify SEC filings:** Cross-check outlier leverage, FCF, AFFO, or margin items against `https://data.sec.gov/api/xbrl/companyfacts/CIK<10-digit>.json` (with a descriptive `User-Agent` header).
3. **Run multi-agent analysis:** Invoke `tradingagents` CLI or `TradingAgentsGraph` (`~/Cazador0/TradingAgents_main`) using the FRED aliases in Section 3 for macro grounding.