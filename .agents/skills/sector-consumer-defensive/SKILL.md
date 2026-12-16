---
name: sector-consumer-defensive
description: 'Consumer Defensive sector ontology (GICS 30: Consumer Staples, Yahoo ^YH205) with 12 mapped industries, valuation/macro KPIs, accounting traps, benchmark ETFs, and Top 20 US-listed equities (2026-12-11). Use when screening, analyzing, or running TradingAgents on Consumer Defensive stocks or Consumer Staples industry sub-groups.'
---
# Consumer Defensive Sector Ontology (GICS 30: Consumer Staples)

Parent router skill: `market-sector-ontology` | Snapshot date: `2026-12-11` | Primary US exchanges (`NMS`/`NYQ`/`ASE`/`NGM`/`NCM`/`BTS`/`PCX`), deduplicated per corporate issuer.

## 1. Sector Classification & Benchmark Footprint

- **Taxonomy:** GICS `30` (*Consumer Staples*) ↔ Yahoo Sector `Consumer Defensive` (key `consumer-defensive`, index `^YH205`)
- **Market Footprint:** Market cap $4.12T | Market weight `4.97%` | Tracked companies `256` (US screen matches `256`) | Industries `12`
- **Economic Role & Macro Regime:** *Late-Cycle / Recession-Resistant Defensive* — Essential food, beverages, household/personal products, discount/grocery retail, agribusiness, and tobacco.
- **Benchmark ETFs:** `XLP` (State Street Consumer Staples S), `VDC` (Vanguard Consumer Staples ETF), `FSTA` (Fidelity MSCI COnsumer Staples), `IYK` (iShares U.S. Consumer Staples E), `KXI` (iShares Global Consumer Staples)

## 2. Sub-Sector Value Chain & All Yahoo Industries

- **Branded Food & Beverages:** Beverages - Non-Alcoholic (^YH20520010, `20.0%`); Beverages - Brewers (^YH20510010, `0.8%`); Beverages - Wineries & Distilleries (^YH20510020, `0.4%`); Packaged Foods (^YH20525040, `4.4%`); Confectioners (^YH20525010, `3.0%`)
- **Household, Tobacco & Ag Supply:** Household & Personal Products (^YH20525030, `15.7%`); Tobacco (^YH20560010, `10.1%`); Farm Products (^YH20525020, `1.9%`); Food Distribution (^YH20550020, `2.2%`)
- **Essential Retail & Education:** Discount Stores (^YH20550010, `39.5%`); Grocery Stores (^YH20550030, `1.4%`); Education & Training Services (^YH20540010, `0.7%`)

## 3. Primary KPIs, Accounting Traps & FRED Macro Drivers

### Valuation & Operating KPIs
- Price vs. unit-volume mix (pricing power without private-label share loss)
- Gross margin recovery from input-cost disinflation, FCF conversion (>90% of net income), and dividend coverage
- Forward P/E premium vs. low-to-mid single-digit organic sales growth

### Accounting & Screening Traps
- Thin-margin grocery/warehouse clubs run high asset turnover and low operating margins (2–5%); judge on ROIC, not op margin alone.
- M&A-heavy CPG peers carry goodwill and high `debtToEquity` after debt-funded brand rollups.
- FX translation headwinds from strong USD (`dollar_index`) often mask constant-currency organic growth.

### Macro Drivers (`TradingAgents` FRED Aliases)
- `cpi`: Input-cost inflation vs. shelf-price realization and consumer trade-down risk.
- `core_pce`: Measures underlying household spending resilience on everyday essentials.
- `dollar_index`: Multinational staples derive large shares of revenue overseas; strong USD reduces reported sales.
- `10y_treasury`: Bond-proxy valuation competition for steady dividend payers.

## 4. Top 20 US-Listed Equities by Market Cap (`2026-12-11`)

*Limits: figures in USD (non-USD `financialCurrency` revenue/FCF converted via Yahoo FX pairs); unaudited TTM/consensus via `yfinance`; includes US-listed foreign ADRs (see `Ctry` column); single share class retained per corporate issuer.*

| # | Ticker | Company | Industry | Ctry | Mkt Cap | Rev TTM | Rev YoY | Op Mgn | Fwd P/E | FCF | D/E | Price / Target | Rating |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `WMT` | Walmart Inc. | Discount Stores | US | $986.8B | $745.2B | 5% | 4% | 38.6 | $4.6B | 77% | 125 / 137 | `buy` |
| 2 | `COST` | Costco Wholesale Corporation | Discount Stores | US | $472.5B | $303.2B | 11% | 4% | 42.6 | $6.8B | 28% | 1066 / 1104 | `buy` |
| 3 | `KO` | Coca-Cola Company (The) | Beverages - Non-Alcoholic | US | $409.5B | $51.1B | 7% | 32% | 26.9 | $4.3B | 107% | 95 / 101 | `buy` |
| 4 | `PG` | Procter & Gamble Company (The) | Household & Personal Products | US | $402.7B | $87.9B | 4% | 25% | 23.3 | $12.7B | 70% | 174 / 179 | `buy` |
| 5 | `PM` | Philip Morris International Inc | Tobacco | US | $283.5B | $43.1B | 6% | 42% | 20.2 | $11.5B | n/a | 182 / 212 | `buy` |
| 6 | `PEP` | Pepsico, Inc. | Beverages - Non-Alcoholic | US | $182.8B | $98.2B | 6% | 16% | 15.6 | $9.0B | 231% | 134 / 141 | `hold` |
| 7 | `BUD` | Anheuser-Busch Inbev SA Sponsor | Beverages - Brewers | BE | $151.4B | $64.0B | 9% | 27% | 15.9 | n/a | 72% | 77 / 94 | `buy` |
| 8 | `UL` | Unilever PLC | Household & Personal Products | UK | $140.4B | $54.7B | 0% | 20% | 16.9 | $7.3B | 175% | 65 / 71 | `none` |
| 9 | `MO` | Altria Group, Inc. | Tobacco | US | $128.6B | $20.6B | 4% | 61% | 13.0 | $7.1B | n/a | 77 / 74 | `hold` |
| 10 | `BTI` | British American Tobacco  Indus | Tobacco | UK | $125.2B | $33.4B | 1% | 35% | 11.2 | $4.6B | 72% | 58 / 70 | `strong_buy` |
| 11 | `MNST` | Monster Beverage Corporation | Beverages - Non-Alcoholic | US | $83.8B | $9.6B | 17% | 30% | 33.0 | $1.5B | 1% | 43 / 50 | `buy` |
| 12 | `MDLZ` | Mondelez International, Inc. | Confectioners | US | $82.7B | $39.9B | 2% | 15% | 19.4 | $2.8B | 84% | 65 / 71 | `buy` |
| 13 | `CL` | Colgate-Palmolive Company | Household & Personal Products | US | $78.0B | $21.3B | 5% | 21% | 23.9 | $3.4B | 1206% | 98 / 102 | `buy` |
| 14 | `TGT` | Target Corporation | Discount Stores | US | $74.7B | $109.5B | 7% | 5% | 16.9 | $2.4B | 104% | 165 / 172 | `hold` |
| 15 | `KMB` | Kimberly-Clark Corporation | Household & Personal Products | US | $63.7B | $16.6B | -0% | 17% | 14.6 | $1.6B | 212% | 104 / 118 | `buy` |
| 16 | `DEO` | Diageo plc | Beverages - Wineries & Distilleries | UK | $56.8B | $19.6B | -2% | 29% | 14.5 | $2.6B | 171% | 102 / 111 | `buy` |
| 17 | `CCEP` | Coca-Cola Europacific Partners | Beverages - Non-Alcoholic | UK | $52.3B | $23.1B | 4% | 14% | 21.5 | $1.7B | 139% | 119 / 118 | `buy` |
| 18 | `KDP` | Keurig Dr Pepper Inc. | Beverages - Non-Alcoholic | US | $47.2B | $23.1B | 71% | 18% | 13.1 | $4.5B | 95% | 33 / 39 | `buy` |
| 19 | `ABEV` | Ambev S.A. | Beverages - Brewers | BR | $41.0B | $15.4B | 4% | 26% | 13.2 | $3.6B | 3% | 2.7 / 3.2 | `hold` |
| 20 | `FMX` | Fomento Economico Mexicano S.A. | Beverages - Brewers | MX | $40.5B | $44.7B | 10% | 9% | 23.7 | $4.4B | 82% | 119 / 137 | `buy` |

## 5. Next-Run Verification Flags (`Lessons slot` Targets)

- `WMT` (Walmart Inc.): thin/negative op margin 4.1%.
- `COST` (Costco Wholesale Corporation): thin/negative op margin 3.8%.
- `PEP` (Pepsico, Inc.): high D/E 231%.
- `UL` (Unilever PLC): high D/E 175%.
- `MO` (Altria Group, Inc.): consensus target below price (-4%).
- `CL` (Colgate-Palmolive Company): high D/E 1206%.
- `KMB` (Kimberly-Clark Corporation): high D/E 212%.
- `DEO` (Diageo plc): high D/E 171%.
- `CCEP` (Coca-Cola Europacific Partners): consensus target below price (-1%).
- `KDP` (Keurig Dr Pepper Inc.): hypergrowth 71% YoY (check durability/cycle).

## 6. Refresh & Deep-Research Workflow

1. **Refresh this sector live:** `~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --sector consumer-defensive --top 20 --out-dir ~/.gemini/skills`
2. **Verify SEC filings:** Cross-check outlier leverage, FCF, AFFO, or margin items against `https://data.sec.gov/api/xbrl/companyfacts/CIK<10-digit>.json` (with a descriptive `User-Agent` header).
3. **Run multi-agent analysis:** Invoke `tradingagents` CLI or `TradingAgentsGraph` (`~/Cazador0/TradingAgents_main`) using the FRED aliases in Section 3 for macro grounding.