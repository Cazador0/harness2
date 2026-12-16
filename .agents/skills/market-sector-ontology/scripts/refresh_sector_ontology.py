#!/usr/bin/env python3
"""Refresh and render the 12 market-sector ontology skills from live Yahoo Finance data.

Produces 1 master router skill (`market-sector-ontology`) plus 11 sector-specific
skills (`sector-<key>`) covering all 11 Yahoo Finance / GICS sectors and 145 industries.
Run `--self-test` offline to verify filtering, deduplication, unit formatting, and
145-industry + FRED alias coverage.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import sys
import time
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

PRIMARY_US_EXCHANGES = ("NMS", "NYQ", "ASE", "NGM", "NCM", "BTS", "PCX")
PREFERRED_RE = re.compile(r"(?:-P[A-Z0-9]*$|\.PR$|-WT$|-UN$)", re.IGNORECASE)
PREFERRED_NAME_RE = re.compile(r"\b(?:depositar\w*|preferred|preference)\b", re.IGNORECASE)
COMPANY_SUFFIX_RE = re.compile(
    r"\b(?:incorporated|inc|corporation|corp|limited|ltd|plc|public|company|co|holdings|holding|group|"
    r"sa|s\.a\.|nv|n\.v\.|se|ag|ab|lp|llc|class\s+[a-z]|series\s+[a-z]|new)\b",
    re.IGNORECASE,
)

# Verified against TradingAgents_main/tradingagents/dataflows/fred.py MACRO_SERIES.
VALID_FRED_ALIASES = frozenset({
    "fed_funds_rate", "2y_treasury", "10y_treasury", "30y_treasury", "yield_curve",
    "cpi", "core_cpi", "pce", "core_pce", "inflation_expectations",
    "real_gdp", "gdp", "industrial_production", "unemployment", "payrolls",
    "initial_claims", "m2", "vix", "dollar_index", "consumer_sentiment",
    "housing_starts", "retail_sales",
})


@dataclass(frozen=True)
class SectorSpec:
    skill_name: str
    yahoo_key: str
    yahoo_name: str
    gics_code: str
    gics_name: str
    macro_regime: str
    table_schema: str  # standard | cyclical_commodity | financials | rate_income
    role_summary: str
    value_chain: tuple[tuple[str, tuple[str, ...]], ...]
    primary_kpis: tuple[str, ...]
    accounting_traps: tuple[str, ...]
    fred_drivers: tuple[tuple[str, str], ...]  # (fred_alias, impact_note)


SECTORS: tuple[SectorSpec, ...] = (
    SectorSpec(
        skill_name="sector-basic-materials",
        yahoo_key="basic-materials",
        yahoo_name="Basic Materials",
        gics_code="15",
        gics_name="Materials",
        macro_regime="Early-to-Mid Cycle / Commodity Reflation",
        table_schema="cyclical_commodity",
        role_summary="Upstream mining, metals refining, chemicals, agricultural inputs, and forest/construction materials.",
        value_chain=(
            ("Upstream Extraction & Metals", ("Gold", "Silver", "Copper", "Aluminum", "Other Industrial Metals & Mining", "Other Precious Metals & Mining", "Coking Coal")),
            ("Chemicals & Steel Processing", ("Chemicals", "Specialty Chemicals", "Steel")),
            ("Ag, Building & Forest Inputs", ("Agricultural Inputs", "Building Materials", "Lumber & Wood Production", "Paper & Paper Products")),
        ),
        primary_kpis=(
            "EV/EBITDA and Fwd P/E normalized against mid-cycle commodity prices (avoid buying cyclical troughs on peak earnings)",
            "Operating margin, cash-cost / AISC curve position, and capex-to-depreciation reinvestment",
            "Net leverage (D/E), free cash flow conversion, and capital return yield (dividends + buybacks)",
        ),
        accounting_traps=(
            "Low trailing or forward P/E at cycle peaks often signals peak commodity margins rather than cheapness.",
            "Inventory valuation swings (LIFO/FIFO), environmental remediation liabilities, and mining depletion capex distort GAAP EPS.",
            "Strong USD (`dollar_index`) typically compresses USD-denominated metals and chemical realizations.",
        ),
        fred_drivers=(
            ("industrial_production", "Tracks manufacturing and industrial demand for steel, copper, aluminum, and chemicals."),
            ("dollar_index", "Inverse USD relationship with global commodity prices and export competitiveness."),
            ("housing_starts", "Drives lumber, aggregates, building materials, and coatings volumes."),
            ("cpi", "Broad inflation pass-through and real-asset hedging demand."),
        ),
    ),
    SectorSpec(
        skill_name="sector-communication-services",
        yahoo_key="communication-services",
        yahoo_name="Communication Services",
        gics_code="50",
        gics_name="Communication Services",
        macro_regime="Barbell: Secular Ad/Platform Growth + Defensive Telecom Yield",
        table_schema="standard",
        role_summary="Digital ad/search/social platforms, interactive gaming, streaming/media, and wired/wireless telecom carriers.",
        value_chain=(
            ("Digital Platforms & AdTech", ("Internet Content & Information", "Advertising Agencies")),
            ("Media, Gaming & Publishing", ("Entertainment", "Electronic Gaming & Multimedia", "Broadcasting", "Publishing")),
            ("Telecom Connectivity", ("Telecom Services",)),
        ),
        primary_kpis=(
            "Revenue growth, operating margin, and FCF conversion after AI/data-center or 5G spectrum capex",
            "Platform monetization (ARPU, ad impressions/pricing) vs. telecom net debt/EBITDA and dividend sustainability",
            "Forward P/E and EV/EBITDA relative to ROIC and content amortization intensity",
        ),
        accounting_traps=(
            "Capitalized content libraries (streaming/gaming) and spectrum licenses create large D&A vs. cash-outlay timing gaps.",
            "Dual-class voting shares (`GOOGL`/`GOOG`, `FOXA`/`FOX`) inflate screener lists unless deduplicated per issuer.",
            "Telecom carriers carry high debt/equity from network and spectrum auctions; compare FCF after dividends.",
        ),
        fred_drivers=(
            ("retail_sales", "Supports digital and brand advertising budgets across consumer-facing platforms."),
            ("10y_treasury", "Discount-rate pressure on long-duration platform multiples and telecom debt refinancing."),
            ("consumer_sentiment", "Influences discretionary streaming, gaming, and live entertainment spend."),
        ),
    ),
    SectorSpec(
        skill_name="sector-consumer-cyclical",
        yahoo_key="consumer-cyclical",
        yahoo_name="Consumer Cyclical",
        gics_code="25",
        gics_name="Consumer Discretionary",
        macro_regime="Early Recovery / Rate- & Employment-Sensitive Cyclical",
        table_schema="standard",
        role_summary="E-commerce, autos, homebuilders, specialty retail, apparel/luxury, restaurants, lodging, and leisure.",
        value_chain=(
            ("Autos, EVs & Housing Durables", ("Auto Manufacturers", "Auto Parts", "Auto & Truck Dealerships", "Recreational Vehicles", "Residential Construction", "Furnishings, Fixtures & Appliances")),
            ("Omnichannel & Specialty Retail", ("Internet Retail", "Home Improvement Retail", "Apparel Retail", "Department Stores", "Specialty Retail", "Packaging & Containers")),
            ("Apparel, Footwear & Luxury", ("Apparel Manufacturing", "Footwear & Accessories", "Luxury Goods", "Textile Manufacturing")),
            ("Travel, Dining & Leisure", ("Restaurants", "Lodging", "Resorts & Casinos", "Gambling", "Travel Services", "Leisure", "Personal Services")),
        ),
        primary_kpis=(
            "Same-store sales / comp traffic, gross margin stability (markdown pressure), and inventory days",
            "Operating leverage, free cash flow, and lease-adjusted leverage (D/E)",
            "Forward P/E vs. unit expansion runway and store/fleet capital intensity",
        ),
        accounting_traps=(
            "Operating lease capitalization (ASC 842) inflates reported `debtToEquity` for brick-and-mortar retailers and restaurants.",
            "Captive auto finance arms (`Auto Manufacturers`) mix industrial cash flows with financial-subsidiary debt.",
            "High headline revenue growth from promotional discounting can mask gross-margin erosion.",
        ),
        fred_drivers=(
            ("retail_sales", "Direct read on discretionary spending momentum across e-commerce, apparel, and autos."),
            ("unemployment", "Primary downside risk to consumer credit, dining, travel, and big-ticket durables."),
            ("10y_treasury", "Drives mortgage rates (homebuilders/home improvement) and auto loan affordability."),
            ("consumer_sentiment", "Leading indicator for big-ticket discretionary demand and travel bookings."),
        ),
    ),
    SectorSpec(
        skill_name="sector-consumer-defensive",
        yahoo_key="consumer-defensive",
        yahoo_name="Consumer Defensive",
        gics_code="30",
        gics_name="Consumer Staples",
        macro_regime="Late-Cycle / Recession-Resistant Defensive",
        table_schema="standard",
        role_summary="Essential food, beverages, household/personal products, discount/grocery retail, agribusiness, and tobacco.",
        value_chain=(
            ("Branded Food & Beverages", ("Beverages - Non-Alcoholic", "Beverages - Brewers", "Beverages - Wineries & Distilleries", "Packaged Foods", "Confectioners")),
            ("Household, Tobacco & Ag Supply", ("Household & Personal Products", "Tobacco", "Farm Products", "Food Distribution")),
            ("Essential Retail & Education", ("Discount Stores", "Grocery Stores", "Education & Training Services")),
        ),
        primary_kpis=(
            "Price vs. unit-volume mix (pricing power without private-label share loss)",
            "Gross margin recovery from input-cost disinflation, FCF conversion (>90% of net income), and dividend coverage",
            "Forward P/E premium vs. low-to-mid single-digit organic sales growth",
        ),
        accounting_traps=(
            "Thin-margin grocery/warehouse clubs run high asset turnover and low operating margins (2–5%); judge on ROIC, not op margin alone.",
            "M&A-heavy CPG peers carry goodwill and high `debtToEquity` after debt-funded brand rollups.",
            "FX translation headwinds from strong USD (`dollar_index`) often mask constant-currency organic growth.",
        ),
        fred_drivers=(
            ("cpi", "Input-cost inflation vs. shelf-price realization and consumer trade-down risk."),
            ("core_pce", "Measures underlying household spending resilience on everyday essentials."),
            ("dollar_index", "Multinational staples derive large shares of revenue overseas; strong USD reduces reported sales."),
            ("10y_treasury", "Bond-proxy valuation competition for steady dividend payers."),
        ),
    ),
    SectorSpec(
        skill_name="sector-energy",
        yahoo_key="energy",
        yahoo_name="Energy",
        gics_code="10",
        gics_name="Energy",
        macro_regime="Late-Cycle / Supply-Constrained Inflation Hedge",
        table_schema="cyclical_commodity",
        role_summary="Integrated oil & gas majors, upstream E&P, oilfield services/drilling, midstream pipelines, refining, coal, and uranium.",
        value_chain=(
            ("Upstream & Integrated Producers", ("Oil & Gas Integrated", "Oil & Gas E&P", "Thermal Coal", "Uranium")),
            ("Oilfield Services & Drilling", ("Oil & Gas Equipment & Services", "Oil & Gas Drilling")),
            ("Midstream Transport & Refining", ("Oil & Gas Midstream", "Oil & Gas Refining & Marketing")),
        ),
        primary_kpis=(
            "Free cash flow breakeven oil/gas price, EV/EBITDA, and shareholder return yield (base + variable dividend + buybacks)",
            "Reserve replacement / proved reserve life and finding & development (F&D) costs for E&Ps; fee-based share for Midstream",
            "Balance sheet conservatism (low D/E) vs. crack-spread sensitivity in Refining",
        ),
        accounting_traps=(
            "Refining margins (`Oil & Gas Refining & Marketing`) and E&P multiples invert at cycle extremes (single-digit P/E at peak crack spreads).",
            "Midstream MLPs/corporations show high `debtToEquity` and heavy depreciation; evaluate distributable cash flow (DCF) and contract coverage.",
            "Successful-efforts vs. full-cost accounting and non-cash impairments distort trailing GAAP net margins.",
        ),
        fred_drivers=(
            ("cpi", "Energy prices directly drive headline inflation and inflation-hedge capital flows."),
            ("industrial_production", "Tracks global/domestic freight, petrochemical, and power energy demand."),
            ("dollar_index", "Stronger USD tends to weigh on USD-priced crude and LNG benchmarks."),
        ),
    ),
    SectorSpec(
        skill_name="sector-financial-services",
        yahoo_key="financial-services",
        yahoo_name="Financial Services",
        gics_code="40",
        gics_name="Financials",
        macro_regime="Early-to-Mid Cycle / Yield-Curve & Credit-Cycle Sensitive",
        table_schema="financials",
        role_summary="Diversified/regional banks, payment networks, insurers, asset managers, investment banks, exchanges, and mortgage finance.",
        value_chain=(
            ("Banking & Credit Networks", ("Banks - Diversified", "Banks - Regional", "Credit Services", "Mortgage Finance")),
            ("Capital Markets, Asset Mgmt & Exchanges", ("Asset Management", "Capital Markets", "Financial Data & Stock Exchanges", "Financial Conglomerates")),
            ("Insurance & Reinsurance", ("Insurance - Diversified", "Insurance - Property & Casualty", "Insurance - Life", "Insurance - Reinsurance", "Insurance - Specialty", "Insurance Brokers")),
            ("SPACs / Shell Vehicles", ("Shell Companies",)),
        ),
        primary_kpis=(
            "Return on Equity (ROE / ROTCE) and Price-to-Book (P/B or P/TBV) for banks and insurers",
            "Net interest margin (NIM), CET1 capital / combined ratio (P&C insurers), and fee-based AUM / transaction volume growth",
            "Forward P/E, dividend yield, and credit-loss reserve adequacy",
        ),
        accounting_traps=(
            "Never judge banks/insurers on `freeCashflow`, `grossMargins` (0%), `EV/EBITDA`, or `debtToEquity` — customer deposits and policy float make standard non-financial cash/debt metrics meaningless.",
            "Payment networks (`V`, `MA`) and data exchanges trade at tech-like multiples on asset-light fee streams, unlike balance-sheet lenders.",
            "Regional banks and life insurers hold unrealized AFS/HTM bond duration risk when yields spike (`10y_treasury`).",
        ),
        fred_drivers=(
            ("yield_curve", "Steepening `10y_2y_spread` expands bank net interest margins and lending profitability."),
            ("fed_funds_rate", "Sets short-term funding costs, deposit betas, and money-market fee yields."),
            ("unemployment", "Leading indicator for consumer card, auto, and CRE loan charge-offs."),
            ("vix", "Elevated volatility boosts exchange/trading revenue while pressuring ECM/M&A underwriting and credit spreads."),
        ),
    ),
    SectorSpec(
        skill_name="sector-healthcare",
        yahoo_key="healthcare",
        yahoo_name="Healthcare",
        gics_code="35",
        gics_name="Health Care",
        macro_regime="Defensive Core + Patent/Pipeline Innovation Barbell",
        table_schema="standard",
        role_summary="Large-cap pharma, biotech, medical devices/instruments, diagnostics, managed care insurers, hospitals, and drug distributors.",
        value_chain=(
            ("Biopharma & Drug Discovery", ("Drug Manufacturers - General", "Drug Manufacturers - Specialty & Generic", "Biotechnology")),
            ("MedTech, Tools & Diagnostics", ("Medical Devices", "Medical Instruments & Supplies", "Diagnostics & Research")),
            ("Care Delivery, Payers & Distribution", ("Healthcare Plans", "Medical Care Facilities", "Medical Distribution", "Pharmaceutical Retailers", "Health Information Services")),
        ),
        primary_kpis=(
            "Patent-cliff LOE schedule vs. Phase 3 pipeline NPV for Biopharma; procedure volume growth for MedTech",
            "Medical loss ratio (MLR) for managed care (`Healthcare Plans`) vs. gross/operating margin and FCF conversion",
            "Forward P/E, R&D-to-sales intensity, and post-M&A leverage (D/E)",
        ),
        accounting_traps=(
            "Acquired IPR&D write-offs and milestone charges distort pharma GAAP trailing P/E and operating margins.",
            "Medical distributors (`Medical Distribution`) carry huge revenue with ~1–2% operating margins; focus on ROIC and working-capital FCF.",
            "Early-stage Biotech often shows negative FCF/margins and depends on FDA readouts and capital markets rather than TTM ratios.",
        ),
        fred_drivers=(
            ("cpi", "Medical cost inflation vs. Medicare/commercial reimbursement pricing power."),
            ("payrolls", "Employer-sponsored commercial health plan enrollment tracks formal labor market health."),
            ("10y_treasury", "Long-duration pre-profit biotech valuations move inversely with real yields."),
        ),
    ),
    SectorSpec(
        skill_name="sector-industrials",
        yahoo_key="industrials",
        yahoo_name="Industrials",
        gics_code="20",
        gics_name="Industrials",
        macro_regime="Mid-Cycle / Capex, Reshoring, Grid & Defense Supercycle",
        table_schema="standard",
        role_summary="Aerospace & defense, electrical/grid equipment, machinery, engineering/construction, railroads, freight, and business services.",
        value_chain=(
            ("Aerospace, Defense & Security", ("Aerospace & Defense", "Security & Protection Services")),
            ("Machinery, Power & Equipment", ("Specialty Industrial Machinery", "Farm & Heavy Construction Machinery", "Electrical Equipment & Parts", "Building Products & Equipment", "Tools & Accessories", "Metal Fabrication", "Pollution & Treatment Controls")),
            ("Engineering, Infrastructure & Waste", ("Engineering & Construction", "Infrastructure Operations", "Waste Management", "Conglomerates")),
            ("Transport, Freight & Airlines", ("Railroads", "Integrated Freight & Logistics", "Trucking", "Airlines", "Airports & Air Services", "Marine Shipping")),
            ("Distribution, Rental & Business Svcs", ("Industrial Distribution", "Rental & Leasing Services", "Consulting Services", "Specialty Business Services", "Staffing & Employment Services", "Business Equipment & Supplies")),
        ),
        primary_kpis=(
            "Book-to-bill ratio, backlog duration, and aftermarket/service revenue mix",
            "Operating margin expansion, incremental margins, and FCF conversion (>90% target for compounders)",
            "Forward P/E, ROIC, and leverage (D/E) across asset-heavy transport vs. asset-light services",
        ),
        accounting_traps=(
            "Airlines and rental fleets carry high lease/equipment debt and fuel/cycle volatility despite low headline P/E.",
            "Fixed-price defense and E&C contracts are exposed to cost-overrun write-downs under percentage-of-completion accounting.",
            "Industrial distributors look low-margin compared with OEMs, but counter-cyclical working-capital releases protect FCF in downturns.",
        ),
        fred_drivers=(
            ("industrial_production", "Core macro coincident indicator for machinery, electrical equipment, and freight."),
            ("real_gdp", "Supports commercial aerospace, parcel/rail volumes, and non-residential capex."),
            ("housing_starts", "Drives HVAC, building products, and equipment rental utilization."),
            ("10y_treasury", "Affects project financing for private construction and heavy equipment purchases."),
        ),
    ),
    SectorSpec(
        skill_name="sector-real-estate",
        yahoo_key="real-estate",
        yahoo_name="Real Estate",
        gics_code="60",
        gics_name="Real Estate",
        macro_regime="Rate-Sensitive Yield & Tangible Asset Inflation Hedge",
        table_schema="rate_income",
        role_summary="Industrial, data-center/tower, retail, healthcare, residential, office, and mortgage REITs plus real-estate brokerage/services.",
        value_chain=(
            ("Core Commercial & Industrial REITs", ("REIT - Industrial", "REIT - Retail", "REIT - Office", "REIT - Diversified")),
            ("Secular & Specialized REITs", ("REIT - Specialty", "REIT - Healthcare Facilities", "REIT - Residential", "REIT - Hotel & Motel")),
            ("Mortgage REITs & Services", ("REIT - Mortgage", "Real Estate Services", "Real Estate - Development", "Real Estate - Diversified")),
        ),
        primary_kpis=(
            "FFO / AFFO per share growth and Price/AFFO (never rely on GAAP P/E alone)",
            "Dividend yield, AFFO payout ratio, same-store NOI growth, and occupancy / lease spreads",
            "Net debt / EBITDA, weighted-average debt maturity, and fixed-rate debt share",
        ),
        accounting_traps=(
            "Real estate depreciation artificially depresses GAAP net income, making trailing and forward GAAP P/E look deceptively high vs. cash AFFO.",
            "Mortgage REITs (`REIT - Mortgage`) rely on short-term repo leverage; high headline dividend yields often mask book-value erosion.",
            "Development-heavy REITs show compressed or negative FCF after growth capex; separate maintenance capex from expansion.",
        ),
        fred_drivers=(
            ("10y_treasury", "Primary valuation benchmark for REIT cap-rate spreads and debt refinancing costs."),
            ("fed_funds_rate", "Controls floating-rate credit lines, construction loans, and mREIT repo funding spreads."),
            ("cpi", "Supports contractual rent escalators in industrial, retail, and residential leases."),
            ("housing_starts", "Tracks residential supply additions and commercial brokerage transaction activity."),
        ),
    ),
    SectorSpec(
        skill_name="sector-technology",
        yahoo_key="technology",
        yahoo_name="Technology",
        gics_code="45",
        gics_name="Information Technology",
        macro_regime="Secular AI / Capex Growth & Long-Duration Valuation",
        table_schema="standard",
        role_summary="Semiconductors, semicap equipment, enterprise/infrastructure software, consumer hardware, networking, IT services, and solar.",
        value_chain=(
            ("Semiconductors, Fab Equipment & Solar", ("Semiconductors", "Semiconductor Equipment & Materials", "Solar")),
            ("Enterprise Software & IT Services", ("Software - Infrastructure", "Software - Application", "Information Technology Services")),
            ("Hardware, Networking & Instruments", ("Consumer Electronics", "Computer Hardware", "Communication Equipment", "Electronic Components", "Scientific & Technical Instruments", "Electronics & Computer Distribution")),
        ),
        primary_kpis=(
            "Rule of 40 (Rev growth + FCF/operating margin) for software; gross margin & inventory/capex cycle for semis",
            "Free cash flow conversion after AI/data-center capex and stock-based compensation (SBC) dilution",
            "Forward P/E vs. consensus 2-year EPS growth and net cash / leverage (D/E)",
        ),
        accounting_traps=(
            "Heavy stock-based compensation (SBC) inflates non-GAAP operating cash flow/FCF relative to GAAP earnings in high-multiple software.",
            "Memory and semicap equipment earnings swing violently across cycles (ultra-low forward P/E at peak cycle earnings can be a trap).",
            "AI infrastructure buildouts can temporarily compress FCF (negative or low FCF despite strong operating margins) via surging capex.",
        ),
        fred_drivers=(
            ("10y_treasury", "Long-duration software/AI multiples re-rate sharply on moves in real 10Y yields."),
            ("industrial_production", "Coincident check on enterprise hardware, component, and industrial semi demand."),
            ("dollar_index", "Large global tech revenue exposure creates translation headwinds on USD spikes."),
        ),
    ),
    SectorSpec(
        skill_name="sector-utilities",
        yahoo_key="utilities",
        yahoo_name="Utilities",
        gics_code="55",
        gics_name="Utilities",
        macro_regime="Defensive Bond-Proxy + AI Power-Load Capex Cycle",
        table_schema="rate_income",
        role_summary="Regulated electric, gas, and water utilities, diversified power/gas companies, independent power producers, and renewables.",
        value_chain=(
            ("Regulated Grid & Distribution", ("Utilities - Regulated Electric", "Utilities - Regulated Gas", "Utilities - Regulated Water", "Utilities - Diversified")),
            ("Merchant Power & Renewables", ("Utilities - Independent Power Producers", "Utilities - Renewable")),
        ),
        primary_kpis=(
            "Rate-base CAGR, authorized ROE, and regulatory jurisdiction constructiveness",
            "Dividend yield, payout ratio (60–70% norm for regulated utilities), and FFO-to-Debt credit cushion",
            "Forward P/E vs. 5–8% regulated EPS growth and data-center/industrial load growth exposure",
        ),
        accounting_traps=(
            "Regulated utilities routinely report negative `freeCashflow` because multi-year grid/generation capex exceeds operating cash flow and is funded via debt/equity.",
            "High `debtToEquity` (>100–200%) is normal for rate-base assets; evaluate interest coverage and regulatory recovery lag instead.",
            "Independent Power Producers (`Utilities - Independent Power Producers`) carry merchant power price exposure unlike cost-of-service utilities.",
        ),
        fred_drivers=(
            ("10y_treasury", "Competes directly with utility dividend yields and sets long-term bond financing costs."),
            ("fed_funds_rate", "Affects short-term commercial paper and bridge financing for grid capex."),
            ("industrial_production", "Drives commercial/industrial kWh load and data-center interconnection demand."),
        ),
    ),
)

SECTOR_BY_KEY = {s.yahoo_key: s for s in SECTORS}


def norm_ind(name: str | None) -> str:
    if not name:
        return "n/a"
    return name.replace("\u2014", " - ").replace("—", " - ").strip()


def norm_website_host(url: str | None) -> str | None:
    if not url:
        return None
    raw = url.strip()
    if not raw:
        return None
    if "://" not in raw:
        raw = f"https://{raw}"
    host = urlparse(raw).netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    return host or None


def normalize_company_stem(name: str | None) -> str:
    if not name:
        return ""
    cleaned = re.sub(r"[^a-z0-9\s]", " ", name.lower())
    tokens = [t for t in cleaned.split() if t and not COMPANY_SUFFIX_RE.fullmatch(t)]
    return "".join(tokens) or re.sub(r"[^a-z0-9]", "", name.lower())


def is_clean_common_equity_candidate(row: dict[str, Any], expected_sector: str | None = None) -> bool:
    sym = (row.get("symbol") or "").strip()
    if not sym or PREFERRED_RE.search(sym):
        return False
    qtype = row.get("quoteType")
    if qtype and qtype != "EQUITY":
        return False
    for key in ("shortName", "longName"):
        val = row.get(key) or ""
        if PREFERRED_NAME_RE.search(val):
            return False
    mcap = row.get("marketCap")
    if mcap is None or (isinstance(mcap, float) and math.isnan(mcap)) or mcap <= 0:
        return False
    price = row.get("currentPrice") if row.get("currentPrice") is not None else row.get("regularMarketPrice")
    if price is None or (isinstance(price, float) and math.isnan(price)) or price <= 0:
        return False
    return not (expected_sector and row.get("sector") and row.get("sector") != expected_sector)


def deduplicate_issuers(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Keep one share class per corporate issuer (preferring larger cap, or higher volume within 5%)."""
    groups: dict[str, list[dict[str, Any]]] = {}
    for row in rows:
        host = norm_website_host(row.get("website"))
        if host:
            key = f"web:{host}"
        else:
            stem = normalize_company_stem(row.get("shortName") or row.get("longName"))
            key = f"stem:{stem}:{norm_ind(row.get('industry'))}"
        groups.setdefault(key, []).append(row)

    winners: list[dict[str, Any]] = []
    for candidates in groups.values():
        max_cap = max(float(c.get("marketCap") or 0) for c in candidates)

        def rank_key(c: dict[str, Any], _m: float = max_cap) -> tuple[int, float, float]:
            cap = float(c.get("marketCap") or 0)
            within_5pct = 1 if (_m > 0 and (_m - cap) / _m <= 0.05) else 0
            vol = float(c.get("averageVolume") or 0)
            return (within_5pct, vol if within_5pct else cap, cap)

        winners.append(max(candidates, key=rank_key))
    winners.sort(key=lambda r: float(r.get("marketCap") or 0), reverse=True)
    return winners


def is_num(v: Any) -> bool:
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return False
    return not (math.isnan(v) or math.isinf(v))


def fmt_money_b(v: Any, trillions_over: float = 1e12) -> str:
    if not is_num(v):
        return "n/a"
    fv = float(v)
    sign = "-" if fv < 0 else ""
    av = abs(fv)
    if av >= trillions_over:
        return f"{sign}${av / 1e12:.2f}T"
    return f"{sign}${av / 1e9:,.1f}B"


def fmt_pct_decimal(v: Any, decimals: int = 0) -> str:
    if not is_num(v):
        return "n/a"
    return f"{float(v) * 100:.{decimals}f}%"


def fmt_pct_percent(v: Any, decimals: int = 1) -> str:
    """Format a value already expressed in percent (e.g., yfinance dividendYield=2.66 -> 2.7%)."""
    if not is_num(v):
        return "n/a"
    return f"{float(v):.{decimals}f}%"


def fmt_ratio(v: Any, decimals: int = 1) -> str:
    if not is_num(v):
        return "n/a"
    return f"{float(v):.{decimals}f}"


def fmt_price(v: Any) -> str:
    if not is_num(v):
        return "n/a"
    fv = float(v)
    return f"{fv:.1f}" if abs(fv) < 10 else f"{fv:.0f}"


def fmt_price_target(row: dict[str, Any]) -> str:
    p = row.get("currentPrice") if row.get("currentPrice") is not None else row.get("regularMarketPrice")
    t = row.get("targetMeanPrice")
    return f"{fmt_price(p)} / {fmt_price(t)}"


def safe_cell(val: Any) -> str:
    if val is None:
        return "n/a"
    s = str(val).replace("|", "/").replace("\n", " ").strip()
    return s or "n/a"


def short_country(country: Any) -> str:
    if not country:
        return "n/a"
    aliases = {
        "United States": "US",
        "United Kingdom": "UK",
        "South Korea": "KR",
        "Netherlands": "NL",
        "Switzerland": "CH",
        "Germany": "DE",
        "Ireland": "IE",
        "Canada": "CA",
        "Taiwan": "TW",
        "Brazil": "BR",
        "Australia": "AU",
        "France": "FR",
        "Japan": "JP",
        "Israel": "IL",
        "Luxembourg": "LU",
        "Bermuda": "BM",
        "Sweden": "SE",
        "Denmark": "DK",
        "China": "CN",
        "India": "IN",
        "Singapore": "SG",
        "Argentina": "AR",
        "Norway": "NO",
        "Italy": "IT",
        "Spain": "ES",
        "Belgium": "BE",
        "Mexico": "MX",
        "Uruguay": "UY",
        "Hong Kong": "HK",
        "Cayman Islands": "KY",
        "Chile": "CL",
        "Colombia": "CO",
        "Finland": "FI",
        "Austria": "AT",
        "New Zealand": "NZ",
        "South Africa": "ZA",
        "Indonesia": "ID",
        "Malaysia": "MY",
        "Thailand": "TH",
        "Philippines": "PH",
        "Greece": "GR",
        "Poland": "PL",
        "Turkey": "TR",
        "United Arab Emirates": "AE",
        "Saudi Arabia": "SA",
        "Panama": "PA",
        "Costa Rica": "CR",
        "Puerto Rico": "PR",
    }
    c = str(country).strip()
    return aliases.get(c, c[:12])


def normalize_usd_financials(row: dict[str, Any], fx_rates: dict[str, float]) -> tuple[Any, Any, float | None]:
    """Convert totalRevenue and freeCashflow from financialCurrency to USD."""
    fin_curr = (row.get("financialCurrency") or "USD").upper()
    rev = row.get("totalRevenue")
    fcf = row.get("freeCashflow")
    if fin_curr == "USD":
        return rev, fcf, 1.0
    rate = fx_rates.get(fin_curr)
    if not is_num(rate) or rate <= 0:
        return None, None, None
    rev_usd = float(rev) * float(rate) if is_num(rev) else None
    fcf_usd = float(fcf) * float(rate) if is_num(fcf) else None
    return rev_usd, fcf_usd, float(rate)


def usd_revenue(row: dict[str, Any]) -> Any:
    if "totalRevenueUsd" in row:
        return row["totalRevenueUsd"]
    return row.get("totalRevenue") if (row.get("financialCurrency") in (None, "USD")) else None


def usd_fcf(row: dict[str, Any]) -> Any:
    if "freeCashflowUsd" in row:
        return row["freeCashflowUsd"]
    return row.get("freeCashflow") if (row.get("financialCurrency") in (None, "USD")) else None


def build_outlier_flags(spec: SectorSpec, companies: list[dict[str, Any]]) -> list[str]:
    flags: list[str] = []
    for c in companies:
        sym = c["symbol"]
        notes: list[str] = []
        fcf = usd_fcf(c)
        de = c.get("debtToEquity")
        op = c.get("operatingMargins")
        rg = c.get("revenueGrowth")
        fpe = c.get("forwardPE")
        pb = c.get("priceToBook")
        roe = c.get("returnOnEquity")
        eb = c.get("enterpriseToEbitda")
        dy = c.get("dividendYield")
        price = c.get("currentPrice") if c.get("currentPrice") is not None else c.get("regularMarketPrice")
        tgt = c.get("targetMeanPrice")

        if spec.table_schema == "financials":
            if is_num(pb) and pb > 5.0:
                notes.append(f"high P/B {pb:.1f}x (asset-light network/exchange vs balance-sheet lender)")
            elif is_num(pb) and pb < 0.05:
                notes.append(f"P/B {pb:.2f}x (Yahoo Class-B/A share-count skew; verify book value in 10-Q)")
            elif is_num(pb) and pb < 1.1:
                notes.append(f"low P/B {pb:.2f}x (check credit quality / ROE)")
            if is_num(roe) and roe < 0.08:
                notes.append(f"low ROE {roe * 100:.1f}%")
            if is_num(op) and op < 0:
                notes.append(f"negative op margin {op * 100:.1f}%")
            if not is_num(pb) or not is_num(roe):
                notes.append("missing P/B or ROE in Yahoo snapshot (verify in 10-Q/10-K)")
        elif spec.table_schema == "rate_income":
            if is_num(de) and de > 150:
                notes.append(f"elevated D/E {de:.0f}% (check debt maturity ladder & interest coverage)")
            if is_num(eb) and eb > 25:
                notes.append(f"rich EV/EBITDA {eb:.1f}x")
            if is_num(fcf) and fcf < 0:
                notes.append(f"negative FCF {fmt_money_b(fcf)} (separate growth/grid capex from maintenance)")
            if not is_num(dy) or dy < 1.0:
                notes.append(f"low/missing Div Yld ({fmt_pct_percent(dy)})")
        elif spec.table_schema == "cyclical_commodity":
            if is_num(fpe) and 0 < fpe < 10.0:
                notes.append(f"low Fwd P/E {fpe:.1f}x (check peak-cycle earnings risk)")
            if is_num(eb) and 0 < eb < 6.0:
                notes.append(f"low EV/EBITDA {eb:.1f}x (cycle-normalization check)")
            if is_num(fcf) and fcf < 0:
                notes.append(f"negative FCF {fmt_money_b(fcf)}")
            if is_num(de) and de > 100:
                notes.append(f"high D/E {de:.0f}%")
            if is_num(op) and op < 0.05:
                notes.append(f"thin/negative op margin {op * 100:.1f}%")
        else:  # standard
            if is_num(fcf) and fcf < 0:
                notes.append(f"negative FCF {fmt_money_b(fcf)}")
            if is_num(de) and de > 150:
                notes.append(f"high D/E {de:.0f}%")
            if is_num(fpe) and fpe > 50:
                notes.append(f"high Fwd P/E {fpe:.1f}x")
            elif not is_num(fpe) or fpe <= 0:
                notes.append("missing/negative Fwd P/E")
            if is_num(op) and op < 0.05:
                notes.append(f"thin/negative op margin {op * 100:.1f}%")
            if is_num(rg) and rg > 0.50:
                notes.append(f"hypergrowth {rg * 100:.0f}% YoY (check durability/cycle)")

        if is_num(price) and is_num(tgt) and tgt < price:
            pct = (tgt / price - 1.0) * 100.0
            notes.append(f"consensus target below price ({pct:.0f}%)")
        if is_num(dy) and dy > 15.0:
            notes.append(f"extreme Div Yld {dy:.1f}% (verify sustainability/special payouts)")

        if notes:
            flags.append(f"- `{sym}` ({safe_cell(c.get('shortName'))}): " + "; ".join(notes) + ".")

    if not flags:
        flags.append("- No extreme threshold breaches in this snapshot; verify top-weight names against latest 10-Q/10-K filings.")
    return flags[:10]


def passes_it_quality_garp_gate(row: dict[str, Any]) -> bool:
    """8-gate Cycle-Aware Quality & GARP screen for Technology (`^YH311`)."""
    mcap = row.get("marketCap")
    rg = row.get("revenueGrowth")
    op = row.get("operatingMargins")
    fcf = usd_fcf(row)
    fpe = row.get("forwardPE")
    de = row.get("debtToEquity")
    rating = (row.get("recommendationKey") or "").lower()
    price = row.get("currentPrice") if row.get("currentPrice") is not None else row.get("regularMarketPrice")
    tgt = row.get("targetMeanPrice")

    if not is_num(mcap) or float(mcap) < 70e9:
        return False
    if not is_num(rg) or float(rg) < 0.12:
        return False
    if not is_num(op) or float(op) < 0.13:
        return False
    if not is_num(fcf) or float(fcf) < 1.5e9:
        return False
    if not is_num(fpe) or not (0.0 < float(fpe) <= 35.0):
        return False
    if is_num(de) and float(de) > 110.0:
        return False
    if rating not in {"strong_buy", "buy"}:
        return False
    return bool(is_num(price) and is_num(tgt) and float(price) > 0 and float(tgt) > float(price))


def rank_it_quality_garp(rows: list[dict[str, Any]], top_n: int = 20) -> list[dict[str, Any]]:
    """Filter and rank Technology candidates passing all 8 Quality & GARP gates."""
    passing = [r for r in rows if passes_it_quality_garp_gate(r)]

    def score(r: dict[str, Any]) -> tuple[float, float]:
        rg = min(float(r["revenueGrowth"]), 1.5)
        op = float(r["operatingMargins"])
        fcf = float(usd_fcf(r))
        rev = usd_revenue(r)
        fcf_mgn = (fcf / float(rev)) if (is_num(rev) and float(rev) > 0) else 0.0
        fpe = float(r["forwardPE"])
        price = float(r["currentPrice"] if r.get("currentPrice") is not None else r["regularMarketPrice"])
        upside = (float(r["targetMeanPrice"]) / price) - 1.0
        rating_bonus = 0.05 if (r.get("recommendationKey") or "").lower() == "strong_buy" else 0.0
        composite = 0.30 * rg + 0.25 * op + 0.15 * min(fcf_mgn, 0.5) + 0.20 * min(upside, 1.2) + (1.5 / max(fpe, 3.0)) + rating_bonus
        return (composite, float(r.get("marketCap") or 0))

    passing.sort(key=score, reverse=True)
    return passing[:top_n]



def get_fx_rate_to_usd(curr: str, fx_cache: dict[str, float]) -> float:
    import yfinance as yf

    code = curr.upper().strip()
    if code == "USD":
        return 1.0
    if code in fx_cache:
        return fx_cache[code]
    delays = (0.8, 1.8, 3.5)
    for attempt in range(len(delays) + 1):
        try:
            t = yf.Ticker(f"{code}USD=X")
            rate = t.fast_info.get("lastPrice")
            if not is_num(rate) or rate <= 0:
                rate = (t.info or {}).get("regularMarketPrice")
            if is_num(rate) and rate > 0:
                fx_cache[code] = float(rate)
                return fx_cache[code]
        except Exception:
            pass
        if attempt < len(delays):
            time.sleep(delays[attempt])
    raise RuntimeError(f"Failed to retrieve FX rate for {code}USD=X")


def fetch_sector_data(spec: SectorSpec, top_n: int = 20, fx_cache: dict[str, float] | None = None) -> dict[str, Any]:
    import yfinance as yf
    from yfinance import EquityQuery

    if fx_cache is None:
        fx_cache = {"USD": 1.0}

    sec = yf.Sector(spec.yahoo_key)
    ov = sec.overview or {}
    inds_df = sec.industries
    industries: list[dict[str, Any]] = []
    if inds_df is not None and not inds_df.empty:
        for idx, row in inds_df.iterrows():
            industries.append({
                "key": str(idx),
                "name": norm_ind(str(row.get("name", ""))),
                "symbol": str(row.get("symbol", "")),
                "market_weight": float(row.get("market weight") or 0.0),
            })

    q = EquityQuery("and", [
        EquityQuery("eq", ["region", "us"]),
        EquityQuery("eq", ["sector", spec.yahoo_name]),
        EquityQuery("is-in", ["exchange", *PRIMARY_US_EXCHANGES]),
    ])
    is_tech = spec.yahoo_key == "technology"
    screen_size = min(250, max(100, top_n * 5)) if is_tech else min(250, max(50, top_n * 2))
    screen_res = yf.screen(q, size=screen_size, sortField="intradaymarketcap", sortAsc=False)
    raw_quotes = screen_res.get("quotes", []) if isinstance(screen_res, dict) else []
    enrich_cap = max(60, int(top_n * 3)) if is_tech else max(32, int(top_n * 1.6))
    pre_filtered = sorted(
        (r for r in raw_quotes if is_clean_common_equity_candidate(r)),
        key=lambda r: float(r.get("marketCap") or 0),
        reverse=True,
    )[:enrich_cap]

    def fetch_info(quote_row: dict[str, Any]) -> tuple[str, dict[str, Any] | None]:
        """Return ('ok', record), ('filtered', None), or ('error', None)."""
        sym = quote_row["symbol"]
        delays = (0.8, 1.6, 3.0, 5.0)
        for attempt in range(len(delays) + 1):
            try:
                info = yf.Ticker(sym).info or {}
                if not info or len(info) < 5:
                    if attempt < len(delays):
                        time.sleep(delays[attempt])
                        continue
                    return "error", None
                merged = dict(quote_row)
                merged.update(info)
                merged["symbol"] = sym
                if not is_clean_common_equity_candidate(merged, expected_sector=spec.yahoo_name):
                    return "filtered", None
                fin_curr = (merged.get("financialCurrency") or "USD").upper()
                if fin_curr not in fx_cache:
                    get_fx_rate_to_usd(fin_curr, fx_cache)
                rev_usd, fcf_usd, fx_rate = normalize_usd_financials(merged, fx_cache)
                return "ok", {
                    "symbol": sym,
                    "shortName": merged.get("shortName") or merged.get("longName"),
                    "sector": merged.get("sector"),
                    "industry": norm_ind(merged.get("industry")),
                    "country": merged.get("country"),
                    "exchange": merged.get("exchange"),
                    "quoteType": merged.get("quoteType"),
                    "currency": merged.get("currency"),
                    "financialCurrency": fin_curr,
                    "fxRateToUsd": fx_rate,
                    "website": merged.get("website"),
                    "averageVolume": merged.get("averageVolume"),
                    "marketCap": merged.get("marketCap"),
                    "totalRevenue": merged.get("totalRevenue"),
                    "totalRevenueUsd": rev_usd,
                    "revenueGrowth": merged.get("revenueGrowth"),
                    "grossMargins": merged.get("grossMargins"),
                    "operatingMargins": merged.get("operatingMargins"),
                    "profitMargins": merged.get("profitMargins"),
                    "freeCashflow": merged.get("freeCashflow"),
                    "freeCashflowUsd": fcf_usd,
                    "debtToEquity": merged.get("debtToEquity"),
                    "priceToBook": merged.get("priceToBook"),
                    "returnOnEquity": merged.get("returnOnEquity"),
                    "dividendYield": merged.get("dividendYield"),
                    "enterpriseToEbitda": merged.get("enterpriseToEbitda"),
                    "trailingPE": merged.get("trailingPE"),
                    "forwardPE": merged.get("forwardPE"),
                    "beta": merged.get("beta"),
                    "currentPrice": merged.get("currentPrice") if merged.get("currentPrice") is not None else merged.get("regularMarketPrice"),
                    "targetMeanPrice": merged.get("targetMeanPrice"),
                    "recommendationKey": merged.get("recommendationKey"),
                    "fullTimeEmployees": merged.get("fullTimeEmployees"),
                }
            except Exception:
                if attempt < len(delays):
                    time.sleep(delays[attempt])
        return "error", None

    enriched: list[dict[str, Any]] = []
    retry_queue: list[tuple[int, dict[str, Any]]] = []
    for idx, qrow in enumerate(pre_filtered):
        status, rec = fetch_info(qrow)
        if status == "ok" and rec is not None:
            enriched.append(rec)
        elif status == "error":
            retry_queue.append((idx, qrow))
        time.sleep(0.05)

    # Second pass for any transient errors so top-ranked candidates are never silently skipped.
    failed_top: list[str] = []
    for idx, qrow in retry_queue:
        time.sleep(2.0)
        status, rec = fetch_info(qrow)
        if status == "ok" and rec is not None:
            enriched.append(rec)
        elif status == "error" and idx < 25:
            failed_top.append(qrow["symbol"])

    if failed_top:
        raise RuntimeError(f"Sector {spec.yahoo_key}: failed to enrich top candidates {failed_top}")

    deduped_all = deduplicate_issuers(enriched)
    deduped = deduped_all[:top_n]
    if len(deduped) < top_n:
        raise RuntimeError(f"Sector {spec.yahoo_key} returned only {len(deduped)} clean issuers (expected {top_n})")

    payload: dict[str, Any] = {
        "skill_name": spec.skill_name,
        "yahoo_key": spec.yahoo_key,
        "yahoo_name": spec.yahoo_name,
        "gics_code": spec.gics_code,
        "gics_name": spec.gics_name,
        "symbol": sec.symbol,
        "overview": {
            "companies_count": ov.get("companies_count"),
            "market_cap": ov.get("market_cap"),
            "market_weight": ov.get("market_weight"),
            "industries_count": ov.get("industries_count"),
            "employee_count": ov.get("employee_count"),
            "description": ov.get("description"),
        },
        "top_etfs": dict(list((sec.top_etfs or {}).items())[:6]),
        "industries": industries,
        "screen_total": screen_res.get("total") if isinstance(screen_res, dict) else None,
        "companies": deduped,
    }
    if is_tech:
        payload["best_garp_companies"] = rank_it_quality_garp(deduped_all, top_n=top_n)
    return payload


def render_sector_table(spec: SectorSpec, companies: list[dict[str, Any]]) -> list[str]:
    if spec.table_schema == "financials":
        lines = [
            "| # | Ticker | Company | Industry | Ctry | Mkt Cap | Rev TTM | Op Mgn | ROE | P/B | Fwd P/E | Div Yld | Price / Target | Rating |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
        ]
        for idx, c in enumerate(companies, 1):
            lines.append(
                f"| {idx} | `{c['symbol']}` | {safe_cell(c.get('shortName'))} | {safe_cell(c.get('industry'))} | "
                f"{short_country(c.get('country'))} | {fmt_money_b(c.get('marketCap'))} | {fmt_money_b(usd_revenue(c))} | "
                f"{fmt_pct_decimal(c.get('operatingMargins'))} | {fmt_pct_decimal(c.get('returnOnEquity'), 1)} | "
                f"{fmt_ratio(c.get('priceToBook'), 2)} | {fmt_ratio(c.get('forwardPE'))} | "
                f"{fmt_pct_percent(c.get('dividendYield'))} | {fmt_price_target(c)} | `{safe_cell(c.get('recommendationKey'))}` |"
            )
        return lines

    if spec.table_schema in ("cyclical_commodity", "rate_income"):
        lines = [
            "| # | Ticker | Company | Industry | Ctry | Mkt Cap | Rev TTM | Op Mgn | EV/EBITDA | Fwd P/E | FCF | D/E | Div Yld | Price / Target |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
        ]
        for idx, c in enumerate(companies, 1):
            lines.append(
                f"| {idx} | `{c['symbol']}` | {safe_cell(c.get('shortName'))} | {safe_cell(c.get('industry'))} | "
                f"{short_country(c.get('country'))} | {fmt_money_b(c.get('marketCap'))} | {fmt_money_b(usd_revenue(c))} | "
                f"{fmt_pct_decimal(c.get('operatingMargins'))} | {fmt_ratio(c.get('enterpriseToEbitda'))} | "
                f"{fmt_ratio(c.get('forwardPE'))} | {fmt_money_b(usd_fcf(c))} | "
                f"{fmt_pct_percent(c.get('debtToEquity'), 0)} | {fmt_pct_percent(c.get('dividendYield'))} | {fmt_price_target(c)} |"
            )
        return lines

    lines = [
        "| # | Ticker | Company | Industry | Ctry | Mkt Cap | Rev TTM | Rev YoY | Op Mgn | Fwd P/E | FCF | D/E | Price / Target | Rating |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for idx, c in enumerate(companies, 1):
        lines.append(
            f"| {idx} | `{c['symbol']}` | {safe_cell(c.get('shortName'))} | {safe_cell(c.get('industry'))} | "
            f"{short_country(c.get('country'))} | {fmt_money_b(c.get('marketCap'))} | {fmt_money_b(usd_revenue(c))} | "
            f"{fmt_pct_decimal(c.get('revenueGrowth'))} | {fmt_pct_decimal(c.get('operatingMargins'))} | "
            f"{fmt_ratio(c.get('forwardPE'))} | {fmt_money_b(usd_fcf(c))} | "
            f"{fmt_pct_percent(c.get('debtToEquity'), 0)} | {fmt_price_target(c)} | `{safe_cell(c.get('recommendationKey'))}` |"
        )
    return lines


def render_it_garp_table(companies: list[dict[str, Any]]) -> list[str]:
    lines = [
        "| # | Ticker | Company | Industry | Ctry | Mkt Cap | Rev TTM | Rev YoY | Op Mgn | Fwd P/E | FCF | D/E | Price / Target (Upside) | Rating |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for idx, c in enumerate(companies, 1):
        p = c.get("currentPrice") if c.get("currentPrice") is not None else c.get("regularMarketPrice")
        t = c.get("targetMeanPrice")
        upside = f" (`+{(float(t) / float(p) - 1.0) * 100:.0f}%`)" if (is_num(p) and is_num(t) and float(p) > 0) else ""
        lines.append(
            f"| {idx} | `{c['symbol']}` | {safe_cell(c.get('shortName'))} | {safe_cell(c.get('industry'))} | "
            f"{short_country(c.get('country'))} | {fmt_money_b(c.get('marketCap'))} | {fmt_money_b(usd_revenue(c))} | "
            f"{fmt_pct_decimal(c.get('revenueGrowth'))} | {fmt_pct_decimal(c.get('operatingMargins'))} | "
            f"{fmt_ratio(c.get('forwardPE'))} | {fmt_money_b(usd_fcf(c))} | "
            f"{fmt_pct_percent(c.get('debtToEquity'), 0)} | {fmt_price_target(c)}{upside} | `{safe_cell(c.get('recommendationKey'))}` |"
        )
    return lines


def render_sector_skill(spec: SectorSpec, data: dict[str, Any], snap_date: str) -> str:
    ov = data["overview"]
    ind_by_name = {norm_ind(i["name"]): i for i in data["industries"]}
    etf_str = ", ".join(f"`{k}` ({v.strip()})" for k, v in list(data["top_etfs"].items())[:5]) or "n/a"

    desc = (
        f"{spec.yahoo_name} sector ontology (GICS {spec.gics_code}: {spec.gics_name}, Yahoo {data['symbol']}) "
        f"with {len(data['industries'])} mapped industries, valuation/macro KPIs, accounting traps, benchmark ETFs, "
        f"and Top 20 US-listed equities ({snap_date}). Use when screening, analyzing, or running TradingAgents on "
        f"{spec.yahoo_name} stocks or {spec.gics_name} industry sub-groups."
    )

    lines = [
        "---",
        f"name: {spec.skill_name}",
        f"description: {json.dumps(desc)}",
        "---",
        f"# {spec.yahoo_name} Sector Ontology (GICS {spec.gics_code}: {spec.gics_name})",
        "",
        f"Parent router skill: `market-sector-ontology` | Snapshot date: `{snap_date}` | Primary US exchanges (`NMS`/`NYQ`/`ASE`/`NGM`/`NCM`/`BTS`/`PCX`), deduplicated per corporate issuer.",
        "",
        "## 1. Sector Classification & Benchmark Footprint",
        "",
        f"- **Taxonomy:** GICS `{spec.gics_code}` (*{spec.gics_name}*) ↔ Yahoo Sector `{spec.yahoo_name}` (key `{spec.yahoo_key}`, index `{data['symbol']}`)",
        f"- **Market Footprint:** Market cap {fmt_money_b(ov.get('market_cap'))} | Market weight `{fmt_pct_decimal(ov.get('market_weight'), 2)}` | Tracked companies `{ov.get('companies_count') or 'n/a'}` (US screen matches `{data.get('screen_total') or 'n/a'}`) | Industries `{len(data['industries'])}`",
        f"- **Economic Role & Macro Regime:** *{spec.macro_regime}* — {spec.role_summary}",
        f"- **Benchmark ETFs:** {etf_str}",
        "",
        "## 2. Sub-Sector Value Chain & All Yahoo Industries",
        "",
    ]

    for group_name, ind_names in spec.value_chain:
        parts = []
        for raw_name in ind_names:
            nname = norm_ind(raw_name)
            meta = ind_by_name.get(nname)
            if meta:
                parts.append(f"{nname} ({meta['symbol']}, `{meta['market_weight'] * 100:.1f}%`)")
            else:
                parts.append(nname)
        lines.append(f"- **{group_name}:** " + "; ".join(parts))

    section_4b: list[str] = []
    if spec.yahoo_key == "technology" and data.get("best_garp_companies"):
        garp = data["best_garp_companies"]
        section_4b = [
            "",
            f"## 4B. Top {len(garp)} Best IT Tickers — Cycle-Aware Quality & GARP Screen (`{snap_date}`)",
            "",
            "8-gate screen over live US-listed Yahoo `Technology` (`^YH311`): `Mkt Cap >= $70B`, `Rev YoY >= 12%`, `GAAP Op Mgn >= 13%`, `TTM FCF >= $1.5B`, `0 < Fwd P/E <= 35x`, `D/E <= 110%` (or net cash `n/a`), `Rating in {strong_buy, buy}`, `Consensus Target > Current Price`.",
            "",
            *render_it_garp_table(garp),
            "",
            "*Cyclicality & Durability Caveat:* Ultra-low forward P/Es in memory and semicap equipment can reflect peak-cycle margins; cross-check SEC filings before sizing positions.",
        ]

    lines.extend([
        "",
        "## 3. Primary KPIs, Accounting Traps & FRED Macro Drivers",
        "",
        "### Valuation & Operating KPIs",
        *(f"- {kpi}" for kpi in spec.primary_kpis),
        "",
        "### Accounting & Screening Traps",
        *(f"- {trap}" for trap in spec.accounting_traps),
        "",
        "### Macro Drivers (`TradingAgents` FRED Aliases)",
        *(f"- `{alias}`: {note}" for alias, note in spec.fred_drivers),
        "",
        f"## 4. Top {len(data['companies'])} US-Listed Equities by Market Cap (`{snap_date}`)",
        "",
        "*Limits: figures in USD (non-USD `financialCurrency` revenue/FCF converted via Yahoo FX pairs); unaudited TTM/consensus via `yfinance`; includes US-listed foreign ADRs (see `Ctry` column); single share class retained per corporate issuer.*",
        "",
        *render_sector_table(spec, data["companies"]),
        *section_4b,
        "",
        "## 5. Next-Run Verification Flags (`Lessons slot` Targets)",
        "",
        *build_outlier_flags(spec, data["companies"]),
        "",
        "## 6. Refresh & Deep-Research Workflow",
        "",
        f"1. **Refresh this sector live:** `~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --sector {spec.yahoo_key} --top 20 --out-dir ~/.gemini/skills`",
        "2. **Verify SEC filings:** Cross-check outlier leverage, FCF, AFFO, or margin items against `https://data.sec.gov/api/xbrl/companyfacts/CIK<10-digit>.json` (with a descriptive `User-Agent` header).",
        "3. **Run multi-agent analysis:** Invoke `tradingagents` CLI or `TradingAgentsGraph` (`~/Cazador0/TradingAgents_main`) using the FRED aliases in Section 3 for macro grounding.",
        "",
    ])
    return "\n".join(lines)


def render_master_skill(all_data: dict[str, dict[str, Any]], snap_date: str) -> str:
    total_inds = sum(len(all_data[s.yahoo_key]["industries"]) for s in SECTORS)
    lines = [
        "---",
        "name: market-sector-ontology",
        'description: "Master equity market sector ontology across all 11 GICS / Yahoo Finance sectors and 145 industries: macro regime classification, cross-sector KPI/accounting rules, FRED macro drivers, benchmark ETFs, routing to all 11 sector-* skills, and the live refresh script. Use when classifying tickers, rotating across sectors, or refreshing sector skills."',
        "---",
        "# Equity Market Sector Ontology & Skill Router",
        "",
        f"Snapshot date: `{snap_date}` | Coverage: all **11 GICS / Yahoo Finance sectors** and **{total_inds} industries**, replacing the single-sector IT snapshot with a complete sector-ontology skill suite.",
        "",
        "## 1. Master 11-Sector Ontology & Skill Routing Table",
        "",
        "| GICS | Yahoo Sector / Key | Skill Name | Index | Mkt Cap | Weight | Inds | Top ETFs | Top 3 US-Listed Leaders |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for s in SECTORS:
        d = all_data[s.yahoo_key]
        ov = d["overview"]
        etfs = "/".join(list(d["top_etfs"].keys())[:3]) or "n/a"
        leaders = ", ".join(f"`{c['symbol']}`" for c in d["companies"][:3])
        lines.append(
            f"| `{s.gics_code}` {s.gics_name} | {s.yahoo_name} (`{s.yahoo_key}`) | `{s.skill_name}` | `{d['symbol']}` | "
            f"{fmt_money_b(ov.get('market_cap'))} | {fmt_pct_decimal(ov.get('market_weight'), 2)} | {len(d['industries'])} | `{etfs}` | {leaders} |"
        )

    lines.extend([
        "",
        "## 2. Macro Regime & Cycle Rotation Map",
        "",
        "| Macro / Rate Regime | Favored Sectors | Headwind Sectors | Key FRED Indicators (`fred.py`) |",
        "|---|---|---|---|",
        "| Early Recovery / Falling Yields | `sector-consumer-cyclical`, `sector-financial-services`, `sector-real-estate` | `sector-consumer-defensive`, `sector-utilities` | `yield_curve`, `10y_treasury`, `initial_claims`, `housing_starts` |",
        "| Mid-Cycle / Capex & AI Expansion | `sector-technology`, `sector-industrials`, `sector-communication-services` | Bond proxies when yields rise | `industrial_production`, `real_gdp`, `retail_sales` |",
        "| Late-Cycle / Reflation & Supply Shock | `sector-energy`, `sector-basic-materials` | Rate-sensitive `sector-real-estate`, long-duration growth | `cpi`, `core_pce`, `dollar_index`, `inflation_expectations` |",
        "| Contraction / Defensive Quality | `sector-healthcare`, `sector-consumer-defensive`, `sector-utilities` | High-beta `sector-consumer-cyclical`, leveraged cyclicals | `unemployment`, `vix`, `fed_funds_rate`, `consumer_sentiment` |",
        "",
        "## 3. Cross-Sector Fundamental & Accounting Crosswalk",
        "",
        "- **Standard Operating Corporates** (`sector-technology`, `sector-healthcare`, `sector-industrials`, `sector-consumer-cyclical`, `sector-consumer-defensive`, `sector-communication-services`): evaluate `Revenue YoY`, `Gross/Operating Margin`, `FCF conversion`, `Fwd P/E`, and `D/E` (watch SBC in Tech, lease capitalization in Retail, IPR&D/MLR in Healthcare, and backlog/book-to-bill in Industrials).",
        "- **Commodity Cyclicals** (`sector-energy`, `sector-basic-materials`): evaluate `EV/EBITDA` and `FCF` at *mid-cycle* prices; avoid extrapolating single-digit P/E ratios at cyclical margin peaks.",
        "- **Financial Intermediation** (`sector-financial-services`): evaluate `ROE/ROTCE`, `P/B`, `NIM`, `Combined Ratio`, `Fwd P/E`, and `Div Yld`; **ignore** bank `FCF`, `grossMargins` (`0%`), `EV/EBITDA`, and `D/E` distorted by customer deposits and insurance float.",
        "- **Rate-Sensitive Income / Regulated Capex** (`sector-real-estate`, `sector-utilities`): evaluate `Div Yld`, `EV/EBITDA`, `D/E`, and balance-sheet maturity; replace GAAP `P/E` with **FFO/AFFO** in REITs and separate growth grid capex (negative FCF) from rate-base earnings in Utilities.",
        "",
        "## 4. Repeatable Refresh Workflow",
        "",
        "Use the bundled [refresh_sector_ontology.py](./scripts/refresh_sector_ontology.py) script (requires `~/Cazador0/TradingAgents_main/.venv/bin/python` with `yfinance`):",
        "",
        "```bash",
        "# Verify filtering, dual-class deduplication, unit scaling, and 145-industry coverage offline",
        "~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --self-test",
        "",
        "# Refresh all 11 sector skills + master router live from Yahoo Finance",
        "~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --all --top 20 --out-dir ~/.gemini/skills",
        "",
        "# Refresh a single sector (e.g. energy or financial-services)",
        "~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --sector energy --top 20 --out-dir ~/.gemini/skills",
        "```",
        "",
        "- **Verification & Audit:** Always cross-check outlier names against `data.sec.gov/api/xbrl/companyfacts/` (with a descriptive `User-Agent`) before acting on unaudited Yahoo TTM consensus data, and note universe/exchange limits (`US exchanges`, single class per issuer).",
        "",
    ])
    return "\n".join(lines)


def write_skills(all_data: dict[str, dict[str, Any]], out_dir: Path, snap_date: str) -> None:
    master_dir = out_dir / "market-sector-ontology"
    (master_dir / "scripts").mkdir(parents=True, exist_ok=True)
    master_md = render_master_skill(all_data, snap_date)
    (master_dir / "SKILL.md").write_text(master_md, encoding="utf-8")

    for spec in SECTORS:
        sdir = out_dir / spec.skill_name
        sdir.mkdir(parents=True, exist_ok=True)
        md = render_sector_skill(spec, all_data[spec.yahoo_key], snap_date)
        (sdir / "SKILL.md").write_text(md, encoding="utf-8")


ALL_SECTOR_SKILL_NAMES: tuple[str, ...] = ("market-sector-ontology", *(s.skill_name for s in SECTORS))


def render_cheatsheet(skills_dir: Path, snap_date: str) -> str:
    """Render the unified Market Sectors & Multi-Harness Integration Cheatsheet."""
    total_inds = sum(len(ind_group) for s in SECTORS for _, ind_group in s.value_chain)
    lines = [
        "# US Market Sectors & Multi-Harness Integration Cheatsheet",
        "",
        f"Snapshot date: `{snap_date}` | Taxonomy: **11 GICS / Yahoo Finance sectors**, **{total_inds} industries**, **12 ontology skills** (`market-sector-ontology` + 11 `sector-*`).",
        "",
        "## 1. Framework CLI Cheatsheet (`refresh_sector_ontology.py`)",
        "",
        "```bash",
        "# 1. Offline verification (11 sectors, 145 industries, dedup, FX, 8-gate IT GARP, repo sync & harness2 export)",
        "~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --self-test",
        "",
        "# 2. Live refresh of all 12 skills (11 sectors + master router) from Yahoo Finance",
        "~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --all --top 20 --out-dir ~/.gemini/skills",
        "",
        "# 3. Live refresh of a single sector (preserves Section 4B Quality/GARP table for technology)",
        "~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py --sector technology --top 20 --out-dir ~/.gemini/skills",
        "",
        "# 4. Sync all 12 skills + cheatsheet (+ .clawness/memory.md) into repositories",
        "~/Cazador0/TradingAgents_main/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py \\",
        "  --out-dir ~/.gemini/skills --sync-repo ~/Cazador0/TradingAgents_main --sync-repo ~/Cazador0/harness2",
        "",
        "# 5. Export validated harness2 c1..c8 component trees (opencode or codex surface)",
        "~/Cazador0/harness2/.venv/bin/python ~/.gemini/skills/market-sector-ontology/scripts/refresh_sector_ontology.py \\",
        "  --out-dir ~/.gemini/skills --export-harness2 /tmp/h2-sectors --surface opencode",
        "```",
        "",
        "## 2. All 11 US Equity Market Sectors (GICS ↔ Yahoo Finance)",
        "",
        "| GICS | Yahoo Sector (`key`) | Skill | Schema | Inds | Macro Regime | FRED Drivers (`fred.py`) |",
        "|---|---|---|---|---|---|---|",
    ]
    for s in SECTORS:
        n_ind = sum(len(group) for _, group in s.value_chain)
        fred_str = ", ".join(f"`{alias}`" for alias, _ in s.fred_drivers)
        lines.append(
            f"| `{s.gics_code}` {s.gics_name} | {s.yahoo_name} (`{s.yahoo_key}`) | `{s.skill_name}` | "
            f"`{s.table_schema}` | {n_ind} | {s.macro_regime} | {fred_str} |"
        )

    lines.extend([
        "",
        "## 3. Four Sector Accounting Schemas & Screening Guardrails",
        "",
        "- `standard` (`technology`, `healthcare`, `industrials`, `consumer-cyclical`, `consumer-defensive`, `communication-services`): evaluate `Rev YoY`, `Gross/Operating Margin`, `FCF`, `Fwd P/E`, `D/E` (watch SBC in Tech, ASC 842 leases in Retail, IPR&D/MLR in Healthcare, backlog in Industrials).",
        "- `cyclical_commodity` (`energy`, `basic-materials`): evaluate `EV/EBITDA`, `FCF breakeven`, and mid-cycle margins; never extrapolate single-digit P/E at peak commodity/crack-spread margins.",
        "- `financials` (`financial-services`): evaluate `ROE`, `P/B`, `NIM`, `Combined Ratio`, `Div Yld`; ignore `freeCashflow`, `grossMargins` (`0%`), `EV/EBITDA`, and deposit-distorted `D/E`.",
        "- `rate_income` (`real-estate`, `utilities`): evaluate `Div Yld`, `EV/EBITDA`, `D/E`, and debt maturity; use **FFO/AFFO** instead of GAAP P/E for REITs and separate regulated growth capex (`negative FCF`) in Utilities.",
        "- **Technology 8-Gate Quality & GARP Screen (`sector-technology` Section 4B):** `Mkt Cap >= $70B`, `Rev YoY >= 12%`, `GAAP Op Mgn >= 13%`, `TTM FCF >= $1.5B`, `0 < Fwd P/E <= 35x`, `D/E <= 110%` (or `n/a`), `Rating in {strong_buy, buy}`, `Target > Price` (`2026-12-14` leaders: `NVDA`, `AVGO`, `TSM`, `MSFT`, `MU`, `ASML`, `LRCX`, `AMAT`, `ANET`, `KLAC`, `APH`, `ADI`, `AMD`, `NOW`, `CRM`, `AAPL`, `MRVL`, `SAP`, `CDNS`, `INTU`; excludes `ANT`, `PANW`, `ORCL`, `INTC`, `IBM`, `CRWD`, `PLTR`, `SKHY`).",
        "",
        "## 4. Repository, Skill & Plugin Integration Matrix",
        "",
        "| Layer / Target | Discovery Paths | Trigger / Sync Mechanism | Verification Gate |",
        "|---|---|---|---|",
        "| **Antigravity Skills** | `~/.gemini/skills/{market-sector-ontology,sector-*}` | Progressive disclosure (`SKILL.md` frontmatter `name` + `description`); persisted across VMs via `save_skill` & `.agents/environment.json` | `refresh_sector_ontology.py --self-test` |",
        "| **`Cazador0/TradingAgents_main`** | `.agents/skills/*`, `research/MARKET_SECTORS_CHEATSHEET.md`, `.clawness/memory.md` | `--sync-repo` copies 12 skills + cheatsheet + `## Always` Clawness pointer (`<=120` chars); `.agents/environment.json` mirrors `.agents/skills/` to `~/.gemini/skills/` on boot | `ruff check . && pytest tests/test_sector_ontology.py -q` |",
        "| **`Cazador0/harness2` (`OPENCODE_SURFACE`)** | `skills/<name>/SKILL.md` (`c6`), `guardrails.md` (`c2`, `24,000` char cap) | `export_harness2_tree(..., 'opencode')` adds ``- When <desc>, load the `<name>` skill.`` autotrigger lines (`~4.4k / 24k` chars) | `tree.validate()` + `assert_tree_has_no_grader_verdicts()` |",
        "| **`Cazador0/harness2` (`CODEX_SURFACE`)** | `.agents/skills/<name>/SKILL.md` (`c6`), `AGENTS.md` (`c1`, `8,000` char cap) | `export_harness2_tree(..., 'codex')` adds `- When <desc>, read .agents/skills/<name>/SKILL.md and follow it.` autotrigger lines (`~4.7k / 8k` chars) | `tree.validate()` + `pytest tests/test_sector_ontology_harness.py -q` |",
        "| **`Cazador0/ponytail`** | `AGENTS.md`, `.agents/rules/ponytail.md`, 20 plugin hosts | Enforces minimal diffs, caller tracing, `ruff`/pytest self-checks, and `Skipped:` / `Risks:` closure on all skill/repo changes | `node scripts/check-rule-copies.js && npm test` |",
        "",
        f"*Source skills root inspected: `{skills_dir}`.*",
        "",
    ])
    return "\n".join(lines)


def sync_to_repo(skills_dir: Path, repo_dir: Path, snap_date: str) -> list[str]:
    """Sync all 12 sector skills, cheatsheet, and optional .clawness/memory.md into a repository."""
    if not repo_dir.is_dir():
        raise FileNotFoundError(f"Target repository directory does not exist: {repo_dir}")
    dest_skills = repo_dir / ".agents" / "skills"
    dest_skills.mkdir(parents=True, exist_ok=True)
    written: list[str] = []

    for name in ALL_SECTOR_SKILL_NAMES:
        src_dir = skills_dir / name
        src_skill = src_dir / "SKILL.md"
        if not src_skill.is_file():
            raise FileNotFoundError(f"Missing skill file: {src_skill}")
        dst_dir = dest_skills / name
        dst_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_skill, dst_dir / "SKILL.md")
        written.append(str(dst_dir / "SKILL.md"))

        src_script = src_dir / "scripts" / "refresh_sector_ontology.py"
        if src_script.is_file():
            (dst_dir / "scripts").mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_script, dst_dir / "scripts" / "refresh_sector_ontology.py")
            written.append(str(dst_dir / "scripts" / "refresh_sector_ontology.py"))

    if (repo_dir / "research").is_dir():
        cheat_path = repo_dir / "research" / "MARKET_SECTORS_CHEATSHEET.md"
    elif (repo_dir / "docs").is_dir():
        cheat_path = repo_dir / "docs" / "MARKET_SECTORS_CHEATSHEET.md"
    else:
        cheat_path = repo_dir / "MARKET_SECTORS_CHEATSHEET.md"
    cheat_path.write_text(render_cheatsheet(skills_dir, snap_date), encoding="utf-8")
    written.append(str(cheat_path))

    clawness_mem = repo_dir / ".clawness" / "memory.md"
    if clawness_mem.is_file():
        mem_text = clawness_mem.read_text(encoding="utf-8")
        bullet = "- Route equity sector/ticker screens to .agents/skills/market-sector-ontology & research/MARKET_SECTORS_CHEATSHEET.md."
        if "market-sector-ontology" not in mem_text and re.search(r"(?m)^## Always$", mem_text):
            mem_text = re.sub(r"(?m)^## Always$", f"## Always\n{bullet}", mem_text, count=1)
            clawness_mem.write_text(mem_text, encoding="utf-8")
            written.append(str(clawness_mem))

    return written


def export_harness2_tree(skills_dir: Path, dest_dir: Path, surface_name: str = "opencode") -> dict[str, Any]:
    """Export all 12 sector ontology skills into a validated harness2 c1..c8 component tree."""
    if surface_name not in {"opencode", "codex"}:
        raise ValueError(f"Unsupported harness2 surface {surface_name!r}; expected 'opencode' or 'codex'")

    is_oc = surface_name == "opencode"
    skill_dir = "skills" if is_oc else ".agents/skills"
    autotrigger_file = "guardrails.md" if is_oc else "AGENTS.md"
    tree: dict[str, str] = (
        {
            "systemprompt.md": "# Equity Research & Sector Ontology Agent\n",
            "guardrails.md": "# Guardrails & Skill Triggers\n",
            "LongTermMEMORY.md": "",
            "tool_descriptions/tool_guidance.md": "",
        }
        if is_oc
        else {"AGENTS.md": "# Equity Research & Sector Ontology Agent\n"}
    )

    trigger_lines: list[str] = []
    for name in ALL_SECTOR_SKILL_NAMES:
        src_dir = skills_dir / name
        src_skill = src_dir / "SKILL.md"
        if not src_skill.is_file():
            raise FileNotFoundError(f"Missing skill file: {src_skill}")
        skill_text = src_skill.read_text(encoding="utf-8")
        tree[f"{skill_dir}/{name}/SKILL.md"] = skill_text
        src_script = src_dir / "scripts" / "refresh_sector_ontology.py"
        if src_script.is_file():
            tree[f"{skill_dir}/{name}/scripts/refresh_sector_ontology.py"] = src_script.read_text(encoding="utf-8")

        m = re.search(r"^description:\s*(.+)$", skill_text[:600], re.M)
        desc = m.group(1).strip().rstrip(".") if m else f"the {name} workflow applies"
        if is_oc:
            trigger_lines.append(f"- When {desc}, load the `{name}` skill.")
        else:
            trigger_lines.append(f"- When {desc}, read .agents/skills/{name}/SKILL.md and follow it.")

    tree[autotrigger_file] = tree[autotrigger_file].rstrip() + "\n" + "\n".join(trigger_lines) + "\n"

    try:
        from harness2.core import context as h2_context, tree as h2_tree
        from harness2.substrate.codex import CODEX_SURFACE
        from harness2.substrate.opencode import OPENCODE_SURFACE

        surface = OPENCODE_SURFACE if is_oc else CODEX_SURFACE
        census = h2_tree.validate(surface, tree)
        h2_context.assert_tree_has_no_grader_verdicts(tree)
        h2_tree.write_tree(surface, tree, dest_dir)
        h2_context.assert_no_grader_verdicts(dest_dir)
        return {"surface": surface_name, **census}
    except ImportError:
        dest_dir.mkdir(parents=True, exist_ok=True)
        for rel, content in tree.items():
            out = dest_dir / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(content, encoding="utf-8")
        always_on = ("systemprompt.md", "guardrails.md", "LongTermMEMORY.md", "tool_descriptions/tool_guidance.md") if is_oc else ("AGENTS.md",)
        return {
            "surface": surface_name,
            "skills": len(ALL_SECTOR_SKILL_NAMES),
            "n_files": len(tree),
            "always_on_chars": sum(len(tree.get(a, "")) for a in always_on),
        }


def run_self_test() -> None:
    from yfinance.const import SECTOR_INDUSTY_MAPPING

    # 1. Verify all 11 sectors and all 145 industries are mapped exactly once.
    assert len(SECTORS) == 11
    total_mapped = 0
    for spec in SECTORS:
        expected = {norm_ind(i) for i in SECTOR_INDUSTY_MAPPING[spec.yahoo_name]}
        mapped_list = [norm_ind(i) for _, group in spec.value_chain for i in group]
        assert len(mapped_list) == len(set(mapped_list)), f"Duplicate industry in {spec.yahoo_key}"
        assert set(mapped_list) == expected, f"Industry mismatch in {spec.yahoo_key}: diff={set(mapped_list) ^ expected}"
        total_mapped += len(mapped_list)
        for alias, _ in spec.fred_drivers:
            assert alias in VALID_FRED_ALIASES, f"Invalid FRED alias {alias} in {spec.yahoo_key}"
    assert total_mapped == 145, f"Expected 145 industries, got {total_mapped}"

    # 2. Verify preferred & invalid ticker filtering.
    assert not is_clean_common_equity_candidate({"symbol": "JPM-PC", "shortName": "J P Morgan Depositar", "marketCap": 1e9, "currentPrice": 21.0})
    assert not is_clean_common_equity_candidate({"symbol": "BAC-PL", "shortName": "Bank of America Preferred", "marketCap": 1e9, "currentPrice": 25.0})
    assert not is_clean_common_equity_candidate({"symbol": "FOO", "shortName": "Foo", "marketCap": None, "currentPrice": 10.0})
    assert is_clean_common_equity_candidate({"symbol": "JPM", "shortName": "JPMorgan Chase", "quoteType": "EQUITY", "marketCap": 800e9, "currentPrice": 300.0, "sector": "Financial Services"}, "Financial Services")

    # 3. Verify dual-class issuer deduplication (website and stem fallback).
    deduped = deduplicate_issuers([
        {"symbol": "BRK-A", "shortName": "Berkshire Hathaway Inc.", "website": "https://www.berkshirehathaway.com", "marketCap": 1196.5e9, "averageVolume": 211},
        {"symbol": "BRK-B", "shortName": "Berkshire Hathaway Inc. New", "website": "https://berkshirehathaway.com/", "marketCap": 1197.3e9, "averageVolume": 4759012},
        {"symbol": "GOOGL", "shortName": "Alphabet Inc.", "website": "https://abc.xyz", "marketCap": 3343.7e9, "averageVolume": 33743734},
        {"symbol": "GOOG", "shortName": "Alphabet Inc.", "website": "https://abc.xyz", "marketCap": 3299.0e9, "averageVolume": 22059525},
        {"symbol": "FOXA", "shortName": "Fox Corporation", "industry": "Entertainment", "marketCap": 40.2e9, "averageVolume": 6419261},
        {"symbol": "FOX", "shortName": "Fox Corporation", "industry": "Entertainment", "marketCap": 26.8e9, "averageVolume": 1050665},
    ])
    assert [d["symbol"] for d in deduped] == ["GOOGL", "BRK-B", "FOXA"], f"Unexpected dedup: {[d['symbol'] for d in deduped]}"

    # 4. Verify unit formatting, ISO-2 country mapping, and FX USD conversion.
    assert fmt_pct_percent(2.66) == "2.7%"
    assert fmt_pct_percent(float("nan")) == "n/a"
    assert fmt_pct_decimal(0.188) == "19%"
    assert fmt_pct_percent(84.286, 0) == "84%"
    assert fmt_money_b(-45.85e9) == "-$45.9B"
    assert fmt_money_b(4.96e12) == "$4.96T"
    assert fmt_ratio(None) == "n/a"
    assert short_country("Belgium") == "BE" and short_country("Mexico") == "MX" and short_country("Uruguay") == "UY"

    rev_usd, fcf_usd, rate = normalize_usd_financials({"financialCurrency": "TWD", "totalRevenue": 4.94e12, "freeCashflow": 1.04e12}, {"TWD": 0.03})
    assert rate == 0.03 and abs(rev_usd - 148.2e9) < 1e6 and abs(fcf_usd - 31.2e9) < 1e6
    assert usd_revenue({"financialCurrency": "KRW", "totalRevenue": 269e12}) is None  # never render KRW raw as USD

    # 5. Verify sector-aware outlier flagging avoids false positives on banks and handles BRK-B P/B skew.
    bank_flags = build_outlier_flags(
        SECTOR_BY_KEY["financial-services"],
        [
            {"symbol": "JPM", "shortName": "JPMorgan Chase", "freeCashflow": None, "debtToEquity": None, "operatingMargins": 0.45, "priceToBook": 2.29, "returnOnEquity": 0.18, "currentPrice": 303, "targetMeanPrice": 373},
            {"symbol": "BRK-B", "shortName": "Berkshire Hathaway", "operatingMargins": 0.27, "priceToBook": 0.001, "returnOnEquity": 0.106, "currentPrice": 564, "targetMeanPrice": 565},
        ],
    )
    assert len(bank_flags) == 1 and "BRK-B" in bank_flags[0] and "share-count skew" in bank_flags[0], bank_flags

    reit_flags = build_outlier_flags(
        SECTOR_BY_KEY["real-estate"],
        [{"symbol": "NLY", "shortName": "Annaly", "debtToEquity": 600.0, "freeCashflow": -1e9, "dividendYield": 14.0, "currentPrice": 20, "targetMeanPrice": 19}],
    )
    assert any("D/E 600%" in f and "consensus target below price" in f for f in reit_flags), reit_flags

    # 6. Verify 8-gate IT Quality & GARP filter and Section 4B rendering.
    nvda_ok = {"symbol": "NVDA", "shortName": "NVIDIA", "industry": "Semiconductors", "country": "United States", "marketCap": 3.02e12, "totalRevenue": 361.8e9, "revenueGrowth": 1.03, "operatingMargins": 0.66, "freeCashflow": 98.3e9, "forwardPE": 7.6, "debtToEquity": 15.0, "recommendationKey": "buy", "currentPrice": 126.0, "targetMeanPrice": 233.0}
    anet_ok = {"symbol": "ANET", "shortName": "Arista", "industry": "Computer Hardware", "country": "United States", "marketCap": 244.9e9, "totalRevenue": 11.9e9, "revenueGrowth": 0.58, "operatingMargins": 0.44, "freeCashflow": 3.0e9, "forwardPE": 32.1, "debtToEquity": None, "recommendationKey": "strong_buy", "currentPrice": 194.0, "targetMeanPrice": 249.0}
    traps = [
        {"symbol": "ANT", "marketCap": 1.7e12, "revenueGrowth": 11.27, "operatingMargins": -0.12, "freeCashflow": None, "forwardPE": -542.7, "debtToEquity": 1768.0, "recommendationKey": "buy", "currentPrice": 127.0, "targetMeanPrice": 141.0},
        {"symbol": "PANW", "marketCap": 361.5e9, "revenueGrowth": 0.39, "operatingMargins": 0.05, "freeCashflow": 4.5e9, "forwardPE": 89.4, "debtToEquity": 9.0, "recommendationKey": "buy", "currentPrice": 440.0, "targetMeanPrice": 420.0},
        {"symbol": "ORCL", "marketCap": 314.1e9, "revenueGrowth": 0.30, "operatingMargins": 0.34, "freeCashflow": -45.9e9, "forwardPE": 9.1, "debtToEquity": 252.0, "recommendationKey": "strong_buy", "currentPrice": 101.0, "targetMeanPrice": 222.0},
        {"symbol": "INTC", "marketCap": 282.5e9, "revenueGrowth": 0.21, "operatingMargins": 0.10, "freeCashflow": 0.8e9, "forwardPE": 29.7, "debtToEquity": 38.0, "recommendationKey": "buy", "currentPrice": 53.0, "targetMeanPrice": 89.0},
        {"symbol": "IBM", "marketCap": 257.4e9, "revenueGrowth": 0.05, "operatingMargins": 0.18, "freeCashflow": 12.4e9, "forwardPE": 20.6, "debtToEquity": 185.0, "recommendationKey": "buy", "currentPrice": 272.0, "targetMeanPrice": 275.0},
        {"symbol": "CRWD", "marketCap": 237.7e9, "revenueGrowth": 0.28, "operatingMargins": -0.01, "freeCashflow": 2.1e9, "forwardPE": 139.0, "debtToEquity": 14.0, "recommendationKey": "buy", "currentPrice": 231.0, "targetMeanPrice": 256.0},
        {"symbol": "PLTR", "marketCap": 429.0e9, "revenueGrowth": 0.96, "operatingMargins": 0.46, "freeCashflow": 2.7e9, "forwardPE": 70.0, "debtToEquity": 2.0, "recommendationKey": "buy", "currentPrice": 178.0, "targetMeanPrice": 223.0},
        {"symbol": "SKHY", "marketCap": 899.8e9, "revenueGrowth": 3.28, "operatingMargins": 0.74, "freeCashflow": None, "forwardPE": 3.2, "debtToEquity": 6.0, "recommendationKey": "strong_buy", "currentPrice": 128.0, "targetMeanPrice": 238.0},
    ]
    assert passes_it_quality_garp_gate(nvda_ok) and passes_it_quality_garp_gate(anet_ok)
    assert all(not passes_it_quality_garp_gate(t) for t in traps)
    ranked_garp = rank_it_quality_garp([anet_ok, *traps, nvda_ok], top_n=20)
    assert [c["symbol"] for c in ranked_garp] == ["NVDA", "ANET"], ranked_garp
    rendered_tech = render_sector_skill(
        SECTOR_BY_KEY["technology"],
        {"symbol": "^YH311", "overview": {}, "top_etfs": {}, "industries": [], "companies": [nvda_ok, anet_ok], "best_garp_companies": ranked_garp},
        "2026-12-15",
    )
    assert "## 4B. Top 2 Best IT Tickers — Cycle-Aware Quality & GARP Screen (`2026-12-15`)" in rendered_tech
    assert "(`+85%`)" in rendered_tech

    # 7. Verify cheatsheet rendering, repo sync (with Clawness idempotency), and harness2 tree export.
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        tmp_skills = root / "skills"
        for name in ALL_SECTOR_SKILL_NAMES:
            sdir = tmp_skills / name
            sdir.mkdir(parents=True, exist_ok=True)
            (sdir / "SKILL.md").write_text(
                f"---\nname: {name}\ndescription: 'Sector skill for {name}.'\n---\n# {name}\n",
                encoding="utf-8",
            )
        (tmp_skills / "market-sector-ontology" / "scripts").mkdir(parents=True, exist_ok=True)
        (tmp_skills / "market-sector-ontology" / "scripts" / "refresh_sector_ontology.py").write_text("# stub\n", encoding="utf-8")

        cheat = render_cheatsheet(tmp_skills, "2026-12-15")
        assert "## 2. All 11 US Equity Market Sectors" in cheat
        assert "`sector-technology`" in cheat and "`sector-utilities`" in cheat

        repo = root / "repo"
        (repo / "research").mkdir(parents=True)
        (repo / ".clawness").mkdir(parents=True)
        (repo / ".clawness" / "memory.md").write_text("# Mem\n\n## Always\n\n## Lessons\n", encoding="utf-8")
        sync_to_repo(tmp_skills, repo, "2026-12-15")
        sync_to_repo(tmp_skills, repo, "2026-12-15")
        assert (repo / "research" / "MARKET_SECTORS_CHEATSHEET.md").is_file()
        assert all((repo / ".agents" / "skills" / name / "SKILL.md").is_file() for name in ALL_SECTOR_SKILL_NAMES)
        assert (repo / ".clawness" / "memory.md").read_text(encoding="utf-8").count("market-sector-ontology") == 1

        oc_res = export_harness2_tree(tmp_skills, root / "h2-oc", surface_name="opencode")
        cx_res = export_harness2_tree(tmp_skills, root / "h2-cx", surface_name="codex")
        assert oc_res["skills"] == 12 and (root / "h2-oc" / "guardrails.md").is_file()
        assert cx_res["skills"] == 12 and (root / "h2-cx" / "AGENTS.md").is_file()

    print("SELF_TEST_OK: 11 sectors, 145 industries, dedup, FX/units, sector flags, 8-gate IT GARP, and repo/harness2 framework verified")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build/refresh the 12 market-sector ontology skills.")
    parser.add_argument("--self-test", action="store_true", help="Run offline unit checks and exit.")
    parser.add_argument("--all", action="store_true", help="Fetch and render all 11 sectors + master router.")
    parser.add_argument("--sector", help="Fetch/render a single Yahoo sector key (e.g. energy).")
    parser.add_argument("--top", type=int, default=20, help="Top unique issuers per sector (default: 20).")
    parser.add_argument("--cache", type=Path, help="Path to write raw JSON cache.")
    parser.add_argument("--from-cache", type=Path, help="Render from an existing JSON cache without network.")
    parser.add_argument("--out-dir", type=Path, help="Root skills directory to read/write rendered SKILL.md files.")
    parser.add_argument("--sync-repo", action="append", type=Path, default=[], help="Sync all 12 skills and cheatsheet into target repo (.agents/skills/).")
    parser.add_argument("--export-harness2", type=Path, help="Export validated harness2 c1..c8 component tree into target directory.")
    parser.add_argument("--surface", choices=("opencode", "codex"), default="opencode", help="harness2 surface layout for --export-harness2.")
    parser.add_argument("--cheatsheet", type=Path, help="Write rendered MARKET_SECTORS_CHEATSHEET.md to target path.")
    parser.add_argument("--date", default=date.today().isoformat(), help="Snapshot date label (YYYY-MM-DD).")
    args = parser.parse_args()

    if args.self_test:
        run_self_test()
        return 0

    has_fetch_or_cache = bool(args.all or args.sector or args.from_cache)
    has_framework_action = bool(args.sync_repo or args.export_harness2 or args.cheatsheet)
    if not has_fetch_or_cache and not has_framework_action:
        parser.error("Specify --self-test, --all, --sector <key>, --from-cache <file>, --sync-repo <repo>, --export-harness2 <dir>, or --cheatsheet <path>.")

    snap_date = args.date
    if has_fetch_or_cache:
        if args.from_cache:
            payload = json.loads(args.from_cache.read_text(encoding="utf-8"))
            snap_date = payload.get("snapshot_date", args.date)
            all_data = payload["sectors"]
        else:
            targets = SECTORS if args.all else (SECTOR_BY_KEY[args.sector],)
            all_data = {}
            fx_cache: dict[str, float] = {"USD": 1.0}
            for spec in targets:
                print(f"Fetching {spec.yahoo_key}...", flush=True)
                all_data[spec.yahoo_key] = fetch_sector_data(spec, top_n=args.top, fx_cache=fx_cache)
            if args.cache:
                args.cache.parent.mkdir(parents=True, exist_ok=True)
                args.cache.write_text(
                    json.dumps({"snapshot_date": snap_date, "sectors": all_data}, indent=2),
                    encoding="utf-8",
                )
                print(f"Wrote cache to {args.cache}")

        if args.out_dir:
            if len(all_data) == 11:
                write_skills(all_data, args.out_dir, snap_date)
                print(f"Rendered 12 skills under {args.out_dir}")
            else:
                for ykey, data in all_data.items():
                    spec = SECTOR_BY_KEY[ykey]
                    sdir = args.out_dir / spec.skill_name
                    sdir.mkdir(parents=True, exist_ok=True)
                    (sdir / "SKILL.md").write_text(render_sector_skill(spec, data, snap_date), encoding="utf-8")
                    print(f"Rendered {spec.skill_name} under {sdir}")

    skills_dir = args.out_dir or (Path.home() / ".gemini" / "skills")
    if args.cheatsheet:
        args.cheatsheet.parent.mkdir(parents=True, exist_ok=True)
        args.cheatsheet.write_text(render_cheatsheet(skills_dir, snap_date), encoding="utf-8")
        print(f"Wrote cheatsheet to {args.cheatsheet}")

    for repo in args.sync_repo:
        written = sync_to_repo(skills_dir, repo, snap_date)
        print(f"Synced {len(written)} files into {repo}")

    if args.export_harness2:
        res = export_harness2_tree(skills_dir, args.export_harness2, surface_name=args.surface)
        print(f"Exported harness2 {args.surface} tree to {args.export_harness2}: {res}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
