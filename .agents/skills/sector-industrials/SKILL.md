---
name: sector-industrials
description: 'Industrials sector ontology (GICS 20: Industrials, Yahoo ^YH310) with 25 mapped industries, valuation/macro KPIs, accounting traps, benchmark ETFs, and Top 20 US-listed equities (2026-12-11). Use when screening, analyzing, or running TradingAgents on Industrials stocks or Industrials industry sub-groups.'
---
# Industrials Sector Ontology (GICS 20: Industrials)

Parent router skill: `market-sector-ontology` | Snapshot date: `2026-12-11` | Primary US exchanges (`NMS`/`NYQ`/`ASE`/`NGM`/`NCM`/`BTS`/`PCX`), deduplicated per corporate issuer.

## 1. Sector Classification & Benchmark Footprint

- **Taxonomy:** GICS `20` (*Industrials*) ↔ Yahoo Sector `Industrials` (key `industrials`, index `^YH310`)
- **Market Footprint:** Market cap $8.67T | Market weight `10.45%` | Tracked companies `802` (US screen matches `776`) | Industries `25`
- **Economic Role & Macro Regime:** *Mid-Cycle / Capex, Reshoring, Grid & Defense Supercycle* — Aerospace & defense, electrical/grid equipment, machinery, engineering/construction, railroads, freight, and business services.
- **Benchmark ETFs:** `XLI` (State Street Industrial Select), `PAVE` (Global X U.S. Infrastructure De), `ITA` (iShares U.S. Aerospace & Defens), `VIS` (Vanguard Industrials ETF), `AIRR` (First Trust RBA American Indust)

## 2. Sub-Sector Value Chain & All Yahoo Industries

- **Aerospace, Defense & Security:** Aerospace & Defense (^YH31010010, `41.2%`); Security & Protection Services (^YH31020040, `0.6%`)
- **Machinery, Power & Equipment:** Specialty Industrial Machinery (^YH31070020, `12.6%`); Farm & Heavy Construction Machinery (^YH31050010, `6.0%`); Electrical Equipment & Parts (^YH31070060, `2.4%`); Building Products & Equipment (^YH31040030, `4.0%`); Tools & Accessories (^YH31070050, `0.9%`); Metal Fabrication (^YH31070030, `0.7%`); Pollution & Treatment Controls (^YH31070040, `0.5%`)
- **Engineering, Infrastructure & Waste:** Engineering & Construction (^YH31040010, `4.1%`); Infrastructure Operations (^YH31040020, `0.0%`); Waste Management (^YH31090010, `3.0%`); Conglomerates (^YH31030010, `2.3%`)
- **Transport, Freight & Airlines:** Railroads (^YH31080030, `6.2%`); Integrated Freight & Logistics (^YH31080060, `3.0%`); Trucking (^YH31080050, `1.1%`); Airlines (^YH31080020, `1.5%`); Airports & Air Services (^YH31080010, `0.1%`); Marine Shipping (^YH31080040, `0.5%`)
- **Distribution, Rental & Business Svcs:** Industrial Distribution (^YH31060010, `3.1%`); Rental & Leasing Services (^YH31020030, `2.0%`); Consulting Services (^YH31020020, `0.9%`); Specialty Business Services (^YH31020010, `3.1%`); Staffing & Employment Services (^YH31020050, `0.2%`); Business Equipment & Supplies (^YH31070010, `0.1%`)

## 3. Primary KPIs, Accounting Traps & FRED Macro Drivers

### Valuation & Operating KPIs
- Book-to-bill ratio, backlog duration, and aftermarket/service revenue mix
- Operating margin expansion, incremental margins, and FCF conversion (>90% target for compounders)
- Forward P/E, ROIC, and leverage (D/E) across asset-heavy transport vs. asset-light services

### Accounting & Screening Traps
- Airlines and rental fleets carry high lease/equipment debt and fuel/cycle volatility despite low headline P/E.
- Fixed-price defense and E&C contracts are exposed to cost-overrun write-downs under percentage-of-completion accounting.
- Industrial distributors look low-margin compared with OEMs, but counter-cyclical working-capital releases protect FCF in downturns.

### Macro Drivers (`TradingAgents` FRED Aliases)
- `industrial_production`: Core macro coincident indicator for machinery, electrical equipment, and freight.
- `real_gdp`: Supports commercial aerospace, parcel/rail volumes, and non-residential capex.
- `housing_starts`: Drives HVAC, building products, and equipment rental utilization.
- `10y_treasury`: Affects project financing for private construction and heavy equipment purchases.

## 4. Top 20 US-Listed Equities by Market Cap (`2026-12-11`)

*Limits: figures in USD (non-USD `financialCurrency` revenue/FCF converted via Yahoo FX pairs); unaudited TTM/consensus via `yfinance`; includes US-listed foreign ADRs (see `Ctry` column); single share class retained per corporate issuer.*

| # | Ticker | Company | Industry | Ctry | Mkt Cap | Rev TTM | Rev YoY | Op Mgn | Fwd P/E | FCF | D/E | Price / Target | Rating |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `SPCX` | Space Exploration Technologies | Aerospace & Defense | US | $1.89T | $32.0B | 161% | 2% | 47.8 | n/a | 22% | 139 / 252 | `buy` |
| 2 | `GE` | GE Aerospace | Aerospace & Defense | US | $346.2B | $52.6B | 16% | 20% | 35.9 | $6.3B | 116% | 335 / 377 | `strong_buy` |
| 3 | `RTX` | RTX Corporation | Aerospace & Defense | US | $276.3B | $96.0B | 11% | 13% | 25.3 | $8.3B | 55% | 205 / 228 | `buy` |
| 4 | `CAT` | Caterpillar, Inc. | Farm & Heavy Construction Machinery | US | $242.6B | $77.8B | 17% | 19% | 16.5 | $4.0B | 210% | 530 / 803 | `buy` |
| 5 | `GEV` | GE Vernova Inc. | Specialty Industrial Machinery | US | $183.1B | $44.0B | 27% | 8% | 26.4 | $22.1B | 30% | 692 / 1121 | `buy` |
| 6 | `DE` | Deere & Company | Farm & Heavy Construction Machinery | US | $171.1B | $47.7B | -2% | 14% | 24.0 | $4.0B | 217% | 635 / 703 | `buy` |
| 7 | `UNP` | Union Pacific Corporation | Railroads | US | $169.1B | $26.4B | 15% | 41% | 19.7 | $5.1B | 141% | 285 / 333 | `buy` |
| 8 | `LMT` | Lockheed Martin Corporation | Aerospace & Defense | US | $142.8B | $79.1B | 11% | 11% | 18.6 | $5.6B | 204% | 618 / 666 | `buy` |
| 9 | `BA` | Boeing Company (The) | Aerospace & Defense | US | $125.2B | $94.9B | 4% | -0% | 76.4 | $4.7B | 739% | 158 / 233 | `strong_buy` |
| 10 | `ETN` | Eaton Corporation, PLC | Specialty Industrial Machinery | IE | $124.3B | $32.0B | 28% | 18% | 19.4 | $3.0B | 100% | 320 / 457 | `buy` |
| 11 | `PH` | Parker-Hannifin Corporation | Specialty Industrial Machinery | US | $116.5B | $22.4B | 18% | 22% | 22.4 | $2.8B | 109% | 924 / 1143 | `buy` |
| 12 | `GD` | General Dynamics Corporation | Aerospace & Defense | US | $101.9B | $56.5B | 13% | 10% | 19.9 | $4.6B | 33% | 377 / 419 | `buy` |
| 13 | `WM` | Waste Management, Inc. | Waste Management | US | $96.4B | $26.1B | 6% | 19% | 27.1 | $2.5B | 237% | 242 / 260 | `buy` |
| 14 | `MMM` | 3M Company | Conglomerates | US | $95.3B | $25.2B | 1% | 20% | 18.6 | $6.4B | 304% | 184 / 194 | `buy` |
| 15 | `UPS` | United Parcel Service, Inc. | Integrated Freight & Logistics | US | $93.0B | $91.4B | 7% | 9% | 13.5 | $6.3B | 203% | 109 / 116 | `buy` |
| 16 | `PWR` | Quanta Services, Inc. | Engineering & Construction | US | $90.2B | $37.3B | 57% | 7% | 27.6 | $3.1B | 71% | 599 / 770 | `strong_buy` |
| 17 | `CSX` | CSX Corporation | Railroads | US | $88.9B | $14.9B | 12% | 37% | 20.6 | $2.4B | 135% | 48 / 54 | `buy` |
| 18 | `HWM` | Howmet Aerospace Inc. | Aerospace & Defense | US | $88.3B | $9.7B | 29% | 28% | 33.4 | $1.3B | 80% | 222 / 296 | `strong_buy` |
| 19 | `CTAS` | Cintas Corporation | Specialty Business Services | US | $87.5B | $11.6B | 11% | 24% | 35.8 | $1.7B | 52% | 220 / 220 | `buy` |
| 20 | `TT` | Trane Technologies plc | Building Products & Equipment | IE | $86.4B | $23.2B | 18% | 18% | 22.3 | $3.5B | 46% | 395 / 514 | `buy` |

## 5. Next-Run Verification Flags (`Lessons slot` Targets)

- `SPCX` (Space Exploration Technologies): thin/negative op margin 1.8%; hypergrowth 161% YoY (check durability/cycle).
- `CAT` (Caterpillar, Inc.): high D/E 210%.
- `DE` (Deere & Company): high D/E 217%.
- `LMT` (Lockheed Martin Corporation): high D/E 204%.
- `BA` (Boeing Company (The)): high D/E 739%; high Fwd P/E 76.4x; thin/negative op margin -0.3%.
- `WM` (Waste Management, Inc.): high D/E 237%.
- `MMM` (3M Company): high D/E 304%.
- `UPS` (United Parcel Service, Inc.): high D/E 203%.
- `PWR` (Quanta Services, Inc.): hypergrowth 57% YoY (check durability/cycle).
- `CTAS` (Cintas Corporation): consensus target below price (-0%).

## 6. Refresh & Deep-Research Workflow

1. **Refresh this sector live:** `~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --sector industrials --top 20 --out-dir ~/.gemini/skills`
2. **Verify SEC filings:** Cross-check outlier leverage, FCF, AFFO, or margin items against `https://data.sec.gov/api/xbrl/companyfacts/CIK<10-digit>.json` (with a descriptive `User-Agent` header).
3. **Run multi-agent analysis:** Invoke `tradingagents` CLI or `TradingAgentsGraph` (`~/Cazador0/TradingAgents_main`) using the FRED aliases in Section 3 for macro grounding.