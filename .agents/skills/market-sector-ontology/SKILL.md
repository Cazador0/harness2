---
name: market-sector-ontology
description: 'Master equity market sector ontology across all 11 GICS / Yahoo Finance sectors and 145 industries: macro regime classification, cross-sector KPI/accounting rules, FRED macro drivers, benchmark ETFs, routing to all 11 sector-* skills, and the live refresh script. Use when classifying tickers, rotating across sectors, or refreshing sector skills.'
---
# Equity Market Sector Ontology & Skill Router

Snapshot date: `2026-12-11` | Coverage: all **11 GICS / Yahoo Finance sectors** and **145 industries**, replacing the single-sector IT snapshot with a complete sector-ontology skill suite.

## 1. Master 11-Sector Ontology & Skill Routing Table

| GICS | Yahoo Sector / Key | Skill Name | Index | Mkt Cap | Weight | Inds | Top ETFs | Top 3 US-Listed Leaders |
|---|---|---|---|---|---|---|---|---|
| `15` Materials | Basic Materials (`basic-materials`) | `sector-basic-materials` | `^YH101` | $2.03T | 2.45% | 14 | `XLB/VAW/XME` | `LIN`, `BHP`, `RIO` |
| `50` Communication Services | Communication Services (`communication-services`) | `sector-communication-services` | `^YH308` | $7.21T | 8.70% | 7 | `XLC/VOX/FCOM` | `GOOGL`, `META`, `NFLX` |
| `25` Consumer Discretionary | Consumer Cyclical (`consumer-cyclical`) | `sector-consumer-cyclical` | `^YH102` | $8.03T | 9.69% | 23 | `XLY/VCR/ITB` | `AMZN`, `TSLA`, `HD` |
| `30` Consumer Staples | Consumer Defensive (`consumer-defensive`) | `sector-consumer-defensive` | `^YH205` | $4.12T | 4.97% | 12 | `XLP/VDC/FSTA` | `WMT`, `COST`, `KO` |
| `10` Energy | Energy (`energy`) | `sector-energy` | `^YH309` | $4.10T | 4.95% | 8 | `XLE/VDE/AMLP` | `XOM`, `CVX`, `SHEL` |
| `40` Financials | Financial Services (`financial-services`) | `sector-financial-services` | `^YH103` | $11.29T | 13.61% | 15 | `XLF/VFH/KBWB` | `BRK-B`, `JPM`, `V` |
| `35` Health Care | Healthcare (`healthcare`) | `sector-healthcare` | `^YH206` | $8.67T | 10.45% | 11 | `XLV/VHT/IBB` | `LLY`, `JNJ`, `ABBV` |
| `20` Industrials | Industrials (`industrials`) | `sector-industrials` | `^YH310` | $8.67T | 10.45% | 25 | `XLI/PAVE/ITA` | `SPCX`, `GE`, `RTX` |
| `60` Real Estate | Real Estate (`real-estate`) | `sector-real-estate` | `^YH104` | $1.75T | 2.12% | 12 | `VNQ/SCHH/DFAR` | `WELL`, `PLD`, `EQIX` |
| `45` Information Technology | Technology (`technology`) | `sector-technology` | `^YH311` | $25.34T | 30.56% | 12 | `QQQ/VGT/XLK` | `AAPL`, `MSFT`, `NVDA` |
| `55` Utilities | Utilities (`utilities`) | `sector-utilities` | `^YH207` | $1.70T | 2.05% | 6 | `XLU/VPU/FUTY` | `NEE`, `SO`, `DUK` |

## 2. Macro Regime & Cycle Rotation Map

| Macro / Rate Regime | Favored Sectors | Headwind Sectors | Key FRED Indicators (`fred.py`) |
|---|---|---|---|
| Early Recovery / Falling Yields | `sector-consumer-cyclical`, `sector-financial-services`, `sector-real-estate` | `sector-consumer-defensive`, `sector-utilities` | `yield_curve`, `10y_treasury`, `initial_claims`, `housing_starts` |
| Mid-Cycle / Capex & AI Expansion | `sector-technology`, `sector-industrials`, `sector-communication-services` | Bond proxies when yields rise | `industrial_production`, `real_gdp`, `retail_sales` |
| Late-Cycle / Reflation & Supply Shock | `sector-energy`, `sector-basic-materials` | Rate-sensitive `sector-real-estate`, long-duration growth | `cpi`, `core_pce`, `dollar_index`, `inflation_expectations` |
| Contraction / Defensive Quality | `sector-healthcare`, `sector-consumer-defensive`, `sector-utilities` | High-beta `sector-consumer-cyclical`, leveraged cyclicals | `unemployment`, `vix`, `fed_funds_rate`, `consumer_sentiment` |

## 3. Cross-Sector Fundamental & Accounting Crosswalk

- **Standard Operating Corporates** (`sector-technology`, `sector-healthcare`, `sector-industrials`, `sector-consumer-cyclical`, `sector-consumer-defensive`, `sector-communication-services`): evaluate `Revenue YoY`, `Gross/Operating Margin`, `FCF conversion`, `Fwd P/E`, and `D/E` (watch SBC in Tech, lease capitalization in Retail, IPR&D/MLR in Healthcare, and backlog/book-to-bill in Industrials).
- **Commodity Cyclicals** (`sector-energy`, `sector-basic-materials`): evaluate `EV/EBITDA` and `FCF` at *mid-cycle* prices; avoid extrapolating single-digit P/E ratios at cyclical margin peaks.
- **Financial Intermediation** (`sector-financial-services`): evaluate `ROE/ROTCE`, `P/B`, `NIM`, `Combined Ratio`, `Fwd P/E`, and `Div Yld`; **ignore** bank `FCF`, `grossMargins` (`0%`), `EV/EBITDA`, and `D/E` distorted by customer deposits and insurance float.
- **Rate-Sensitive Income / Regulated Capex** (`sector-real-estate`, `sector-utilities`): evaluate `Div Yld`, `EV/EBITDA`, `D/E`, and balance-sheet maturity; replace GAAP `P/E` with **FFO/AFFO** in REITs and separate growth grid capex (negative FCF) from rate-base earnings in Utilities.

## 4. Repeatable Refresh Workflow

Use the bundled [refresh_sector_ontology.py](./scripts/refresh_sector_ontology.py) script (requires `~/Cazador0/TradingAgents_main/.venv/bin/python` with `yfinance`):

```bash
# Verify filtering, dual-class deduplication, unit scaling, and 145-industry coverage offline
~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --self-test

# Refresh all 11 sector skills + master router live from Yahoo Finance
~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --all --top 20 --out-dir ~/.gemini/skills

# Refresh a single sector (e.g. energy or financial-services)
~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --sector energy --top 20 --out-dir ~/.gemini/skills

# Sync all 12 skills + MARKET_SECTORS_CHEATSHEET.md (+ .clawness/memory.md) into repositories
~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --out-dir ~/.gemini/skills --sync-repo ~/Cazador0/TradingAgents_main --sync-repo ~/Cazador0/harness2

# Export validated harness2 c1..c8 component trees (opencode or codex surface) and/or write cheatsheet
~/Cazador0/harness2/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --out-dir ~/.gemini/skills --export-harness2 /tmp/h2-sectors --surface opencode --cheatsheet /tmp/MARKET_SECTORS_CHEATSHEET.md
```

- **Verification & Audit:** Always cross-check outlier names against `data.sec.gov/api/xbrl/companyfacts/` (with a descriptive `User-Agent`) before acting on unaudited Yahoo TTM consensus data, and note universe/exchange limits (`US exchanges`, single class per issuer).