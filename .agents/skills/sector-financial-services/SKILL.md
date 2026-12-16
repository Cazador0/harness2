---
name: sector-financial-services
description: 'Financial Services sector ontology (GICS 40: Financials, Yahoo ^YH103) with 15 mapped industries, valuation/macro KPIs, accounting traps, benchmark ETFs, and Top 20 US-listed equities (2026-12-11). Use when screening, analyzing, or running TradingAgents on Financial Services stocks or Financials industry sub-groups.'
---
# Financial Services Sector Ontology (GICS 40: Financials)

Parent router skill: `market-sector-ontology` | Snapshot date: `2026-12-11` | Primary US exchanges (`NMS`/`NYQ`/`ASE`/`NGM`/`NCM`/`BTS`/`PCX`), deduplicated per corporate issuer.

## 1. Sector Classification & Benchmark Footprint

- **Taxonomy:** GICS `40` (*Financials*) ↔ Yahoo Sector `Financial Services` (key `financial-services`, index `^YH103`)
- **Market Footprint:** Market cap $11.29T | Market weight `13.61%` | Tracked companies `1554` (US screen matches `1921`) | Industries `15`
- **Economic Role & Macro Regime:** *Early-to-Mid Cycle / Yield-Curve & Credit-Cycle Sensitive* — Diversified/regional banks, payment networks, insurers, asset managers, investment banks, exchanges, and mortgage finance.
- **Benchmark ETFs:** `XLF` (State Street Financial Select S), `VFH` (Vanguard Financials ETF), `KBWB` (Invesco KBW Bank ETF), `KRE` (State Street SPDR S&P Regional), `IYF` (iShares U.S. Financial ETF)

## 2. Sub-Sector Value Chain & All Yahoo Industries

- **Banking & Credit Networks:** Banks - Diversified (^YH10320010, `22.2%`); Banks - Regional (^YH10320020, `9.0%`); Credit Services (^YH10360010, `16.4%`); Mortgage Finance (^YH10320030, `0.4%`)
- **Capital Markets, Asset Mgmt & Exchanges:** Asset Management (^YH10310010, `11.9%`); Capital Markets (^YH10330010, `9.3%`); Financial Data & Stock Exchanges (^YH10330020, `5.7%`); Financial Conglomerates (^YH10350020, `0.2%`)
- **Insurance & Reinsurance:** Insurance - Diversified (^YH10340060, `12.2%`); Insurance - Property & Casualty (^YH10340020, `5.8%`); Insurance - Life (^YH10340010, `2.5%`); Insurance - Reinsurance (^YH10340030, `0.5%`); Insurance - Specialty (^YH10340040, `0.5%`); Insurance Brokers (^YH10340050, `3.1%`)
- **SPACs / Shell Vehicles:** Shell Companies (^YH10350010, `0.5%`)

## 3. Primary KPIs, Accounting Traps & FRED Macro Drivers

### Valuation & Operating KPIs
- Return on Equity (ROE / ROTCE) and Price-to-Book (P/B or P/TBV) for banks and insurers
- Net interest margin (NIM), CET1 capital / combined ratio (P&C insurers), and fee-based AUM / transaction volume growth
- Forward P/E, dividend yield, and credit-loss reserve adequacy

### Accounting & Screening Traps
- Never judge banks/insurers on `freeCashflow`, `grossMargins` (0%), `EV/EBITDA`, or `debtToEquity` — customer deposits and policy float make standard non-financial cash/debt metrics meaningless.
- Payment networks (`V`, `MA`) and data exchanges trade at tech-like multiples on asset-light fee streams, unlike balance-sheet lenders.
- Regional banks and life insurers hold unrealized AFS/HTM bond duration risk when yields spike (`10y_treasury`).

### Macro Drivers (`TradingAgents` FRED Aliases)
- `yield_curve`: Steepening `10y_2y_spread` expands bank net interest margins and lending profitability.
- `fed_funds_rate`: Sets short-term funding costs, deposit betas, and money-market fee yields.
- `unemployment`: Leading indicator for consumer card, auto, and CRE loan charge-offs.
- `vix`: Elevated volatility boosts exchange/trading revenue while pressuring ECM/M&A underwriting and credit spreads.

## 4. Top 20 US-Listed Equities by Market Cap (`2026-12-11`)

*Limits: figures in USD (non-USD `financialCurrency` revenue/FCF converted via Yahoo FX pairs); unaudited TTM/consensus via `yfinance`; includes US-listed foreign ADRs (see `Ctry` column); single share class retained per corporate issuer.*

| # | Ticker | Company | Industry | Ctry | Mkt Cap | Rev TTM | Op Mgn | ROE | P/B | Fwd P/E | Div Yld | Price / Target | Rating |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `BRK-B` | Berkshire Hathaway Inc. New | Insurance - Diversified | US | $1.20T | $395.4B | 27% | 10.6% | 0.00 | 24.7 | 0.0% | 564 / 565 | `hold` |
| 2 | `JPM` | JP Morgan Chase & Co. | Banks - Diversified | US | $805.1B | $190.7B | 45% | 18.0% | 2.29 | 11.8 | 2.2% | 303 / 373 | `buy` |
| 3 | `V` | Visa Inc. | Credit Services | US | $802.6B | $45.9B | 66% | 63.5% | 22.46 | 25.1 | 0.7% | 431 / 458 | `strong_buy` |
| 4 | `MA` | Mastercard Incorporated | Credit Services | US | $577.9B | $36.3B | 60% | 231.4% | 85.67 | 28.6 | 0.6% | 663 / 732 | `strong_buy` |
| 5 | `BAC` | Bank of America Corporation | Banks - Diversified | US | $312.7B | $114.9B | 35% | 10.7% | 1.15 | 8.8 | 2.8% | 45 / 62 | `buy` |
| 6 | `HSBC` | HSBC Holdings, plc. | Banks - Diversified | UK | $271.8B | $67.4B | 49% | 14.2% | 6.28 | 8.5 | 2.5% | 80 / 103 | `none` |
| 7 | `MS` | Morgan Stanley | Capital Markets | US | $253.8B | $79.8B | 40% | 18.0% | 2.37 | 11.9 | 2.8% | 162 / 210 | `buy` |
| 8 | `RY` | Royal Bank Of Canada | Banks - Diversified | CA | $249.3B | $47.5B | 46% | 16.2% | 2.63 | 13.0 | 2.9% | 181 / 205 | `buy` |
| 9 | `WFC` | Wells Fargo & Company | Banks - Diversified | US | $230.6B | $83.1B | 33% | 12.9% | 1.45 | 9.6 | 2.6% | 77 / 97 | `buy` |
| 10 | `GS` | Goldman Sachs Group, Inc. (The) | Capital Markets | US | $228.0B | $71.0B | 39% | 17.7% | 2.15 | 10.6 | 2.5% | 791 / 1014 | `buy` |
| 11 | `MUFG` | Mitsubishi UFJ Financial Group, | Banks - Diversified | JP | $217.0B | $47.9B | 46% | 9.6% | 1.51 | 18.7 | 1.6% | 19 / 24 | `none` |
| 12 | `AXP` | American Express Company | Credit Services | US | $202.6B | $72.9B | 19% | 35.9% | 5.66 | 15.0 | 1.3% | 302 / 364 | `buy` |
| 13 | `C` | Citigroup, Inc. | Banks - Diversified | US | $180.4B | $83.3B | 32% | 9.4% | 0.94 | 8.3 | 2.5% | 109 / 149 | `buy` |
| 14 | `TD` | Toronto Dominion Bank (The) | Banks - Diversified | CA | $179.7B | $43.1B | 36% | 13.5% | 2.07 | 12.5 | 2.9% | 111 / 122 | `buy` |
| 15 | `BLK` | BlackRock, Inc. | Asset Management | US | $168.5B | $28.5B | 37% | 11.6% | 2.90 | 16.8 | 2.1% | 1091 / 1373 | `strong_buy` |
| 16 | `SAN` | Banco Santander, S.A. Sponsored | Banks - Diversified | ES | $160.9B | $53.7B | 42% | 13.1% | 1.26 | 8.0 | 2.6% | 11 / 15 | `none` |
| 17 | `SCHW` | Charles Schwab Corporation (The | Capital Markets | US | $159.6B | $27.1B | 51% | 21.1% | 3.53 | 11.9 | 1.4% | 92 / 116 | `buy` |
| 18 | `HDB` | HDFC Bank Limited | Banks - Regional | IN | $142.7B | $32.7B | 37% | 11.0% | 11.04 | 19.3 | 1.5% | 28 / 32 | `buy` |
| 19 | `CB` | Chubb Limited | Insurance - Property & Casualty | CH | $140.0B | $61.9B | 22% | 14.2% | 1.91 | 12.4 | 1.1% | 366 / 378 | `buy` |
| 20 | `SMFG` | Sumitomo Mitsui Financial Group | Banks - Diversified | JP | $139.7B | $29.3B | 33% | 8.1% | 1.40 | 54.0 | 3.0% | 22 / 16 | `none` |

## 5. Next-Run Verification Flags (`Lessons slot` Targets)

- `BRK-B` (Berkshire Hathaway Inc. New): P/B 0.00x (Yahoo Class-B/A share-count skew; verify book value in 10-Q).
- `V` (Visa Inc.): high P/B 22.5x (asset-light network/exchange vs balance-sheet lender).
- `MA` (Mastercard Incorporated): high P/B 85.7x (asset-light network/exchange vs balance-sheet lender).
- `HSBC` (HSBC Holdings, plc.): high P/B 6.3x (asset-light network/exchange vs balance-sheet lender).
- `AXP` (American Express Company): high P/B 5.7x (asset-light network/exchange vs balance-sheet lender).
- `C` (Citigroup, Inc.): low P/B 0.94x (check credit quality / ROE).
- `HDB` (HDFC Bank Limited): high P/B 11.0x (asset-light network/exchange vs balance-sheet lender).
- `SMFG` (Sumitomo Mitsui Financial Group): consensus target below price (-29%).

## 6. Refresh & Deep-Research Workflow

1. **Refresh this sector live:** `~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --sector financial-services --top 20 --out-dir ~/.gemini/skills`
2. **Verify SEC filings:** Cross-check outlier leverage, FCF, AFFO, or margin items against `https://data.sec.gov/api/xbrl/companyfacts/CIK<10-digit>.json` (with a descriptive `User-Agent` header).
3. **Run multi-agent analysis:** Invoke `tradingagents` CLI or `TradingAgentsGraph` (`~/Cazador0/TradingAgents_main`) using the FRED aliases in Section 3 for macro grounding.