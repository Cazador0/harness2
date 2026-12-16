---
name: sector-communication-services
description: 'Communication Services sector ontology (GICS 50: Communication Services, Yahoo ^YH308) with 7 mapped industries, valuation/macro KPIs, accounting traps, benchmark ETFs, and Top 20 US-listed equities (2026-12-11). Use when screening, analyzing, or running TradingAgents on Communication Services stocks or Communication Services industry sub-groups.'
---
# Communication Services Sector Ontology (GICS 50: Communication Services)

Parent router skill: `market-sector-ontology` | Snapshot date: `2026-12-11` | Primary US exchanges (`NMS`/`NYQ`/`ASE`/`NGM`/`NCM`/`BTS`/`PCX`), deduplicated per corporate issuer.

## 1. Sector Classification & Benchmark Footprint

- **Taxonomy:** GICS `50` (*Communication Services*) ↔ Yahoo Sector `Communication Services` (key `communication-services`, index `^YH308`)
- **Market Footprint:** Market cap $7.21T | Market weight `8.70%` | Tracked companies `250` (US screen matches `277`) | Industries `7`
- **Economic Role & Macro Regime:** *Barbell: Secular Ad/Platform Growth + Defensive Telecom Yield* — Digital ad/search/social platforms, interactive gaming, streaming/media, and wired/wireless telecom carriers.
- **Benchmark ETFs:** `XLC` (State Street Communication Serv), `VOX` (Vanguard Communication Services), `FCOM` (Fidelity MSCI Communication Ser), `IXP` (iShares Global Comm Services ET), `IYZ` (iShares U.S. Telecommunications)

## 2. Sub-Sector Value Chain & All Yahoo Industries

- **Digital Platforms & AdTech:** Internet Content & Information (^YH30830010, `73.0%`); Advertising Agencies (^YH30820010, `2.7%`)
- **Media, Gaming & Publishing:** Entertainment (^YH30820040, `10.6%`); Electronic Gaming & Multimedia (^YH30830020, `1.3%`); Broadcasting (^YH30820030, `0.1%`); Publishing (^YH30820020, `0.2%`)
- **Telecom Connectivity:** Telecom Services (^YH30810010, `12.0%`)

## 3. Primary KPIs, Accounting Traps & FRED Macro Drivers

### Valuation & Operating KPIs
- Revenue growth, operating margin, and FCF conversion after AI/data-center or 5G spectrum capex
- Platform monetization (ARPU, ad impressions/pricing) vs. telecom net debt/EBITDA and dividend sustainability
- Forward P/E and EV/EBITDA relative to ROIC and content amortization intensity

### Accounting & Screening Traps
- Capitalized content libraries (streaming/gaming) and spectrum licenses create large D&A vs. cash-outlay timing gaps.
- Dual-class voting shares (`GOOGL`/`GOOG`, `FOXA`/`FOX`) inflate screener lists unless deduplicated per issuer.
- Telecom carriers carry high debt/equity from network and spectrum auctions; compare FCF after dividends.

### Macro Drivers (`TradingAgents` FRED Aliases)
- `retail_sales`: Supports digital and brand advertising budgets across consumer-facing platforms.
- `10y_treasury`: Discount-rate pressure on long-duration platform multiples and telecom debt refinancing.
- `consumer_sentiment`: Influences discretionary streaming, gaming, and live entertainment spend.

## 4. Top 20 US-Listed Equities by Market Cap (`2026-12-11`)

*Limits: figures in USD (non-USD `financialCurrency` revenue/FCF converted via Yahoo FX pairs); unaudited TTM/consensus via `yfinance`; includes US-listed foreign ADRs (see `Ctry` column); single share class retained per corporate issuer.*

| # | Ticker | Company | Industry | Ctry | Mkt Cap | Rev TTM | Rev YoY | Op Mgn | Fwd P/E | FCF | D/E | Price / Target | Rating |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `GOOGL` | Alphabet Inc. | Internet Content & Information | US | $3.34T | $471.1B | 25% | 33% | 17.7 | -$1.2B | 22% | 272 / 392 | `strong_buy` |
| 2 | `META` | Meta Platforms, Inc. | Internet Content & Information | US | $1.66T | $241.6B | 26% | 38% | 18.3 | $16.8B | 42% | 649 / 843 | `strong_buy` |
| 3 | `NFLX` | Netflix, Inc. | Entertainment | US | $246.3B | $49.7B | 12% | 31% | 15.9 | $25.5B | 60% | 60 / 84 | `buy` |
| 4 | `DIS` | Walt Disney Company (The) | Entertainment | US | $226.2B | $102.3B | 16% | 17% | 15.4 | $7.5B | 40% | 132 / 134 | `buy` |
| 5 | `VZ` | Verizon Communications Inc. | Telecom Services | US | $199.0B | $139.4B | 2% | 23% | 9.0 | $16.0B | 182% | 48 / 50 | `buy` |
| 6 | `TMUS` | T-Mobile US, Inc. | Telecom Services | US | $171.0B | $93.8B | 7% | 23% | 11.2 | $16.4B | 211% | 161 / 221 | `buy` |
| 7 | `T` | AT&T Inc. | Telecom Services | US | $151.4B | $128.9B | 5% | 23% | 8.7 | $12.0B | 145% | 22 / 27 | `buy` |
| 8 | `APP` | Applovin Corporation | Advertising Agencies | US | $145.2B | $7.6B | 56% | 78% | 20.9 | $3.7B | 107% | 438 / 466 | `buy` |
| 9 | `SPOT` | Spotify Technology S.A. | Internet Content & Information | SE | $130.7B | $20.3B | 16% | 15% | 37.0 | $1.5B | 5% | 636 / 639 | `buy` |
| 10 | `CMCSA` | Comcast Corporation | Telecom Services | US | $93.3B | $123.0B | -6% | 15% | 7.4 | $13.1B | 94% | 26 / 28 | `hold` |
| 11 | `AMX` | America Movil, S.A.B. de C.V. | Telecom Services | MX | $72.9B | $48.6B | 8% | 20% | 12.2 | $8.3B | 150% | 24 / 29 | `buy` |
| 12 | `NTES` | NetEase, Inc. | Electronic Gaming & Multimedia | CN | $68.5B | $17.4B | -2% | 37% | 10.4 | $5.6B | 7% | 107 / 152 | `strong_buy` |
| 13 | `RBLX` | Roblox Corporation | Electronic Gaming & Multimedia | US | $49.9B | $5.9B | 16% | -17% | -55.4 | $1.7B | n/a | 70 / 53 | `buy` |
| 14 | `LYV` | Live Nation Entertainment, Inc. | Entertainment | US | $45.6B | $27.9B | 19% | 5% | 102.7 | $1.3B | 510% | 193 / 204 | `buy` |
| 15 | `TTWO` | Take-Two Interactive Software, | Electronic Gaming & Multimedia | US | $42.3B | $6.4B | -16% | -2% | 21.6 | $0.8B | 79% | 226 / 290 | `strong_buy` |
| 16 | `FOXA` | Fox Corporation | Entertainment | US | $40.2B | $18.0B | 22% | 22% | 13.3 | $1.2B | 60% | 71 / 80 | `buy` |
| 17 | `CHT` | Chunghwa Telecom Co., Ltd. | Telecom Services | TW | $39.9B | $7.7B | 17% | 21% | 32.8 | $1.5B | 10% | 51 / 48 | `none` |
| 18 | `TKO` | TKO Group Holdings, Inc. | Entertainment | US | $39.3B | $5.5B | 22% | 24% | 47.6 | $0.8B | 60% | 208 / 231 | `strong_buy` |
| 19 | `SKYD` | Skydance Corporation | Entertainment | US | $35.0B | $29.4B | 5% | 7% | 131.3 | $16.3B | 123% | 6.9 / 8.9 | `none` |
| 20 | `VOD` | Vodafone Group Plc | Telecom Services | UK | $33.0B | $46.2B | 11% | 8% | 8.8 | $6.9B | 126% | 14 / 16 | `hold` |

## 5. Next-Run Verification Flags (`Lessons slot` Targets)

- `GOOGL` (Alphabet Inc.): negative FCF -$1.2B.
- `VZ` (Verizon Communications Inc.): high D/E 182%.
- `TMUS` (T-Mobile US, Inc.): high D/E 211%.
- `APP` (Applovin Corporation): hypergrowth 56% YoY (check durability/cycle).
- `AMX` (America Movil, S.A.B. de C.V.): high D/E 150%.
- `RBLX` (Roblox Corporation): missing/negative Fwd P/E; thin/negative op margin -17.4%; consensus target below price (-24%).
- `LYV` (Live Nation Entertainment, Inc.): high D/E 510%; high Fwd P/E 102.7x.
- `TTWO` (Take-Two Interactive Software,): thin/negative op margin -1.8%.
- `CHT` (Chunghwa Telecom Co., Ltd.): consensus target below price (-7%).
- `SKYD` (Skydance Corporation): high Fwd P/E 131.3x.

## 6. Refresh & Deep-Research Workflow

1. **Refresh this sector live:** `~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --sector communication-services --top 20 --out-dir ~/.gemini/skills`
2. **Verify SEC filings:** Cross-check outlier leverage, FCF, AFFO, or margin items against `https://data.sec.gov/api/xbrl/companyfacts/CIK<10-digit>.json` (with a descriptive `User-Agent` header).
3. **Run multi-agent analysis:** Invoke `tradingagents` CLI or `TradingAgentsGraph` (`~/Cazador0/TradingAgents_main`) using the FRED aliases in Section 3 for macro grounding.