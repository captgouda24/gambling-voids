# Industry-side quantitative evidence on sportsbook void / cancellation / resettlement rates

Scope note: The searches were limited, about 18 tool calls. The strongest new evidence is two state regulator time series that report voided and cancelled wagers as a separate line: North Carolina and Virginia. Both were downloaded, parsed and saved as CSV. Operator filings, integrity monitors and press items are summarized below. Other states were not checked directly; see Gaps.

## Q1. Do state revenue reports separate voided/cancelled wagers from handle? (time series)

### Takeaway
Yes, in at least four places: North Carolina, Virginia, Maine (by operator) and Ohio (in aggregate). In the two clean time series, voided plus cancelled wagers run at about **0.3–1.0% of handle**. Pooled figures:
- NC: **0.61%**, over Mar 2024–Oct 2026, $116.4M of $19.15B.
- VA: **0.55%**, over Nov 2023–Oct 2026 with 2 months missing, $112.7M of $20.65B.
- Ohio: a press analysis of state data found **0.91%**, $77M of $8.5B in the first 13 months of legal betting.

Voids equal roughly **3–13% of gross gaming revenue**: 5.9% pooled in NC. The share is highest in summer (MLB and tennis season) and lowest in football season. In Virginia the void share has trended down, from 0.68% in 2024 to 0.40% in Jan–Oct 2026. Score-correction resettlements are tiny in NC: $29 to $2,546 a month, against $2–6M of voids.

### Cited Findings
- **North Carolina (NC Lottery Commission / NCSLC)**
  - Monthly sports betting revenue reports have a "Cancelled/Void Wagers" column next to Paid, Promo and Total Wagering Revenue (handle), Amounts Paid as Winnings, and GWR. [NCSLC FY2025 report](https://ncgaming.gov/wp-content/uploads/2026/04/NCSLC-Sports-Betting-Revenue-Report-June-2025.pdf)
  - Definitions in the report:
    - Cancelled Wager: "valid at the time that it was made but has since been invalidated … due to an event or action that prevents its completion."
    - Void Wager: "not valid at the time it was placed or … has since become invalid for reasons, including but not limited to the change in eligibility status of an event participant." This means player scratches on props are explicitly part of the void category.
    - Resettlement: "a wager that was initially determined as a win, loss, or tie and has been changed due to a correction in the scoring of the event."
  - Source: [same](https://ncgaming.gov/wp-content/uploads/2026/04/NCSLC-Sports-Betting-Revenue-Report-June-2025.pdf)
- **NC void amounts by fiscal year**
  - FY2024 (Mar–Jun 2024, launch period): $14.35M on $2.232B total handle, 0.64%. Launch month March 2024 was 0.31%, when promo handle was $202.6M of $659.3M. [NCSLC FY2024](https://ncgaming.gov/wp-content/uploads/2026/04/NCSLC-Sports-Betting-Revenue-Report-June-2024.pdf)
  - FY2025: $38.80M on $6.636B, 0.58%. [NCSLC FY2025](https://ncgaming.gov/wp-content/uploads/2026/04/NCSLC-Sports-Betting-Revenue-Report-June-2025.pdf)
  - FY2026: $44.38M on $7.623B, 0.58%. [NCSLC FY2026](https://ncgaming.gov/wp-content/uploads/2026/07/NCSLC-Monthly-Revenue-Report-June-2026.pdf)
  - FY2027 YTD (Jul–Oct 2026): $18.89M on $2.664B, 0.71%. October 2026 alone: $5.67M on $858.7M. [NCSLC Oct 2026](https://ncgaming.gov/wp-content/uploads/2026/12/NCSLC-Sports-Betting-Revenue-Report-October-2026.pdf)
- **NC resettlement footnotes**, all "applied by an operator":
  - Mar 2024: $47
  - Jul 2024: $29
  - Sep 2024: $216
  - Nov 2024: $1,060
  - Dec 2024: $1,572
  - Mar 2025: $1,646
  - Apr 2025: $2,546
  - Nov 2025: $516
  - Dec 2025: $886
  - Sources: [FY2024](https://ncgaming.gov/wp-content/uploads/2026/04/NCSLC-Sports-Betting-Revenue-Report-June-2024.pdf), [FY2025](https://ncgaming.gov/wp-content/uploads/2026/04/NCSLC-Sports-Betting-Revenue-Report-June-2025.pdf), [FY2026](https://ncgaming.gov/wp-content/uploads/2026/07/NCSLC-Monthly-Revenue-Report-June-2026.pdf)
- **NC arithmetic.** GWR ≈ Total Wagering Revenue − Cancelled/Void − Winnings. For example, July 2024: 340,375,354 − 2,763,137 − 295,386,206 = 42,226,011, against a reported 42,226,041. The $30 difference matches the $29 resettlement. So NC "handle" is **gross of voids**, and voids are netted out only in GWR. [NCSLC FY2025](https://ncgaming.gov/wp-content/uploads/2026/04/NCSLC-Sports-Betting-Revenue-Report-June-2025.pdf)
- **NC monthly range** (my computation from the PDFs): 0.31% (Mar 2024) to 0.88% (Jun 2026), median 0.66%. Voids as a share of GWR range from 3.1% to 13.5% (Jul 2025).
- **Virginia (Virginia Lottery monthly reports to the Governor and General Assembly, filed as RGA "RD" documents)**
  - Each report lists "Void and Cancelled wagers" as a deduction from total wagers in computing adjusted gross revenue (AGR).
  - Example, July 2026: Total wagers $609,159,469.62; Void and Cancelled ($2,322,455.51), which is 0.38%; AGR $55,389,968.47.
  - Source: [VA Lottery July 2026 report, RD532](https://rga.lis.virginia.gov/Published/2026/RD532/PDF)
- **VA earliest month collected:** Nov 2023, $3,249,410.57 void on $638,831,057.47 wagers, 0.51%. [RD23 (2024)](https://rga.lis.virginia.gov/Published/2024/RD23/PDF)
- **VA fiscal-year totals** from the annual report:
  - FY2023: void/cancelled $37.1M on total wagers $5,125.6M, 0.72%.
  - FY2022: $31.6M on $4,297.8M, 0.74%.
  - Source: [VA Lottery Sports Betting Annual Report FY2023, RD108 (2024)](https://rga.lis.virginia.gov/Published/2024/RD108/PDF)
- **VA calendar-year void share** (my computation from the monthly PDFs):
  - 2024: 0.68%
  - 2025: 0.55% (10 months; Oct and Nov 2025 reports not found)
  - Jan–Oct 2026: 0.40%
  - Monthly range: 0.29% (Mar 2026) to 0.98% (Aug 2024).
  - Source: [monthly RD series](https://rga.lis.virginia.gov/Published/2026/RD864/PDF)
- **Seasonality, pooled void share by calendar months** (my computation):

  | State | Jun–Aug | Sep | Oct–Jan | Feb–May |
  |---|---|---|---|---|
  | NC | 0.79% | 0.66% | 0.51% | 0.58% |
  | VA | 0.63% | 0.55% | 0.49% | 0.56% |

  Derived from the CSVs below.
- **Ohio:** sportsbooks voided more than $77M of bets. That is 0.91% of the $8.5B wagered in the 13 months through Jan 30 (implicitly 2024), from "state data."
  - The Ohio Casino Control Commission overturned two operator voids "last year," affecting 10 bettors.
  - The OCCC says voids for obvious errors are permitted if operators follow house rules and communicate the reason.
  - No breakdown by reason or operator was published.
  - Source: [WCPO I-Team](https://www.wcpo.com/news/local-news/i-team/ohio-sportsbooks-voided-77-million-in-bets-over-13-months-frequently-citing-obvious-errors)
- **Maine:** the Gambling Control Unit's monthly revenue form (MGCU 8600) has a separate "voided and canceled wagers" line. It requires a supporting system report covering "reasons for adjustments, voided and cancelled wagers." [MGCU 8600 form](https://www.maine.gov/dps/sites/maine.gov.dps/files/inline-files/6%20-%20MGCU%20-%208600%20Monthly%20Revenue%20Report_1.pdf)
  - Per-tribe/operator filings are posted, for example [Passamaquoddy (DraftKings partner) WE 01-31-2025](https://www.maine.gov/dps/sites/maine.gov.dps/files/inline-files/website_Passamaquoddy%20WE%2001-31-2025.pdf) and [Penobscot/Maliseet/Micmac (Caesars partner) WE 03-31-2026](https://www.maine.gov/dps/sites/maine.gov.dps/files/inline-files/website_Penobscot%20Maliseet%20Micmac%20WE%2003-31-2026.pdf).
  - Trade press reported statewide voided bets of $137,112 in November 2023. DraftKings handle that month was $30.5M. [iGaming Business via search snippet](https://igamingbusiness.com/?p=278335)
  - Search snippets quoted $89,812.16 (Passamaquoddy, Jan 2025) and $70,039.83 (PMM, Mar 2026). I could not verify these: my direct download returned an HTML page instead of the PDF.
- **Illinois:** the rule requires licensees to file a monthly summary of cancelled, voided and refunded wagers with the IGB, and to log each void or cancel. The search did not establish whether these are published; IGB public monthly reports show handle, AGR and tax. [Ill. Adm. Code 11 §1900.1170 (JCAR)](https://ilga.gov/commission/jcar/admincode/011/011019000K11700R.html)
- **Missouri (2025 rules):** the same monthly summary of cancelled, voided and refunded wagers is required for retail and mobile.
  - Operators may ask the commission to approve a void.
  - A bettor may request review, and the MGC may order the bet honored if there was "no reasonable basis" for the void.
  - Source: [11 CSR 45-20.470 proposed rule](https://www.mgc.dps.mo.gov/RulesNRegs/csr_proposed/2025_csr_prop/11%20CSR%2045-20.470%20Proposed%20Rule.pdf)

### Data files saved (for manifest)
| File | Content | Source URL | Size |
|---|---|---|---|
| `/home/user/gambling-voids/data/raw/industry/nc_sports_wagering_voids_monthly.csv` | Tidy, 32 rows, Mar 2024–Oct 2026. Columns: state, month, paid_handle, promo_handle, total_handle, cancelled_void_wagers, winnings_paid, gross_wagering_revenue, est_tax, resettlement_amount, void_share_of_total_handle, void_to_ggr, source_file, source_url | NCSLC PDFs below | 7.8 KB |
| `/home/user/gambling-voids/data/raw/industry/nc/NCSLC-Sports-Betting-Revenue-Report-June-2024.pdf` | FY2024 report | https://ncgaming.gov/wp-content/uploads/2026/04/NCSLC-Sports-Betting-Revenue-Report-June-2024.pdf | 295 KB |
| `.../nc/NCSLC-Sports-Betting-Revenue-Report-June-2025.pdf` | FY2025 report | https://ncgaming.gov/wp-content/uploads/2026/04/NCSLC-Sports-Betting-Revenue-Report-June-2025.pdf | 312 KB |
| `.../nc/NCSLC-Monthly-Revenue-Report-June-2026.pdf` | FY2026 report | https://ncgaming.gov/wp-content/uploads/2026/07/NCSLC-Monthly-Revenue-Report-June-2026.pdf | 426 KB |
| `.../nc/NCSLC-Sports-Betting-Revenue-Report-October-2026.pdf` | FY2027 YTD report | https://ncgaming.gov/wp-content/uploads/2026/12/NCSLC-Sports-Betting-Revenue-Report-October-2026.pdf | 263 KB |
| `/home/user/gambling-voids/data/raw/industry/va_sports_betting_voids_monthly.csv` | Tidy, 34 rows, Nov 2023–Oct 2026; Oct and Nov 2025 missing. Columns: state, month, total_wagers, void_cancelled_wagers, winnings, noncash_winnings, adjusted_gross_revenue, void_share_of_wagers, void_to_agr, source_file, source_url | per-row RGA URLs | 5.4 KB |
| `/home/user/gambling-voids/data/raw/industry/va/VA_<pubyear>_RD<n>.pdf` (35 files) | VA Lottery monthly reports, plus FY2023 annual report (RD108, 2024) | https://rga.lis.virginia.gov/Published/<pubyear>/RD<n>/PDF | 5.6 MB total |

Parsing notes:
- **NC:** Month rows were parsed from `pdftotext -layout`. Fiscal year runs July–June.
- **VA:** The report month was taken from the text "month of X". Nov and Dec reports are published early the following year, so year = publication year − 1 for those two months.
- **VA RD numbers:** found by scanning RD1–RD900 titles for 2024–2026. Reports for Oct and Nov 2025 were not in that range; they may have RD numbers above 900 or be unpublished.
- **Scripts:** `/tmp/claude-0/s/320370037696/scratchpad/scripts/nc.py` and `va.py`.

### Inferences
- A defensible US benchmark for all voids and cancellations combined, across every reason, is **about 0.4–0.9% of handle**, or about 4–9% of GGR. The welfare-relevant subset (operator-initiated palpable-error voids) must be a small part of this.
- The summer peak (NC ≈0.79% vs ≈0.51% in football months) fits a large share of voids coming from postponements and rainouts (MLB), retirements and walkovers (tennis), and player non-participation on props. Error-driven voids would not be expected to be seasonal in the same way. This is an inference, not a reported breakdown.
- Neither state splits voids by reason. NC's definitions show the line mixes operator-error voids, event-cancellation voids and player-eligibility voids.
- Virginia's decline in void share from 2024 to 2026 could reflect several things: fewer operator errors, changes in prop/parlay house rules (for example, "action" vs "void" on scratched legs), or changes in reporting. Nothing found here identifies which.
- Because NC and VA count void stakes in handle and deduct them only in GGR/AGR, published "hold %" in these states is understated relative to effective handle.

### Gaps
- I did not directly check PA PGCB, Iowa IRGC, Indiana IGC, Tennessee SWC, Colorado, Michigan, NY, Arizona, Kansas, Maryland or Massachusetts reports for a void line. My working knowledge is that those report handle, payouts or prizes, promos and GGR without a void line. That is unverified here and should be checked before stating it as fact.
- Maine's per-operator monthly void figures exist but were not collected; the PDF URLs returned HTML to curl. This is a good next target because Maine's figures are operator-level.
- Ohio's underlying state data for the $77M figure was not located. The WCPO article gives no date or year, though it is implicitly early 2024.

## Q2. Operator 10-K / annual-report disclosures on palpable / pricing errors

### Takeaway
DraftKings, Caesars, Rush Street/BetRivers and VIP Play disclose palpable errors only as a *risk factor*. The risk they describe is that regulators may not let them void. No search result showed a quantified annual dollar figure for voided bets or losses from errors in these filings. Quantified incidents come from regulators and the press instead.

### Cited Findings
- **DraftKings 10-K risk factor (FY2020–FY2025):**
  - Palpable errors in odds-making "may occasionally occur in the normal course of business, sometimes for large liabilities."
  - It is "generally commonplace" worldwide to void such bets, and in most mature jurisdictions this needs no regulatory approval.
  - In some US jurisdictions, regulatory approval to void is required. If voiding were not allowed, DK "could be exposed to large liabilities."
  - Sources: [DraftKings 10-K FY2024](https://www.sec.gov/Archives/edgar/data/1883685/000188368525000010/dkng-20241231.htm); [FY2025](https://www.sec.gov/Archives/edgar/data/1883685/000188368526000013/dkng-20251231.htm); [FY2020](https://www.sec.gov/Archives/edgar/data/1772757/000110465921028617/tm217048d1_10k.htm)
- **Caesars 10-K:** if regulators "do not permit us to void or re-set odds to correct odds on bets associated with large obvious errors," Caesars "could be subject to covering significant liabilities." [Legal Sports Report 10-K roundup](https://www.legalsportsreport.com/176356/10-k-notes-who-listed-sports-betting-limits-change-as-a-risk/). Rush Street/BetRivers is cited there as listing the same risk.
- **VIP Play / KeyStar 10-K:** "it is unclear long term if state-by-state regulators will consistently approve the voiding of bets or re-setting odds to correct odds." [VIP Play 10-K FY2024](https://www.sec.gov/Archives/edgar/data/1832161/000149315224037866/form10-k.htm)
- **DraftKings, Oct 24 2023 NBA Lakers–Nuggets wrong-totals incident.** This is the best-documented multi-state case of regulators rejecting voids.
  - New Jersey DGE denied voiding 215 winning bets and requires obvious-error bets to be paid. [SportsBettingDime](https://www.sportsbettingdime.com/news/industry/new-jersey-declines-draftkings-request-to-void-winning-bets/)
  - Connecticut DCP rejected voiding 81 bets, about $151,000 in payouts.
  - Massachusetts: the request covered $4,182 staked by 138 bettors, with $575,437 of potential payouts. The MGC let DK cancel but required refunds of 3x stake, $15,546. DK also gave discretionary bonuses to 14 customers.
  - Ohio did not investigate; 4 Ohio complainants claimed $36,095.
  - Source for the CT, MA and OH items: [WCPO](https://www.wcpo.com/news/local-news/i-team/ohio-sportsbooks-voided-77-million-in-bets-over-13-months-frequently-citing-obvious-errors)
- **Massachusetts, separate case:** regulators denied DraftKings' attempt to void about $934,000 in winning bets from a multi-leg parlay pricing error, saying DK should have stopped the bets before acceptance. [CardPlayer](https://www.cardplayer.com/poker-news/1629462-massachusetts-regulators-deny-draftkings-attempt-to-void-winning-bets)
- **Illinois Gaming Board** issues formal Rule 1900.1170(j) orders resolving disputed voids. Example: [IGB order, Hattab v. DraftKings, 2022-02-18](https://igb.illinois.gov/content/dam/soi/en/web/igb/documents/sports/1170-orders/20220218-rule1170j-order-hattab-draftkings.pdf). This shows IL publishes individual void-dispute orders that could be compiled into a dataset; the order was not read here.
- **Industry/legal overview of resolving palpable errors:** [IMGL Magazine, "Beating the Odds: Resolving Sportsbook Mistakes Fairly"](https://www.imgl.org/publications/imgl-magazine-volume-3-no-1/beating-the-odds-resolving-sportsbook-mistakes-fairly/), not read in full.

### Inferences
- Single palpable-error incidents in the US involve hundreds of bets and from about $10^5 to $10^6 of payouts. Statewide voids run at $3–6M per month in NC and VA. So large publicized palp incidents are probably a small share of total void dollars, and most voids are likely routine: postponements, scratches, related contingencies, late bets.
- Regulators in NJ, CT and MA have repeatedly declined or limited operator voids. This is consistent with the risk-factor language and suggests that US palp voids are constrained compared with the UK.

### Gaps
- I did not run SEC EDGAR full-text searches. Flutter/FanDuel 20-F/10-K, Entain, Penn, Genius and Sportradar filings were not checked, and no quantified dollar impact of trading errors was found.
- No operator discloses void share or void composition in financial filings, based on what was found.

## Q3. Integrity monitors: alerts and their link to voided bets

### Takeaway
Integrity monitors publish counts of suspicious *alerts* or *matches*, not counts or dollars of *voided bets*. On the volumes below, integrity-driven voids are negligible relative to total voids.

### Cited Findings
- **IBIA 2024:**
  - 219 suspicious betting alerts, up 17% from a revised 187 in 2023 and 11% below the 2020–23 average of 245.
  - Football had 75 and tennis 58, together 61%.
  - Europe fell from 113 to 80.
  - Sources: [Gambling Insider](https://www.gamblinginsider.com/news/28347/ibia-integrity-report-2024-finds-219-suspicious-betting-alerts-across-the-year); [SBC News](https://sbcnews.co.uk/sportsbook/2025/02/14/ibia-suspicious-alerts-2024/)
- **IBIA quarterly 2024:** Q1 56 alerts, Q2 90, Q3 42. [CDC Gaming Q1](https://cdcgaming.com/ibia-reports-56-suspicious-betting-alerts-in-the-first-quarter/); [Gambling Insider Q2](https://www.gamblinginsider.com/?p=68197); [European Gaming Q3](https://europeangaming.eu/portal/latest-news/2024/10/23/169115/42-suspicious-betting-alerts-reported-by-ibia-in-q3-2024/)
- **Sportradar UFDS 2025 ("Integrity in Action 2025," Feb 10 2026):**
  - 1,116 suspicious matches across more than 1 million monitored events in 70 sports, about 1% fewer than 2024.
  - Soccer 618 (730 in 2024); basketball 233 (187 in 2024).
  - North and Central America: 84, nearly double 2024.
  - AI-flagged matches up 56%, to 682. The 2024 baseline is reported as 436 in one source and 432 in another.
  - Sources: [Sportradar](https://sportradar.com/content-hub/news/sports-integrity-strengthens-as-global-match-fixing-declines-in-2025/); [SportsBettingDime](https://www.sportsbettingdime.com/news/betting/sportradar-reports-global-decline-in-2025-match-fixing/)

### Inferences
- About 1,100 suspicious matches out of more than 1M monitored events is about 0.1% of events. Even if every flagged match led to voids, which it does not (monitors usually do not void bets), integrity voids would be a tiny slice of the 0.4–0.9% of handle voided in the US.

### Gaps
- No public figure was found linking IBIA or UFDS alerts to bets actually voided or stakes withheld. US Integrity figures were not found.

## Q4. Odds-provider / trading-error frequency and mass-void incidents

### Takeaway
No systematic data on how often pricing errors occur was found in the time available. The evidence is incident-level, as in the DK October 2023 case above.

### Cited Findings
- DraftKings states that palpable errors "may occasionally occur in the normal course of business." [DK 10-K FY2024](https://www.sec.gov/Archives/edgar/data/1883685/000188368525000010/dkng-20241231.htm)
- Ohio press analysis says operators "frequently" cited "obvious errors" when voiding, but gives no breakdown by reason. [WCPO](https://www.wcpo.com/news/local-news/i-team/ohio-sportsbooks-voided-77-million-in-bets-over-13-months-frequently-citing-obvious-errors)

### Inferences
- The best available upper bound on error-driven voids is the total void line: 0.4–0.9% of handle.

### Gaps
- Not researched due to tool budget:
  - Kambi, OpenBet and Sportradar feed-error mass-void incidents
  - Courtsiding and latency statistics
  - Betfair void/lapsed shares
  - Kaggle or Hugging Face bet-history datasets with void flags

  These remain open for another researcher.
