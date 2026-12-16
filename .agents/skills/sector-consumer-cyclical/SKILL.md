---
name: sector-consumer-cyclical
description: 'Consumer Cyclical sector ontology (GICS 25: Consumer Discretionary, Yahoo ^YH102) with 23 mapped industries, valuation/macro KPIs, accounting traps, benchmark ETFs, and Top 20 US-listed equities (2026-12-11). Use when screening, analyzing, or running TradingAgents on Consumer Cyclical stocks or Consumer Discretionary industry sub-groups.'
---
# Consumer Cyclical Sector Ontology (GICS 25: Consumer Discretionary)

Parent router skill: `market-sector-ontology` | Snapshot date: `2026-12-11` | Primary US exchanges (`NMS`/`NYQ`/`ASE`/`NGM`/`NCM`/`BTS`/`PCX`), deduplicated per corporate issuer.

## 1. Sector Classification & Benchmark Footprint

- **Taxonomy:** GICS `25` (*Consumer Discretionary*) ↔ Yahoo Sector `Consumer Cyclical` (key `consumer-cyclical`, index `^YH102`)
- **Market Footprint:** Market cap $8.03T | Market weight `9.69%` | Tracked companies `574` (US screen matches `539`) | Industries `23`
- **Economic Role & Macro Regime:** *Early Recovery / Rate- & Employment-Sensitive Cyclical* — E-commerce, autos, homebuilders, specialty retail, apparel/luxury, restaurants, lodging, and leisure.
- **Benchmark ETFs:** `XLY` (State Street Consumer Discretio), `VCR` (Vanguard Consumer Discretion ET), `ITB` (iShares U.S. Home Construction), `FDIS` (Fidelity MSCI Consumer Discreti), `XHB` (State Street SPDR S&P Homebuild)

## 2. Sub-Sector Value Chain & All Yahoo Industries

- **Autos, EVs & Housing Durables:** Auto Manufacturers (^YH10200020, `20.7%`); Auto Parts (^YH10200030, `3.1%`); Auto & Truck Dealerships (^YH10200010, `1.8%`); Recreational Vehicles (^YH10200040, `0.3%`); Residential Construction (^YH10230010, `1.7%`); Furnishings, Fixtures & Appliances (^YH10220010, `0.9%`)
- **Omnichannel & Specialty Retail:** Internet Retail (^YH10280050, `37.3%`); Home Improvement Retail (^YH10280030, `5.9%`); Apparel Retail (^YH10280010, `3.4%`); Department Stores (^YH10280020, `0.2%`); Specialty Retail (^YH10280060, `2.2%`); Packaging & Containers (^YH10250010, `1.9%`)
- **Apparel, Footwear & Luxury:** Apparel Manufacturing (^YH10240020, `0.8%`); Footwear & Accessories (^YH10240030, `1.1%`); Luxury Goods (^YH10280040, `0.4%`); Textile Manufacturing (^YH10240010, `0.0%`)
- **Travel, Dining & Leisure:** Restaurants (^YH10270010, `7.1%`); Lodging (^YH10290030, `2.8%`); Resorts & Casinos (^YH10290040, `0.9%`); Gambling (^YH10290010, `0.6%`); Travel Services (^YH10290050, `5.5%`); Leisure (^YH10290020, `0.9%`); Personal Services (^YH10260010, `0.5%`)

## 3. Primary KPIs, Accounting Traps & FRED Macro Drivers

### Valuation & Operating KPIs
- Same-store sales / comp traffic, gross margin stability (markdown pressure), and inventory days
- Operating leverage, free cash flow, and lease-adjusted leverage (D/E)
- Forward P/E vs. unit expansion runway and store/fleet capital intensity

### Accounting & Screening Traps
- Operating lease capitalization (ASC 842) inflates reported `debtToEquity` for brick-and-mortar retailers and restaurants.
- Captive auto finance arms (`Auto Manufacturers`) mix industrial cash flows with financial-subsidiary debt.
- High headline revenue growth from promotional discounting can mask gross-margin erosion.

### Macro Drivers (`TradingAgents` FRED Aliases)
- `retail_sales`: Direct read on discretionary spending momentum across e-commerce, apparel, and autos.
- `unemployment`: Primary downside risk to consumer credit, dining, travel, and big-ticket durables.
- `10y_treasury`: Drives mortgage rates (homebuilders/home improvement) and auto loan affordability.
- `consumer_sentiment`: Leading indicator for big-ticket discretionary demand and travel bookings.

## 4. Top 20 US-Listed Equities by Market Cap (`2026-12-11`)

*Limits: figures in USD (non-USD `financialCurrency` revenue/FCF converted via Yahoo FX pairs); unaudited TTM/consensus via `yfinance`; includes US-listed foreign ADRs (see `Ctry` column); single share class retained per corporate issuer.*

| # | Ticker | Company | Industry | Ctry | Mkt Cap | Rev TTM | Rev YoY | Op Mgn | Fwd P/E | FCF | D/E | Price / Target | Rating |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `AMZN` | Amazon.com, Inc. | Internet Retail | US | $2.70T | $797.5B | 12% | 13% | 22.9 | -$34.7B | 50% | 250 / 327 | `strong_buy` |
| 2 | `TSLA` | Tesla, Inc. | Auto Manufacturers | US | $1.38T | $103.6B | -0% | 3% | 160.7 | $5.2B | 18% | 348 / 410 | `buy` |
| 3 | `HD` | Home Depot, Inc. (The) | Home Improvement Retail | US | $344.4B | $171.2B | 5% | 12% | 22.0 | $11.6B | 342% | 345 / 375 | `buy` |
| 4 | `TM` | Toyota Motor Corporation | Auto Manufacturers | JP | $242.5B | $328.8B | 9% | 7% | 13.1 | -$18.9B | 113% | 207 / 238 | `none` |
| 5 | `BABA` | Alibaba Group Holding Limited | Internet Retail | CN | $212.3B | $160.0B | 10% | 7% | 9.4 | -$11.9B | 22% | 85 / 157 | `strong_buy` |
| 6 | `MCD` | McDonald's Corporation | Restaurants | US | $200.0B | $27.8B | 1% | 46% | 20.8 | $5.7B | n/a | 283 / 298 | `buy` |
| 7 | `TJX` | TJX Companies, Inc. (The) | Apparel Retail | US | $145.5B | $63.2B | 6% | 12% | 23.3 | $4.5B | 125% | 133 / 165 | `buy` |
| 8 | `LOW` | Lowe's Companies, Inc. | Home Improvement Retail | US | $128.1B | $92.4B | 9% | 11% | 18.1 | $6.6B | n/a | 228 / 250 | `buy` |
| 9 | `PDD` | PDD Holdings Inc. | Internet Retail | IE | $124.5B | $67.5B | 0% | 23% | 6.9 | $8.2B | 1% | 87 / 114 | `buy` |
| 10 | `SBUX` | Starbucks Corporation | Restaurants | US | $118.8B | $37.9B | -4% | 11% | 28.0 | $3.2B | n/a | 104 / 112 | `buy` |
| 11 | `BKNG` | Booking Holdings Inc. Common St | Travel Services | US | $112.7B | $28.1B | -1% | 33% | 12.4 | $7.6B | n/a | 152 / 214 | `buy` |
| 12 | `ABNB` | Airbnb, Inc. | Travel Services | US | $109.8B | $13.9B | 19% | 22% | 29.0 | $3.2B | 27% | 184 / 207 | `buy` |
| 13 | `MAR` | Marriott International | Lodging | US | $108.5B | $7.6B | 11% | 59% | 31.1 | $2.6B | n/a | 421 / 425 | `buy` |
| 14 | `RCL` | Royal Caribbean Cruises Ltd. | Travel Services | US | $87.3B | $19.1B | 9% | 28% | 15.9 | -$0.1B | 194% | 326 / 358 | `buy` |
| 15 | `CVNA` | Carvana Co. | Auto & Truck Dealerships | US | $81.9B | $27.5B | 42% | 9% | 34.7 | $0.7B | 101% | 74 / 81 | `buy` |
| 16 | `HLT` | Hilton Worldwide Holdings Inc. | Lodging | US | $81.4B | $5.2B | 6% | 58% | 35.0 | $1.5B | n/a | 366 / 376 | `buy` |
| 17 | `ORLY` | O'Reilly Automotive, Inc. | Auto Parts | US | $72.9B | $19.0B | 9% | 20% | 24.8 | $1.6B | n/a | 91 / 106 | `buy` |
| 18 | `DASH` | DoorDash, Inc. | Internet Retail | US | $72.5B | $17.1B | 34% | 6% | 21.8 | $6.4B | 31% | 166 / 249 | `strong_buy` |
| 19 | `MELI` | MercadoLibre, Inc. | Internet Retail | UY | $72.0B | $38.5B | 45% | 7% | 26.8 | -$2.6B | 197% | 1420 / 2130 | `buy` |
| 20 | `RACE` | Ferrari N.V. | Auto Manufacturers | IT | $70.0B | $8.1B | 7% | 30% | 32.4 | $1.2B | 80% | 400 / 456 | `strong_buy` |

## 5. Next-Run Verification Flags (`Lessons slot` Targets)

- `AMZN` (Amazon.com, Inc.): negative FCF -$34.7B.
- `TSLA` (Tesla, Inc.): high Fwd P/E 160.7x; thin/negative op margin 3.4%.
- `HD` (Home Depot, Inc. (The)): high D/E 342%.
- `TM` (Toyota Motor Corporation): negative FCF -$18.9B.
- `BABA` (Alibaba Group Holding Limited): negative FCF -$11.9B.
- `RCL` (Royal Caribbean Cruises Ltd.): negative FCF -$0.1B; high D/E 194%.
- `MELI` (MercadoLibre, Inc.): negative FCF -$2.6B; high D/E 197%.

## 6. Refresh & Deep-Research Workflow

1. **Refresh this sector live:** `~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --sector consumer-cyclical --top 20 --out-dir ~/.gemini/skills`
2. **Verify SEC filings:** Cross-check outlier leverage, FCF, AFFO, or margin items against `https://data.sec.gov/api/xbrl/companyfacts/CIK<10-digit>.json` (with a descriptive `User-Agent` header).
3. **Run multi-agent analysis:** Invoke `tradingagents` CLI or `TradingAgentsGraph` (`~/Cazador0/TradingAgents_main`) using the FRED aliases in Section 3 for macro grounding.