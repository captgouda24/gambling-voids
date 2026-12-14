# Data manifest

All data lives in this repo (`captgouda24/gambling-voids`), branch `claude/sleepy-hamilton-v1f0sk`. No file exceeds 100 MB, so nothing is on Hugging Face yet. Per-file source URLs are in the matching notes in `research_notes/Sportsbook bet voiding and welfare/`.

| Location | Contents | Source | Size |
|---|---|---|---|
| `data/raw/industry/nc_sports_wagering_voids_monthly.csv` | NC monthly handle, cancelled/void wagers, resettlements, Mar 2024–Oct 2026 (32 months) | NC State Lottery Commission monthly sports betting reports (ncgaming.gov) | 7.8 KB |
| `data/raw/industry/nc/` | 4 NC revenue report PDFs | ncgaming.gov | ~1.3 MB |
| `data/raw/industry/va_sports_betting_voids_monthly.csv` | VA monthly void & cancelled wagers vs. total wagers, Nov 2023–Oct 2026 (34 months; Oct–Nov 2025 missing), source URL per row | Virginia Lottery reports via rga.lis.virginia.gov | 5.4 KB |
| `data/raw/industry/va/` | 35 VA report PDFs incl. FY2023 annual report | rga.lis.virginia.gov/Published/<year>/RD<n>/PDF | ~5.6 MB |
| `data/raw/us_regulators/` | MA 205 CMR 238/247, MA void-request form, MA Caesars house rules, MGC meeting packets (2023-12-14, 2025-02-06), NV Reg 22 (2026-01) and NGC adopted regs (2025-12-18), OH OAC 3775-16-04, OH sports revenue reports 2023–2026 (operator-level voided wagers), IL IGB 1170(j) order | massgaming.com, gaming.nv.gov, codes.ohio.gov, casinocontrol.ohio.gov, igb.illinois.gov | 20 MB, 14 files |
| `data/raw/disputes/` | 10 Illinois Gaming Board Rule 1170 orders on void disputes, 2021–2026 | igb.illinois.gov | 1.6 MB |
| `data/raw/international/ibas_adr_stats_2020-2023.csv` | IBAS dispute counts by type and outcome, 2020-21 to 2022-23 | IBAS annual stats reports (ibas-uk.com) | small |
| `data/raw/international/ukgc_ibas_dispute_type_shares_2017-2020.csv` | IBAS dispute-type shares 2017-18 to 2019-20 | UKGC consolidation report on complaints & disputes (Oct 2019) | small |
| `data/raw/international/anj_mediateur_stats_2023-2025.csv` | French ANJ betting mediator caseload/outcomes | ANJ mediator annual reports | small |
| `data/raw/international/` (other) | IBAS reports, UKGC guidance/LCCP pages, CMA case pages, 2001 Gambling Review, Green v Petfre [2021] EWHC 842, AGCO standards, MGA 2024 annual report, ANJ 2024/2025 reports, Spanish orders EHA/3080 & 3081/2011 | gamblingcommission.gov.uk, ibas-uk.com, gov.uk, bailii.org, agco.ca, mga.org.mt, anj.fr, boe.es | 29 MB, 20 files |

Parsing scripts: `scripts/parse_ohio_voids.py`, `scripts/parse_nc_voids.py`, `scripts/parse_va_voids.py`.
