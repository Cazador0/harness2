---
name: sector-utilities
description: 'Utilities sector ontology (GICS 55: Utilities, Yahoo ^YH207) with 6 mapped industries, valuation/macro KPIs, accounting traps, benchmark ETFs, and Top 20 US-listed equities (2026-12-11). Use when screening, analyzing, or running TradingAgents on Utilities stocks or Utilities industry sub-groups.'
---
# Utilities Sector Ontology (GICS 55: Utilities)

Parent router skill: `market-sector-ontology` | Snapshot date: `2026-12-11` | Primary US exchanges (`NMS`/`NYQ`/`ASE`/`NGM`/`NCM`/`BTS`/`PCX`), deduplicated per corporate issuer.

## 1. Sector Classification & Benchmark Footprint

- **Taxonomy:** GICS `55` (*Utilities*) ↔ Yahoo Sector `Utilities` (key `utilities`, index `^YH207`)
- **Market Footprint:** Market cap $1.70T | Market weight `2.05%` | Tracked companies `104` (US screen matches `120`) | Industries `6`
- **Economic Role & Macro Regime:** *Defensive Bond-Proxy + AI Power-Load Capex Cycle* — Regulated electric, gas, and water utilities, diversified power/gas companies, independent power producers, and renewables.
- **Benchmark ETFs:** `XLU` (State Street Utilities Select S), `VPU` (Vanguard Utilities ETF), `FUTY` (Fidelity MSCI Utilities Index E), `IDU` (iShares U.S. Utilities ETF), `UTES` (Virtus Reaves Utilities ETF)

## 2. Sub-Sector Value Chain & All Yahoo Industries

- **Regulated Grid & Distribution:** Utilities - Regulated Electric (^YH20720020, `68.5%`); Utilities - Regulated Gas (^YH20720030, `6.0%`); Utilities - Regulated Water (^YH20720010, `3.4%`); Utilities - Diversified (^YH20720040, `7.3%`)
- **Merchant Power & Renewables:** Utilities - Independent Power Producers (^YH20710010, `10.1%`); Utilities - Renewable (^YH20710020, `4.7%`)

## 3. Primary KPIs, Accounting Traps & FRED Macro Drivers

### Valuation & Operating KPIs
- Rate-base CAGR, authorized ROE, and regulatory jurisdiction constructiveness
- Dividend yield, payout ratio (60–70% norm for regulated utilities), and FFO-to-Debt credit cushion
- Forward P/E vs. 5–8% regulated EPS growth and data-center/industrial load growth exposure

### Accounting & Screening Traps
- Regulated utilities routinely report negative `freeCashflow` because multi-year grid/generation capex exceeds operating cash flow and is funded via debt/equity.
- High `debtToEquity` (>100–200%) is normal for rate-base assets; evaluate interest coverage and regulatory recovery lag instead.
- Independent Power Producers (`Utilities - Independent Power Producers`) carry merchant power price exposure unlike cost-of-service utilities.

### Macro Drivers (`TradingAgents` FRED Aliases)
- `10y_treasury`: Competes directly with utility dividend yields and sets long-term bond financing costs.
- `fed_funds_rate`: Affects short-term commercial paper and bridge financing for grid capex.
- `industrial_production`: Drives commercial/industrial kWh load and data-center interconnection demand.

## 4. Top 20 US-Listed Equities by Market Cap (`2026-12-11`)

*Limits: figures in USD (non-USD `financialCurrency` revenue/FCF converted via Yahoo FX pairs); unaudited TTM/consensus via `yfinance`; includes US-listed foreign ADRs (see `Ctry` column); single share class retained per corporate issuer.*

| # | Ticker | Company | Industry | Ctry | Mkt Cap | Rev TTM | Op Mgn | EV/EBITDA | Fwd P/E | FCF | D/E | Div Yld | Price / Target |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `NEE` | NextEra Energy, Inc. | Utilities - Regulated Electric | US | $172.9B | $28.8B | 30% | 21.9 | 18.9 | -$21.2B | 153% | 3.0% | 82 / 95 |
| 2 | `SO` | Southern Company (The) | Utilities - Regulated Electric | US | $109.4B | $31.2B | 27% | 12.6 | 19.0 | -$5.1B | 168% | 3.2% | 94 / 98 |
| 3 | `DUK` | Duke Energy Corporation (Holdin | Utilities - Regulated Electric | US | $100.7B | $33.4B | 28% | 11.8 | 18.0 | -$6.0B | 163% | 3.4% | 129 / 135 |
| 4 | `CEG` | Constellation Energy Corporatio | Utilities - Independent Power Producers | US | $82.0B | $34.3B | 18% | 11.1 | 17.4 | -$5.4B | 71% | 0.7% | 233 / 337 |
| 5 | `NGG` | National Grid Transco, PLC Nati | Utilities - Regulated Electric | UK | $81.6B | $24.3B | 31% | 68.7 | 12.4 | -$6.4B | 132% | 4.1% | 81 / 92 |
| 6 | `AEP` | American Electric Power Company | Utilities - Regulated Electric | US | $67.6B | $23.6B | 24% | 13.0 | 18.0 | -$7.8B | 162% | 3.1% | 124 / 142 |
| 7 | `D` | Dominion Energy, Inc. | Utilities - Regulated Electric | US | $57.8B | $19.2B | 31% | 13.4 | 17.2 | -$7.8B | 162% | 4.1% | 66 / 71 |
| 8 | `BIP` | Brookfield Infrastructure Partn | Utilities - Diversified | US | $53.4B | $25.6B | 25% | 10.6 | 211.6 | $0.2B | 202% | 3.8% | 48 / 47 |
| 9 | `SRE` | DBA Sempra | Utilities - Diversified | US | $51.6B | $13.6B | 26% | 16.5 | 14.3 | -$11.4B | 85% | 3.3% | 79 / 97 |
| 10 | `XEL` | Xcel Energy Inc. | Utilities - Regulated Electric | US | $50.0B | $14.9B | 22% | 14.2 | 17.1 | -$8.3B | 168% | 3.0% | 78 / 91 |
| 11 | `ETR` | Entergy Corporation | Utilities - Regulated Electric | US | $49.9B | $14.0B | 25% | 13.7 | 20.4 | -$5.1B | 173% | 2.6% | 104 / 122 |
| 12 | `EXC` | Exelon Corporation | Utilities - Regulated Electric | US | $46.0B | $25.9B | 20% | 11.7 | 14.7 | -$3.3B | 177% | 3.8% | 44 / 48 |
| 13 | `VST` | Vistra Corp. | Utilities - Independent Power Producers | US | $44.7B | $20.6B | 23% | 8.4 | 13.3 | $0.9B | 337% | 0.7% | 132 / 197 |
| 14 | `ED` | Consolidated Edison, Inc. | Utilities - Regulated Electric | US | $44.1B | $18.1B | 22% | 11.4 | 18.3 | -$1.3B | 106% | 3.0% | 119 / 114 |
| 15 | `WEC` | WEC Energy Group, Inc. | Utilities - Regulated Electric | US | $38.7B | $10.3B | 25% | 15.2 | 19.4 | -$2.0B | 154% | 3.5% | 117 / 122 |
| 16 | `PEG` | Public Service Enterprise Group | Utilities - Regulated Electric | US | $36.7B | $12.3B | 22% | 14.5 | 15.9 | -$0.3B | 148% | 3.6% | 74 / 82 |
| 17 | `AWK` | American Water Works Company, I | Utilities - Regulated Water | US | $31.5B | $5.3B | 38% | 16.1 | 24.0 | -$1.6B | 138% | 2.3% | 158 / 141 |
| 18 | `PCG` | Pacific Gas & Electric Co. | Utilities - Regulated Electric | US | $30.8B | $25.8B | 23% | 9.1 | 7.8 | -$6.5B | 188% | 1.4% | 14 / 18 |
| 19 | `FTS` | Fortis Inc. | Utilities - Regulated Electric | CA | $30.5B | $8.7B | 29% | 12.1 | 21.4 | -$2.0B | 135% | 3.1% | 59 / 56 |
| 20 | `AEE` | Ameren Corporation | Utilities - Regulated Electric | US | $30.2B | $8.6B | 29% | 13.2 | 18.7 | -$2.5B | 157% | 2.8% | 109 / 119 |

## 5. Next-Run Verification Flags (`Lessons slot` Targets)

- `NEE` (NextEra Energy, Inc.): elevated D/E 153% (check debt maturity ladder & interest coverage); negative FCF -$21.2B (separate growth/grid capex from maintenance).
- `SO` (Southern Company (The)): elevated D/E 168% (check debt maturity ladder & interest coverage); negative FCF -$5.1B (separate growth/grid capex from maintenance).
- `DUK` (Duke Energy Corporation (Holdin): elevated D/E 163% (check debt maturity ladder & interest coverage); negative FCF -$6.0B (separate growth/grid capex from maintenance).
- `CEG` (Constellation Energy Corporatio): negative FCF -$5.4B (separate growth/grid capex from maintenance); low/missing Div Yld (0.7%).
- `NGG` (National Grid Transco, PLC Nati): rich EV/EBITDA 68.7x; negative FCF -$6.4B (separate growth/grid capex from maintenance).
- `AEP` (American Electric Power Company): elevated D/E 162% (check debt maturity ladder & interest coverage); negative FCF -$7.8B (separate growth/grid capex from maintenance).
- `D` (Dominion Energy, Inc.): elevated D/E 162% (check debt maturity ladder & interest coverage); negative FCF -$7.8B (separate growth/grid capex from maintenance).
- `BIP` (Brookfield Infrastructure Partn): elevated D/E 202% (check debt maturity ladder & interest coverage); consensus target below price (-1%).
- `SRE` (DBA Sempra): negative FCF -$11.4B (separate growth/grid capex from maintenance).
- `XEL` (Xcel Energy Inc.): elevated D/E 168% (check debt maturity ladder & interest coverage); negative FCF -$8.3B (separate growth/grid capex from maintenance).

## 6. Refresh & Deep-Research Workflow

1. **Refresh this sector live:** `~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --sector utilities --top 20 --out-dir ~/.gemini/skills`
2. **Verify SEC filings:** Cross-check outlier leverage, FCF, AFFO, or margin items against `https://data.sec.gov/api/xbrl/companyfacts/CIK<10-digit>.json` (with a descriptive `User-Agent` header).
3. **Run multi-agent analysis:** Invoke `tradingagents` CLI or `TradingAgentsGraph` (`~/Cazador0/TradingAgents_main`) using the FRED aliases in Section 3 for macro grounding.