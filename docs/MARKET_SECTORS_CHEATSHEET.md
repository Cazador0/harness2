# US Market Sectors & Multi-Harness Integration Cheatsheet

Snapshot date: `2026-12-15` | Taxonomy: **11 GICS / Yahoo Finance sectors**, **145 industries**, **12 ontology skills** (`market-sector-ontology` + 11 `sector-*`).

## 1. Framework CLI Cheatsheet (`refresh_sector_ontology.py`)

```bash
# 1. Offline verification (11 sectors, 145 industries, dedup, FX, 8-gate IT GARP, repo sync & harness2 export)
~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --self-test

# 2. Live refresh of all 12 skills (11 sectors + master router) from Yahoo Finance
~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --all --top 20 --out-dir ~/.gemini/skills

# 3. Live refresh of a single sector (preserves Section 4B Quality/GARP table for technology)
~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --sector technology --top 20 --out-dir ~/.gemini/skills

# 4. Sync all 12 skills + cheatsheet (+ .clawness/memory.md) into repositories
~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py \
  --out-dir ~/.gemini/skills --sync-repo ~/Cazador0/TradingAgents_main --sync-repo ~/Cazador0/harness2

# 5. Export validated harness2 c1..c8 component trees (opencode or codex surface)
~/Cazador0/harness2/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py \
  --out-dir ~/.gemini/skills --export-harness2 /tmp/h2-sectors --surface opencode
```

## 2. All 11 US Equity Market Sectors (GICS ↔ Yahoo Finance)

| GICS | Yahoo Sector (`key`) | Skill | Schema | Inds | Macro Regime | FRED Drivers (`fred.py`) |
|---|---|---|---|---|---|---|
| `15` Materials | Basic Materials (`basic-materials`) | `sector-basic-materials` | `cyclical_commodity` | 14 | Early-to-Mid Cycle / Commodity Reflation | `industrial_production`, `dollar_index`, `housing_starts`, `cpi` |
| `50` Communication Services | Communication Services (`communication-services`) | `sector-communication-services` | `standard` | 7 | Barbell: Secular Ad/Platform Growth + Defensive Telecom Yield | `retail_sales`, `10y_treasury`, `consumer_sentiment` |
| `25` Consumer Discretionary | Consumer Cyclical (`consumer-cyclical`) | `sector-consumer-cyclical` | `standard` | 23 | Early Recovery / Rate- & Employment-Sensitive Cyclical | `retail_sales`, `unemployment`, `10y_treasury`, `consumer_sentiment` |
| `30` Consumer Staples | Consumer Defensive (`consumer-defensive`) | `sector-consumer-defensive` | `standard` | 12 | Late-Cycle / Recession-Resistant Defensive | `cpi`, `core_pce`, `dollar_index`, `10y_treasury` |
| `10` Energy | Energy (`energy`) | `sector-energy` | `cyclical_commodity` | 8 | Late-Cycle / Supply-Constrained Inflation Hedge | `cpi`, `industrial_production`, `dollar_index` |
| `40` Financials | Financial Services (`financial-services`) | `sector-financial-services` | `financials` | 15 | Early-to-Mid Cycle / Yield-Curve & Credit-Cycle Sensitive | `yield_curve`, `fed_funds_rate`, `unemployment`, `vix` |
| `35` Health Care | Healthcare (`healthcare`) | `sector-healthcare` | `standard` | 11 | Defensive Core + Patent/Pipeline Innovation Barbell | `cpi`, `payrolls`, `10y_treasury` |
| `20` Industrials | Industrials (`industrials`) | `sector-industrials` | `standard` | 25 | Mid-Cycle / Capex, Reshoring, Grid & Defense Supercycle | `industrial_production`, `real_gdp`, `housing_starts`, `10y_treasury` |
| `60` Real Estate | Real Estate (`real-estate`) | `sector-real-estate` | `rate_income` | 12 | Rate-Sensitive Yield & Tangible Asset Inflation Hedge | `10y_treasury`, `fed_funds_rate`, `cpi`, `housing_starts` |
| `45` Information Technology | Technology (`technology`) | `sector-technology` | `standard` | 12 | Secular AI / Capex Growth & Long-Duration Valuation | `10y_treasury`, `industrial_production`, `dollar_index` |
| `55` Utilities | Utilities (`utilities`) | `sector-utilities` | `rate_income` | 6 | Defensive Bond-Proxy + AI Power-Load Capex Cycle | `10y_treasury`, `fed_funds_rate`, `industrial_production` |

## 3. Four Sector Accounting Schemas & Screening Guardrails

- `standard` (`technology`, `healthcare`, `industrials`, `consumer-cyclical`, `consumer-defensive`, `communication-services`): evaluate `Rev YoY`, `Gross/Operating Margin`, `FCF`, `Fwd P/E`, `D/E` (watch SBC in Tech, ASC 842 leases in Retail, IPR&D/MLR in Healthcare, backlog in Industrials).
- `cyclical_commodity` (`energy`, `basic-materials`): evaluate `EV/EBITDA`, `FCF breakeven`, and mid-cycle margins; never extrapolate single-digit P/E at peak commodity/crack-spread margins.
- `financials` (`financial-services`): evaluate `ROE`, `P/B`, `NIM`, `Combined Ratio`, `Div Yld`; ignore `freeCashflow`, `grossMargins` (`0%`), `EV/EBITDA`, and deposit-distorted `D/E`.
- `rate_income` (`real-estate`, `utilities`): evaluate `Div Yld`, `EV/EBITDA`, `D/E`, and debt maturity; use **FFO/AFFO** instead of GAAP P/E for REITs and separate regulated growth capex (`negative FCF`) in Utilities.
- **Technology 8-Gate Quality & GARP Screen (`sector-technology` Section 4B):** `Mkt Cap >= $70B`, `Rev YoY >= 12%`, `GAAP Op Mgn >= 13%`, `TTM FCF >= $1.5B`, `0 < Fwd P/E <= 35x`, `D/E <= 110%` (or `n/a`), `Rating in {strong_buy, buy}`, `Target > Price` (`2026-12-14` leaders: `NVDA`, `AVGO`, `TSM`, `MSFT`, `MU`, `ASML`, `LRCX`, `AMAT`, `ANET`, `KLAC`, `APH`, `ADI`, `AMD`, `NOW`, `CRM`, `AAPL`, `MRVL`, `SAP`, `CDNS`, `INTU`; excludes `ANT`, `PANW`, `ORCL`, `INTC`, `IBM`, `CRWD`, `PLTR`, `SKHY`).

## 4. Repository, Skill & Plugin Integration Matrix

| Layer / Target | Discovery Paths | Trigger / Sync Mechanism | Verification Gate |
|---|---|---|---|
| **Antigravity Skills** | `~/.gemini/skills/{market-sector-ontology,sector-*}` | Progressive disclosure (`SKILL.md` frontmatter `name` + `description`); persisted across VMs via `save_skill` & `.agents/environment.json` | `refresh_sector_ontology.py --self-test` |
| **`Cazador0/TradingAgents_main`** | `.agents/skills/*`, `research/MARKET_SECTORS_CHEATSHEET.md`, `.clawness/memory.md` | `--sync-repo` copies 12 skills + cheatsheet + `## Always` Clawness pointer (`<=120` chars); `.agents/environment.json` mirrors `.agents/skills/` to `~/.gemini/skills/` on boot | `ruff check . && pytest tests/test_sector_ontology.py -q` |
| **`Cazador0/harness2` (`OPENCODE_SURFACE`)** | `skills/<name>/SKILL.md` (`c6`), `guardrails.md` (`c2`, `24,000` char cap) | `export_harness2_tree(..., 'opencode')` adds ``- When <desc>, load the `<name>` skill.`` autotrigger lines (`~4.4k / 24k` chars) | `tree.validate()` + `assert_tree_has_no_grader_verdicts()` |
| **`Cazador0/harness2` (`CODEX_SURFACE`)** | `.agents/skills/<name>/SKILL.md` (`c6`), `AGENTS.md` (`c1`, `8,000` char cap) | `export_harness2_tree(..., 'codex')` adds `- When <desc>, read .agents/skills/<name>/SKILL.md and follow it.` autotrigger lines (`~4.7k / 8k` chars) | `tree.validate()` + `pytest tests/test_sector_ontology_harness.py -q` |
| **`Cazador0/ponytail`** | `AGENTS.md`, `.agents/rules/ponytail.md`, 20 plugin hosts | Enforces minimal diffs, caller tracing, `ruff`/pytest self-checks, and `Skipped:` / `Risks:` closure on all skill/repo changes | `node scripts/check-rule-copies.js && npm test` |

*Source skills root inspected: `/home/antigravity/.gemini/skills`.*
