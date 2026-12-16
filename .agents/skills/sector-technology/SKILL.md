---
name: sector-technology
description: 'Technology sector ontology (GICS 45: Information Technology, Yahoo ^YH311) with 12 mapped industries, valuation/macro KPIs, accounting traps, benchmark ETFs, and Top 20 US-listed equities (2026-12-14). Use when screening, analyzing, or running TradingAgents on Technology stocks or Information Technology industry sub-groups.'
---
# Technology Sector Ontology (GICS 45: Information Technology)

Parent router skill: `market-sector-ontology` | Snapshot date: `2026-12-14` | Primary US exchanges (`NMS`/`NYQ`/`ASE`/`NGM`/`NCM`/`BTS`/`PCX`), deduplicated per corporate issuer.

## 1. Sector Classification & Benchmark Footprint

- **Taxonomy:** GICS `45` (*Information Technology*) ↔ Yahoo Sector `Technology` (key `technology`, index `^YH311`)
- **Market Footprint:** Market cap $25.77T | Market weight `30.97%` | Tracked companies `876` (US screen matches `844`) | Industries `12`
- **Economic Role & Macro Regime:** *Secular AI / Capex Growth & Long-Duration Valuation* — Semiconductors, semicap equipment, enterprise/infrastructure software, consumer hardware, networking, IT services, and solar.
- **Benchmark ETFs:** `QQQ` (Invesco QQQ Trust, Series 1), `VGT` (Vanguard Information Tech ETF), `XLK` (State Street Technology Select), `QQQM` (Invesco NASDAQ 100 ETF), `SMH` (VanEck Semiconductor ETF)

## 2. Sub-Sector Value Chain & All Yahoo Industries

- **Semiconductors, Fab Equipment & Solar:** Semiconductors (^YH31130020, `29.9%`); Semiconductor Equipment & Materials (^YH31130010, `3.0%`); Solar (^YH31130030, `0.1%`)
- **Enterprise Software & IT Services:** Software - Infrastructure (^YH31110030, `21.8%`); Software - Application (^YH31110020, `13.7%`); Information Technology Services (^YH31110010, `2.6%`)
- **Hardware, Networking & Instruments:** Consumer Electronics (^YH31120030, `18.9%`); Computer Hardware (^YH31120020, `3.5%`); Communication Equipment (^YH31120010, `3.2%`); Electronic Components (^YH31120040, `1.9%`); Scientific & Technical Instruments (^YH31120060, `1.1%`); Electronics & Computer Distribution (^YH31120050, `0.2%`)

## 3. Primary KPIs, Accounting Traps & FRED Macro Drivers

### Valuation & Operating KPIs
- Rule of 40 (Rev growth + FCF/operating margin) for software; gross margin & inventory/capex cycle for semis
- Free cash flow conversion after AI/data-center capex and stock-based compensation (SBC) dilution
- Forward P/E vs. consensus 2-year EPS growth and net cash / leverage (D/E)

### Accounting & Screening Traps
- Heavy stock-based compensation (SBC) inflates non-GAAP operating cash flow/FCF relative to GAAP earnings in high-multiple software.
- Memory and semicap equipment earnings swing violently across cycles (ultra-low forward P/E at peak cycle earnings can be a trap).
- AI infrastructure buildouts can temporarily compress FCF (negative or low FCF despite strong operating margins) via surging capex.

### Macro Drivers (`TradingAgents` FRED Aliases)
- `10y_treasury`: Long-duration software/AI multiples re-rate sharply on moves in real 10Y yields.
- `industrial_production`: Coincident check on enterprise hardware, component, and industrial semi demand.
- `dollar_index`: Large global tech revenue exposure creates translation headwinds on USD spikes.

## 4. Top 20 US-Listed Equities by Market Cap (`2026-12-14`)

*Limits: figures in USD (non-USD `financialCurrency` revenue/FCF converted via Yahoo FX pairs); unaudited TTM/consensus via `yfinance`; includes US-listed foreign ADRs (see `Ctry` column); single share class retained per corporate issuer.*

| # | Ticker | Company | Industry | Ctry | Mkt Cap | Rev TTM | Rev YoY | Op Mgn | Fwd P/E | FCF | D/E | Price / Target | Rating |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `AAPL` | Apple Inc. | Consumer Electronics | US | $4.86T | $478.8B | 12% | 33% | 31.6 | $105.7B | 84% | 335 / 349 | `buy` |
| 2 | `MSFT` | Microsoft Corporation | Software - Infrastructure | US | $3.24T | $346.4B | 19% | 47% | 18.0 | $3.0B | 28% | 436 / 637 | `strong_buy` |
| 3 | `NVDA` | NVIDIA Corporation | Semiconductors | US | $3.02T | $361.8B | 103% | 66% | 7.6 | $98.3B | 15% | 126 / 233 | `buy` |
| 4 | `TSM` | Taiwan Semiconductor Manufactur | Semiconductors | TW | $1.70T | $149.7B | 51% | 58% | 14.0 | $31.6B | 15% | 327 / 590 | `strong_buy` |
| 5 | `ANT` | Anthropic, PBC | Software - Application | US | $1.70T | $35.3B | 1127% | -12% | -542.7 | n/a | 1768% | 127 / 141 | `buy` |
| 6 | `AVGO` | Broadcom Inc. | Semiconductors | US | $1.69T | $106.5B | 97% | 52% | 11.5 | $32.4B | 51% | 354 / 504 | `strong_buy` |
| 7 | `SKHY` | SK hynix Inc. | Semiconductors | KR | $899.8B | $203.4B | 328% | 74% | 3.2 | n/a | 6% | 128 / 238 | `strong_buy` |
| 8 | `MU` | Micron Technology, Inc. | Semiconductors | US | $879.0B | $133.2B | 379% | 75% | 3.8 | $29.1B | 4% | 774 / 1418 | `strong_buy` |
| 9 | `AMD` | Advanced Micro Devices, Inc. | Semiconductors | US | $695.6B | $45.4B | 45% | 18% | 23.9 | $7.4B | 13% | 420 / 646 | `strong_buy` |
| 10 | `ASML` | ASML Holding N.V. - New York Re | Semiconductor Equipment & Materials | NL | $500.1B | $42.4B | 55% | 39% | 20.3 | $11.1B | 9% | 1298 / 2014 | `strong_buy` |
| 11 | `CSCO` | Cisco Systems, Inc. | Communication Equipment | US | $479.1B | $67.0B | 24% | 27% | 20.1 | $10.4B | 61% | 122 / 129 | `buy` |
| 12 | `PLTR` | Palantir Technologies Inc. | Software - Infrastructure | US | $429.0B | $7.3B | 96% | 46% | 70.0 | $2.7B | 2% | 178 / 223 | `buy` |
| 13 | `PANW` | Palo Alto Networks, Inc. | Software - Infrastructure | US | $361.5B | $12.5B | 39% | 5% | 89.4 | $4.5B | 9% | 440 / 420 | `buy` |
| 14 | `ORCL` | Oracle Corporation | Software - Infrastructure | US | $314.1B | $71.8B | 30% | 34% | 9.1 | -$45.9B | 252% | 101 / 222 | `strong_buy` |
| 15 | `INTC` | Intel Corporation | Semiconductors | US | $282.5B | $59.9B | 21% | 10% | 29.7 | $0.8B | 38% | 53 / 89 | `buy` |
| 16 | `IBM` | International Business Machines | Information Technology Services | US | $257.4B | $69.9B | 5% | 18% | 20.6 | $12.4B | 185% | 272 / 275 | `buy` |
| 17 | `ANET` | Arista Networks, Inc. | Computer Hardware | US | $244.3B | $11.9B | 58% | 44% | 32.0 | $3.0B | n/a | 193 / 249 | `strong_buy` |
| 18 | `TXN` | Texas Instruments Incorporated | Semiconductors | US | $244.2B | $20.8B | 28% | 41% | 22.7 | $4.8B | 71% | 267 / 342 | `buy` |
| 19 | `AMAT` | Applied Materials, Inc. | Semiconductor Equipment & Materials | US | $238.5B | $34.4B | 53% | 33% | 12.1 | $2.4B | 28% | 301 / 554 | `strong_buy` |
| 20 | `CRWD` | CrowdStrike Holdings, Inc. | Software - Infrastructure | US | $237.7B | $5.7B | 28% | -1% | 139.0 | $2.1B | 14% | 231 / 256 | `buy` |

## 4B. Top 20 Best IT Tickers — Cycle-Aware Quality & GARP Screen (`2026-12-14`)

8-gate screen over live US-listed Yahoo `Technology` (`^YH311`): `Mkt Cap >= $70B`, `Rev YoY >= 12%`, `GAAP Op Mgn >= 13%`, `TTM FCF >= $1.5B`, `0 < Fwd P/E <= 35x`, `D/E <= 110%` (or net cash `n/a`), `Rating in {strong_buy, buy}`, `Consensus Target > Current Price`. Excludes 6 raw market-cap traps (`ANT` -12% op mgn / 1768% D/E, `PANW` 89.4x / -5% upside, `ORCL` -$45.9B FCF / 252% D/E, `INTC` 10% op mgn / $0.8B FCF, `IBM` 5% YoY / 185% D/E, `CRWD` -1% op mgn / 139x), `PLTR` (70x Fwd P/E), and `SKHY` (missing Yahoo ADR FCF).

| # | Ticker | Company | Industry | Ctry | Mkt Cap | Rev TTM | Rev YoY | Op Mgn | Fwd P/E | FCF | D/E | Price / Target (Upside) | Rating |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `NVDA` | NVIDIA Corporation | Semiconductors | US | $3.02T | $361.8B | 103% | 66% | 7.6 | $98.3B | 15% | 126 / 233 (`+85%`) | `buy` |
| 2 | `AVGO` | Broadcom Inc. | Semiconductors | US | $1.69T | $106.5B | 97% | 52% | 11.5 | $32.4B | 51% | 354 / 504 (`+42%`) | `strong_buy` |
| 3 | `TSM` | Taiwan Semiconductor Mfg. | Semiconductors | TW | $1.70T | $149.7B | 51% | 58% | 14.0 | $31.6B | 15% | 327 / 590 (`+80%`) | `strong_buy` |
| 4 | `MSFT` | Microsoft Corporation | Software - Infrastructure | US | $3.24T | $346.4B | 19% | 47% | 18.0 | $3.0B | 28% | 436 / 637 (`+46%`) | `strong_buy` |
| 5 | `MU` | Micron Technology, Inc. | Semiconductors | US | $879.9B | $133.2B | 379% | 75% | 3.8 | $29.1B | 4% | 775 / 1418 (`+83%`) | `strong_buy` |
| 6 | `ASML` | ASML Holding N.V. | Semiconductor Equipment & Materials | NL | $500.4B | $42.4B | 55% | 39% | 20.3 | $11.1B | 9% | 1298 / 2015 (`+55%`) | `strong_buy` |
| 7 | `LRCX` | Lam Research Corporation | Semiconductor Equipment & Materials | US | $223.4B | $26.1B | 54% | 37% | 14.6 | $4.5B | 27% | 179 / 349 (`+95%`) | `strong_buy` |
| 8 | `AMAT` | Applied Materials, Inc. | Semiconductor Equipment & Materials | US | $238.4B | $34.4B | 53% | 33% | 12.1 | $2.4B | 28% | 300 / 554 (`+84%`) | `strong_buy` |
| 9 | `ANET` | Arista Networks, Inc. | Computer Hardware | US | $244.9B | $11.9B | 58% | 44% | 32.1 | $3.0B | n/a | 194 / 249 (`+29%`) | `strong_buy` |
| 10 | `KLAC` | KLA Corporation | Semiconductor Equipment & Materials | US | $181.7B | $14.5B | 29% | 43% | 19.6 | $2.8B | 92% | 139 / 212 (`+52%`) | `buy` |
| 11 | `APH` | Amphenol Corporation | Electronic Components | US | $183.1B | $33.0B | 65% | 29% | 20.2 | $4.3B | 103% | 74 / 106 (`+43%`) | `strong_buy` |
| 12 | `ADI` | Analog Devices, Inc. | Semiconductors | US | $161.0B | $15.2B | 42% | 39% | 16.9 | $4.4B | 35% | 334 / 442 (`+33%`) | `strong_buy` |
| 13 | `AMD` | Advanced Micro Devices, Inc. | Semiconductors | US | $696.5B | $45.4B | 45% | 18% | 23.9 | $7.4B | 13% | 421 / 646 (`+54%`) | `strong_buy` |
| 14 | `NOW` | ServiceNow, Inc. | Software - Application | US | $80.7B | $15.4B | 20% | 13% | 16.2 | $5.8B | 64% | 78 / 153 (`+96%`) | `strong_buy` |
| 15 | `CRM` | Salesforce, Inc. | Software - Application | US | $132.3B | $45.3B | 13% | 21% | 10.3 | $17.2B | 103% | 166 / 250 (`+51%`) | `buy` |
| 16 | `AAPL` | Apple Inc. | Consumer Electronics | US | $4.85T | $478.8B | 12% | 33% | 31.6 | $105.7B | 84% | 334 / 349 (`+5%`) | `buy` |
| 17 | `MRVL` | Marvell Technology, Inc. | Semiconductors | US | $138.0B | $10.5B | 52% | 18% | 17.7 | $1.6B | 28% | 153 / 254 (`+66%`) | `strong_buy` |
| 18 | `SAP` | SAP SE | Software - Application | DE | $227.6B | $42.3B | 13% | 29% | 20.8 | $10.8B | 23% | 197 / 285 (`+44%`) | `buy` |
| 19 | `CDNS` | Cadence Design Systems, Inc. | Software - Application | US | $84.8B | $6.1B | 22% | 30% | 31.4 | $1.7B | 41% | 309 / 411 (`+33%`) | `strong_buy` |
| 20 | `INTU` | Intuit Inc. | Software - Application | US | $73.7B | $21.9B | 12% | 30% | 10.8 | $6.9B | 42% | 280 / 356 (`+27%`) | `buy` |

*Cyclicality & Durability Caveat:* Ultra-low forward P/Es in memory (`MU` 3.8x) and semicap equipment (`AMAT` 12.1x, `LRCX` 14.6x, `KLAC` 19.6x, `ASML` 20.3x) can reflect peak-cycle margins; cross-check SEC filings before sizing positions.

## 5. Next-Run Verification Flags (`Lessons slot` Targets)

- `NVDA` (NVIDIA Corporation): hypergrowth 103% YoY (check durability/cycle).
- `TSM` (Taiwan Semiconductor Manufactur): hypergrowth 51% YoY (check durability/cycle).
- `ANT` (Anthropic, PBC): high D/E 1768%; missing/negative Fwd P/E; thin/negative op margin -11.6%; hypergrowth 1127% YoY (check durability/cycle).
- `AVGO` (Broadcom Inc.): hypergrowth 97% YoY (check durability/cycle).
- `SKHY` (SK hynix Inc.): hypergrowth 328% YoY (check durability/cycle).
- `MU` (Micron Technology, Inc.): hypergrowth 379% YoY (check durability/cycle).
- `ASML` (ASML Holding N.V. - New York Re): hypergrowth 55% YoY (check durability/cycle).
- `PLTR` (Palantir Technologies Inc.): high Fwd P/E 70.0x; hypergrowth 96% YoY (check durability/cycle).
- `PANW` (Palo Alto Networks, Inc.): high Fwd P/E 89.4x; thin/negative op margin 4.9%; consensus target below price (-5%).
- `ORCL` (Oracle Corporation): negative FCF -$45.9B; high D/E 252%.

## 6. Refresh & Deep-Research Workflow

1. **Refresh this sector live:** `~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --sector technology --top 20 --out-dir ~/.gemini/skills`
2. **Verify SEC filings:** Cross-check outlier leverage, FCF, AFFO, or margin items against `https://data.sec.gov/api/xbrl/companyfacts/CIK<10-digit>.json` (with a descriptive `User-Agent` header).
3. **Run multi-agent analysis:** Invoke `tradingagents` CLI or `TradingAgentsGraph` (`~/Cazador0/TradingAgents_main`) using the FRED aliases in Section 3 for macro grounding.