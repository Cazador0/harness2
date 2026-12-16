---
name: sector-energy
description: 'Energy sector ontology (GICS 10: Energy, Yahoo ^YH309) with 8 mapped industries, valuation/macro KPIs, accounting traps, benchmark ETFs, and Top 20 US-listed equities (2026-12-11). Use when screening, analyzing, or running TradingAgents on Energy stocks or Energy industry sub-groups.'
---
# Energy Sector Ontology (GICS 10: Energy)

Parent router skill: `market-sector-ontology` | Snapshot date: `2026-12-11` | Primary US exchanges (`NMS`/`NYQ`/`ASE`/`NGM`/`NCM`/`BTS`/`PCX`), deduplicated per corporate issuer.

## 1. Sector Classification & Benchmark Footprint

- **Taxonomy:** GICS `10` (*Energy*) ↔ Yahoo Sector `Energy` (key `energy`, index `^YH309`)
- **Market Footprint:** Market cap $4.10T | Market weight `4.95%` | Tracked companies `249` (US screen matches `262`) | Industries `8`
- **Economic Role & Macro Regime:** *Late-Cycle / Supply-Constrained Inflation Hedge* — Integrated oil & gas majors, upstream E&P, oilfield services/drilling, midstream pipelines, refining, coal, and uranium.
- **Benchmark ETFs:** `XLE` (State Street Energy Select Sect), `VDE` (Vanguard Energy ETF), `AMLP` (Alerian MLP ETF), `MLPX` (Global X MLP & Energy Infrastru), `XOP` (State Street SPDR S&P Oil & Gas)

## 2. Sub-Sector Value Chain & All Yahoo Industries

- **Upstream & Integrated Producers:** Oil & Gas Integrated (^YH30910030, `41.9%`); Oil & Gas E&P (^YH30910020, `17.3%`); Thermal Coal (^YH30920010, `0.2%`); Uranium (^YH30920020, `1.0%`)
- **Oilfield Services & Drilling:** Oil & Gas Equipment & Services (^YH30910060, `5.8%`); Oil & Gas Drilling (^YH30910010, `0.9%`)
- **Midstream Transport & Refining:** Oil & Gas Midstream (^YH30910040, `24.6%`); Oil & Gas Refining & Marketing (^YH30910050, `8.3%`)

## 3. Primary KPIs, Accounting Traps & FRED Macro Drivers

### Valuation & Operating KPIs
- Free cash flow breakeven oil/gas price, EV/EBITDA, and shareholder return yield (base + variable dividend + buybacks)
- Reserve replacement / proved reserve life and finding & development (F&D) costs for E&Ps; fee-based share for Midstream
- Balance sheet conservatism (low D/E) vs. crack-spread sensitivity in Refining

### Accounting & Screening Traps
- Refining margins (`Oil & Gas Refining & Marketing`) and E&P multiples invert at cycle extremes (single-digit P/E at peak crack spreads).
- Midstream MLPs/corporations show high `debtToEquity` and heavy depreciation; evaluate distributable cash flow (DCF) and contract coverage.
- Successful-efforts vs. full-cost accounting and non-cash impairments distort trailing GAAP net margins.

### Macro Drivers (`TradingAgents` FRED Aliases)
- `cpi`: Energy prices directly drive headline inflation and inflation-hedge capital flows.
- `industrial_production`: Tracks global/domestic freight, petrochemical, and power energy demand.
- `dollar_index`: Stronger USD tends to weigh on USD-priced crude and LNG benchmarks.

## 4. Top 20 US-Listed Equities by Market Cap (`2026-12-11`)

*Limits: figures in USD (non-USD `financialCurrency` revenue/FCF converted via Yahoo FX pairs); unaudited TTM/consensus via `yfinance`; includes US-listed foreign ADRs (see `Ctry` column); single share class retained per corporate issuer.*

| # | Ticker | Company | Industry | Ctry | Mkt Cap | Rev TTM | Op Mgn | EV/EBITDA | Fwd P/E | FCF | D/E | Div Yld | Price / Target |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `XOM` | ExxonMobil Holdings Corporation | Oil & Gas Integrated | US | $656.8B | $388.2B | 13% | 8.8 | 13.0 | $28.3B | 13% | 2.7% | 161 / 184 |
| 2 | `CVX` | Chevron Corporation | Oil & Gas Integrated | US | $409.9B | $227.2B | 15% | 7.5 | 12.7 | $26.0B | 17% | 3.4% | 210 / 243 |
| 3 | `SHEL` | Shell PLC | Oil & Gas Integrated | UK | $274.9B | $321.3B | 15% | 4.8 | 8.7 | $29.0B | 38% | 3.2% | 98 / 112 |
| 4 | `TTE` | TotalEnergies SE | Oil & Gas Integrated | FR | $187.6B | $214.4B | 17% | 4.5 | 7.1 | $14.0B | 46% | 4.6% | 86 / 102 |
| 5 | `COP` | ConocoPhillips | Oil & Gas E&P | US | $159.9B | $69.0B | 26% | 5.8 | 11.9 | $11.5B | 35% | 2.8% | 135 / 154 |
| 6 | `BP` | BP p.l.c. | Oil & Gas Integrated | UK | $113.9B | $235.1B | 13% | 10.7 | 7.2 | $17.0B | 87% | 4.7% | 44 / 56 |
| 7 | `ENB` | Enbridge Inc | Oil & Gas Midstream | CA | $106.7B | $62.6B | 13% | 13.1 | 21.6 | -$1.4B | 161% | 5.8% | 48 / 50 |
| 8 | `PBR` | Petroleo Brasileiro S.A. Petrob | Oil & Gas Integrated | BR | $104.7B | $102.2B | 38% | 1.5 | 3.9 | $20.0B | 72% | 11.3% | 16 / 21 |
| 9 | `MPC` | Marathon Petroleum Corporation | Oil & Gas Refining & Marketing | US | $97.5B | $175.4B | 12% | 5.3 | 6.5 | $16.2B | 115% | 1.2% | 358 / 433 |
| 10 | `VLO` | Valero Energy Corporation | Oil & Gas Refining & Marketing | US | $96.2B | $146.5B | 12% | 4.8 | 6.7 | $12.6B | 35% | 1.4% | 345 / 404 |
| 11 | `PSX` | Phillips 66 | Oil & Gas Refining & Marketing | US | $96.0B | $168.2B | 8% | 7.1 | 8.2 | $9.5B | 52% | 2.2% | 246 / 285 |
| 12 | `CNQ` | Canadian Natural Resources Limi | Oil & Gas E&P | CA | $94.9B | $33.4B | 31% | 4.9 | 11.2 | $8.5B | 42% | 3.8% | 47 / 48 |
| 13 | `EQNR` | Equinor ASA | Oil & Gas Integrated | NO | $93.1B | $120.6B | 32% | 4.0 | 7.6 | $32.4B | 66% | 4.0% | 39 / 41 |
| 14 | `WMB` | Williams Companies, Inc. (The) | Oil & Gas Midstream | US | $89.0B | $12.7B | 37% | 18.1 | 28.1 | -$2.9B | 158% | 3.0% | 71 / 87 |
| 15 | `EPD` | Enterprise Products Partners L. | Oil & Gas Midstream | US | $79.6B | $64.4B | 12% | 10.8 | 11.6 | $2.3B | 111% | 6.1% | 37 / 42 |
| 16 | `SU` | Suncor Energy  Inc. | Oil & Gas Integrated | CA | $77.9B | $43.8B | 24% | 3.6 | 9.2 | $8.4B | 29% | 2.7% | 68 / 72 |
| 17 | `EOG` | EOG Resources, Inc. | Oil & Gas E&P | US | $76.7B | $29.2B | 35% | 4.9 | 8.7 | $5.6B | 25% | 3.0% | 148 / 166 |
| 18 | `E` | ENI S.p.A. | Oil & Gas Integrated | IT | $75.2B | $105.2B | 8% | 6.8 | 7.7 | $6.3B | 69% | 4.7% | 53 / 58 |
| 19 | `KMI` | Kinder Morgan, Inc. | Oil & Gas Midstream | US | $71.4B | $18.3B | 29% | 13.7 | 21.3 | $1.6B | 102% | 3.7% | 32 / 38 |
| 20 | `TRP` | TC Energy Corporation | Oil & Gas Midstream | CA | $68.9B | $11.1B | 45% | 14.1 | 23.5 | $0.3B | 168% | 3.7% | 66 / 67 |

## 5. Next-Run Verification Flags (`Lessons slot` Targets)

- `SHEL` (Shell PLC): low Fwd P/E 8.7x (check peak-cycle earnings risk); low EV/EBITDA 4.8x (cycle-normalization check).
- `TTE` (TotalEnergies SE): low Fwd P/E 7.1x (check peak-cycle earnings risk); low EV/EBITDA 4.5x (cycle-normalization check).
- `COP` (ConocoPhillips): low EV/EBITDA 5.8x (cycle-normalization check).
- `BP` (BP p.l.c.): low Fwd P/E 7.2x (check peak-cycle earnings risk).
- `ENB` (Enbridge Inc): negative FCF -$1.4B; high D/E 161%.
- `PBR` (Petroleo Brasileiro S.A. Petrob): low Fwd P/E 3.9x (check peak-cycle earnings risk); low EV/EBITDA 1.5x (cycle-normalization check).
- `MPC` (Marathon Petroleum Corporation): low Fwd P/E 6.5x (check peak-cycle earnings risk); low EV/EBITDA 5.3x (cycle-normalization check); high D/E 115%.
- `VLO` (Valero Energy Corporation): low Fwd P/E 6.7x (check peak-cycle earnings risk); low EV/EBITDA 4.8x (cycle-normalization check).
- `PSX` (Phillips 66): low Fwd P/E 8.2x (check peak-cycle earnings risk).
- `CNQ` (Canadian Natural Resources Limi): low EV/EBITDA 4.9x (cycle-normalization check).

## 6. Refresh & Deep-Research Workflow

1. **Refresh this sector live:** `~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --sector energy --top 20 --out-dir ~/.gemini/skills`
2. **Verify SEC filings:** Cross-check outlier leverage, FCF, AFFO, or margin items against `https://data.sec.gov/api/xbrl/companyfacts/CIK<10-digit>.json` (with a descriptive `User-Agent` header).
3. **Run multi-agent analysis:** Invoke `tradingagents` CLI or `TradingAgentsGraph` (`~/Cazador0/TradingAgents_main`) using the FRED aliases in Section 3 for macro grounding.