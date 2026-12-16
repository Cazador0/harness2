---
name: sector-basic-materials
description: 'Basic Materials sector ontology (GICS 15: Materials, Yahoo ^YH101) with 14 mapped industries, valuation/macro KPIs, accounting traps, benchmark ETFs, and Top 20 US-listed equities (2026-12-11). Use when screening, analyzing, or running TradingAgents on Basic Materials stocks or Materials industry sub-groups.'
---
# Basic Materials Sector Ontology (GICS 15: Materials)

Parent router skill: `market-sector-ontology` | Snapshot date: `2026-12-11` | Primary US exchanges (`NMS`/`NYQ`/`ASE`/`NGM`/`NCM`/`BTS`/`PCX`), deduplicated per corporate issuer.

## 1. Sector Classification & Benchmark Footprint

- **Taxonomy:** GICS `15` (*Materials*) ↔ Yahoo Sector `Basic Materials` (key `basic-materials`, index `^YH101`)
- **Market Footprint:** Market cap $2.03T | Market weight `2.45%` | Tracked companies `300` (US screen matches `308`) | Industries `14`
- **Economic Role & Macro Regime:** *Early-to-Mid Cycle / Commodity Reflation* — Upstream mining, metals refining, chemicals, agricultural inputs, and forest/construction materials.
- **Benchmark ETFs:** `XLB` (State Street Materials Select S), `VAW` (Vanguard Materials ETF), `XME` (State Street SPDR S&P Metals &), `IYM` (iShares U.S. Basic Materials ET), `FMAT` (Fidelity MSCI Materials Index E)

## 2. Sub-Sector Value Chain & All Yahoo Industries

- **Upstream Extraction & Metals:** Gold (^YH10150040, `27.8%`); Silver (^YH10150050, `1.1%`); Copper (^YH10150020, `11.4%`); Aluminum (^YH10150010, `0.8%`); Other Industrial Metals & Mining (^YH10150030, `1.6%`); Other Precious Metals & Mining (^YH10150060, `0.7%`); Coking Coal (^YH10160010, `0.3%`)
- **Chemicals & Steel Processing:** Chemicals (^YH10130010, `1.8%`); Specialty Chemicals (^YH10130020, `33.1%`); Steel (^YH10160020, `8.0%`)
- **Ag, Building & Forest Inputs:** Agricultural Inputs (^YH10110010, `3.5%`); Building Materials (^YH10120010, `9.0%`); Lumber & Wood Production (^YH10140010, `0.9%`); Paper & Paper Products (^YH10140020, `0.1%`)

## 3. Primary KPIs, Accounting Traps & FRED Macro Drivers

### Valuation & Operating KPIs
- EV/EBITDA and Fwd P/E normalized against mid-cycle commodity prices (avoid buying cyclical troughs on peak earnings)
- Operating margin, cash-cost / AISC curve position, and capex-to-depreciation reinvestment
- Net leverage (D/E), free cash flow conversion, and capital return yield (dividends + buybacks)

### Accounting & Screening Traps
- Low trailing or forward P/E at cycle peaks often signals peak commodity margins rather than cheapness.
- Inventory valuation swings (LIFO/FIFO), environmental remediation liabilities, and mining depletion capex distort GAAP EPS.
- Strong USD (`dollar_index`) typically compresses USD-denominated metals and chemical realizations.

### Macro Drivers (`TradingAgents` FRED Aliases)
- `industrial_production`: Tracks manufacturing and industrial demand for steel, copper, aluminum, and chemicals.
- `dollar_index`: Inverse USD relationship with global commodity prices and export competitiveness.
- `housing_starts`: Drives lumber, aggregates, building materials, and coatings volumes.
- `cpi`: Broad inflation pass-through and real-asset hedging demand.

## 4. Top 20 US-Listed Equities by Market Cap (`2026-12-11`)

*Limits: figures in USD (non-USD `financialCurrency` revenue/FCF converted via Yahoo FX pairs); unaudited TTM/consensus via `yfinance`; includes US-listed foreign ADRs (see `Ctry` column); single share class retained per corporate issuer.*

| # | Ticker | Company | Industry | Ctry | Mkt Cap | Rev TTM | Op Mgn | EV/EBITDA | Fwd P/E | FCF | D/E | Div Yld | Price / Target |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `LIN` | Linde plc | Specialty Chemicals | UK | $233.2B | $36.2B | 28% | 18.6 | 26.0 | $4.2B | 65% | 1.3% | 508 / 557 |
| 2 | `BHP` | BHP Group Limited | Other Industrial Metals & Mining | AU | $187.7B | $58.8B | 42% | 6.8 | 14.8 | $9.6B | 50% | 5.4% | 74 / 77 |
| 3 | `RIO` | Rio Tinto Plc | Other Industrial Metals & Mining | UK | $127.4B | $61.8B | 27% | 6.4 | 9.7 | $3.6B | 32% | 5.9% | 78 / 102 |
| 4 | `SCCO` | Southern Copper Corporation | Copper | US | $123.1B | $17.1B | 59% | 11.3 | 19.1 | $5.6B | 63% | 3.6% | 144 / 175 |
| 5 | `NEM` | Newmont Corporation | Gold | US | $111.7B | $26.6B | 56% | 6.2 | 10.8 | $9.2B | 16% | 1.0% | 108 / 132 |
| 6 | `AEM` | Agnico Eagle Mines Limited | Gold | CA | $87.2B | $15.0B | 60% | 8.0 | 15.0 | $3.7B | 1% | 1.0% | 172 / 208 |
| 7 | `ECL` | Ecolab Inc. | Specialty Chemicals | US | $84.1B | $17.4B | 18% | 22.7 | 31.8 | $1.4B | 133% | 1.1% | 300 / 344 |
| 8 | `SHW` | Sherwin-Williams Company (The) | Specialty Chemicals | US | $83.3B | $24.9B | 16% | 20.4 | 26.2 | $2.5B | 372% | 0.9% | 345 / 374 |
| 9 | `FCX` | Freeport-McMoRan, Inc. | Copper | US | $73.7B | $26.4B | 29% | 9.3 | 12.4 | $1.9B | 31% | 1.2% | 51 / 77 |
| 10 | `APD` | Air Products and Chemicals, Inc | Specialty Chemicals | US | $66.3B | $13.0B | 24% | 18.4 | 19.2 | -$0.3B | 108% | 2.4% | 298 / 346 |
| 11 | `WPM` | Wheaton Precious Metals Corp | Gold | CA | $60.3B | $3.5B | 72% | 21.1 | 27.3 | -$3.1B | 16% | 0.6% | 133 / 170 |
| 12 | `CRH` | CRH PLC | Building Materials | IE | $59.6B | $39.0B | 14% | 10.0 | 15.3 | $2.3B | 82% | 1.7% | 90 / 121 |
| 13 | `NUE` | Nucor Corporation | Steel | US | $56.9B | $38.8B | 13% | 9.2 | 10.5 | $1.6B | 29% | 0.9% | 253 / 306 |
| 14 | `B` | Barrick Mining Corporation | Gold | CA | $56.8B | $21.6B | 52% | 4.9 | 8.5 | $5.4B | 13% | 2.0% | 35 / 48 |
| 15 | `FNV` | Franco-Nevada Corporation | Gold | CA | $49.6B | $2.4B | 78% | 22.4 | 30.2 | $0.7B | n/a | 0.7% | 257 / 281 |
| 16 | `MT` | Arcelor Mittal NY Registry Shar | Steel | LU | $44.4B | $63.7B | 3% | 20.3 | 8.6 | -$0.8B | 24% | 1.0% | 59 / 77 |
| 17 | `VALE` | VALE S.A. | Other Industrial Metals & Mining | BR | $42.3B | $37.4B | 24% | 1.9 | 5.6 | $1.5B | 55% | 8.5% | 9.9 / 14 |
| 18 | `AU` | AngloGold Ashanti PLC | Gold | US | $39.1B | $12.0B | 50% | 5.4 | 8.6 | $3.6B | 16% | 5.6% | 77 / 109 |
| 19 | `MLM` | Martin Marietta Materials, Inc. | Building Materials | US | $38.6B | $7.2B | 20% | 23.2 | 30.5 | $1.7B | 75% | 0.6% | 543 / 628 |
| 20 | `VMC` | Vulcan Materials Company (Holdi | Building Materials | US | $36.1B | $8.0B | 20% | 17.9 | 27.9 | $0.7B | 63% | 0.7% | 281 / 321 |

## 5. Next-Run Verification Flags (`Lessons slot` Targets)

- `RIO` (Rio Tinto Plc): low Fwd P/E 9.7x (check peak-cycle earnings risk).
- `ECL` (Ecolab Inc.): high D/E 133%.
- `SHW` (Sherwin-Williams Company (The)): high D/E 372%.
- `APD` (Air Products and Chemicals, Inc): negative FCF -$0.3B; high D/E 108%.
- `WPM` (Wheaton Precious Metals Corp): negative FCF -$3.1B.
- `B` (Barrick Mining Corporation): low Fwd P/E 8.5x (check peak-cycle earnings risk); low EV/EBITDA 4.9x (cycle-normalization check).
- `MT` (Arcelor Mittal NY Registry Shar): low Fwd P/E 8.6x (check peak-cycle earnings risk); negative FCF -$0.8B; thin/negative op margin 3.2%.
- `VALE` (VALE S.A.): low Fwd P/E 5.6x (check peak-cycle earnings risk); low EV/EBITDA 1.9x (cycle-normalization check).
- `AU` (AngloGold Ashanti PLC): low Fwd P/E 8.6x (check peak-cycle earnings risk); low EV/EBITDA 5.4x (cycle-normalization check).

## 6. Refresh & Deep-Research Workflow

1. **Refresh this sector live:** `~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --sector basic-materials --top 20 --out-dir ~/.gemini/skills`
2. **Verify SEC filings:** Cross-check outlier leverage, FCF, AFFO, or margin items against `https://data.sec.gov/api/xbrl/companyfacts/CIK<10-digit>.json` (with a descriptive `User-Agent` header).
3. **Run multi-agent analysis:** Invoke `tradingagents` CLI or `TradingAgentsGraph` (`~/Cazador0/TradingAgents_main`) using the FRED aliases in Section 3 for macro grounding.