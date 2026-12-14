# Patron disputes, complaints and litigation over sportsbook bet voiding/resettlement (US 2018–2026, plus non-US notes)

Method note: CourtListener's API was queried (opinions search). Many news sites returned HTTP 403 to the fetch tool, so several facts below rest on search-engine summaries of those articles rather than full-text reads. These are flagged "(search summary)". The Illinois Gaming Board (IGB) orders were downloaded and read in full text. They are the strongest primary evidence here.

Primary documents saved to `/home/user/gambling-voids/data/raw/disputes/`:
- `igb_20210315-rule1170d-order-pointsbetillinoisllc-hawthorneracecourseinc.pdf`: PointsBet correlated NFL parlays (Mar 15, 2021)
- `igb_20210611-rule1170d-order-pointsbetillinoisllc-hawthorneracecourseinc.pdf`: PointsBet first-basket prop past-posting (Jun 2021)
- `igb_20220112-rule1170j-order-llewellyn-draftkings.pdf`: Llewellyn v. DraftKings cash-out error (Jan 12, 2022)
- `igb_20220218-rule1170j-order-hattab-draftkings.pdf`: Hattab v. DraftKings (Feb 18, 2022). Image-only PDF, so I could not extract its details; the search-visible text shows only that the request was DENIED.
- `igb_20220424-rule1170d-order-professionalfightersleague-betmgm.pdf`: PFL pre-recorded event (Apr 2022)
- `igb_20230424-rule1170j-order-patrons-pointsbetillinoisllc.pdf`: PointsBet +1700 double-double prop (Apr 24, 2023)
- `igb_20231127-rule1170j-order-patrons-draftkings.pdf`: DraftKings/Sportcast first-quarter feed error (Nov 27, 2023)
- `igb_1170c_awi_elgin_2025-02-20.pdf`: Caesars suspicious NCAA wagers, request DENIED (Feb 20, 2025)
- `igb_20250603-rule_1170j-order-betmgm-chicago-bulls-indiana-pacers-parlay.pdf`: Aiello v. BetMGM, $389K SGPs (Jun 3, 2025)
- `igb_1170j_fanatics_2026-03-27.pdf`: Levian v. Fanatics, proxy/account-sharing voids (Mar 27, 2026)
- Index of all IGB void orders: https://igb.illinois.gov/sports-wagering/1170-orders.html

---

## 1. US court cases (lawsuits over voided bets / glitches)

### Takeaway
Few voided-bet disputes reach a court ruling on the merits. Nearly all are resolved by regulators, or by the operator paying under media or regulator pressure. I found no reported US court judgment that forced a sportsbook to honor a palpable-error bet. The most significant pending sports case is Bavas v. DraftKings ($14.2M, S.D. Iowa). The most significant appellate ruling concerns an iGaming glitch, not sports: Davis v. BetMGM (Mich. 2025) held that Michigan's gaming act does not bar a patron's common-law suit over a voided ~$3M win.

### Cited Findings
- **Bavas v. DraftKings (Iowa state court, removed to U.S. District Court, S.D. Iowa, Des Moines).** Nicholas Bavas placed five parlays on the rain-shortened 2024 AT&T Pebble Beach Pro-Am. The displayed payouts totaled $14,204,782.26. DraftKings voided the parlays and refunded his $325 stake. Bavas argues the "futures" rule does not apply to multi-player parlays. DraftKings says its rules allow cancellation for error and cites a "Tournament Futures Winner" rule. Bavas sought summary judgment, and one report gives a trial date of Sept 28, 2026. I found no reported ruling. — [Covers (Jun 5, 2025)](https://www.covers.com/industry/iowa-residents-lawsuit-against-draftkings-for-14-point-2-million-dollars-non-payment-moves-to-federal-court-june-5-2025); [Casino.org](https://www.casino.org/news/draftkings-says-fine-print-shields-it-from-14-2m-golf-bet-payout/); [CDC Gaming](https://cdcgaming.com/brief/iowa-man-asks-for-judges-decision-in-14-million-draftkings-lawsuit/); [Times-Republican (Jan 2026)](https://www.timesrepublican.com/news/2026/01/iowa-bettor-sues-draftkings-over-14-2m-pebble-beach-parlays/) (search summary)
- **Jacqueline Davis v. BetMGM LLC, Michigan Supreme Court No. 166281, decided 2025-07-22.** The claim concerns roughly $3M in online-casino winnings that BetMGM voided over a game glitch. The court ruled 7-0 that the Michigan gaming act does not bar the patron's suit. This reversed lower-court dismissals, so the case goes back to the trial court. — [CourtListener opinion](https://www.courtlistener.com/opinion/10638857/jacqueline-davis-v-betmgm-llc/); [Covers](https://www.covers.com/industry/michigan-supreme-court-sides-with-gambler-against-betmgm-july-23-2025); [Law360](https://law360.com/articles/2368064); earlier dismissal: [Bloomberg Law, "BetMGM Wins Suit After Denying Online Gambler $3 Million Payout"](https://news.bloomberglaw.com/litigation/betmgm-wins-suit-after-denying-online-gambler-3-million-payout)
- **Michigan bettors' suit over an online game glitch:** "BetMGM must face Michigan bettors suit over online game glitch." — [Bloomberg Law](https://news.bloomberglaw.com/litigation/betmgm-must-face-michigan-bettors-suit-over-online-game-glitch) (headline only)
- **Sale v. BetMGM** is a complaint about promotions ("risk-free" bets), not voids. It is relevant because it shows bonus-terms disputes do reach litigation. — [Complaint PDF](https://truthinadvertising.org/wp-content/uploads/2023/03/Sale-v-BetMGM-complaint.pdf)
- **SBC Nevada, LLC v. Miomni Sports Ltd., Bankr. D. Nev. Adv. No. 22-01166 (opinion 2025-08-15).** This is a B2B dispute over sportsbook platform software. It surfaced in the CourtListener search for "obvious error" + DraftKings, and I did not review its relevance to voids. — [CourtListener](https://www.courtlistener.com/opinion/10655041/sbc-nevada-llc-individually-and-as-successor-in-v-miomni-sports-ltd-a/)
- **CourtListener coverage is thin.** Opinion searches for "sportsbook voided bet" and "FanDuel voided wager" returned 0 results. "obvious error" DraftKings returned 8, mostly unrelated (Kalshi, MLB Players v. DraftKings, securities). — CourtListener API v4 search, queried 2026-12-14
- **Non-US benchmark: Green v. Petfre (Gibraltar) Ltd t/a Betfred [2021] EWHC 842 (QB).** The High Court of England and Wales ordered Betfred to pay a £1.7M blackjack jackpot (won January 2018) that it had withheld, claiming a software glitch. Mrs Justice Foster held that the terms were inadequate to exclude liability, and Betfred did not appeal. — [DLA Piper](https://www.dlapiper.com/en/insights/publications/2021/08/green-v-betfred-online-gaming-platform); [CasinoBeats](https://casinobeats.com/2021/04/08/betfred-to-pay-1-7m-after-andrew-green-wins-high-court-battle/)

### Inferences
- US litigation risk for voids is low but rising. Davis opens a common-law contract route in Michigan despite the regulatory scheme, and Bavas tests whether house-rule "error" clauses reach unusual settlement situations (weather-shortened events) rather than pricing errors.
- Courts generally defer to the regulatory-complaint process. Given the patron-review rules in IL, MA and NJ, the regulator is the real forum.

### Gaps
- I could not verify the brief's premise of a "2022 NJ Week 1 NFL parlay / ~$1,000 parlay" lawsuit against DraftKings. No search or CourtListener hit was found.
- The "2020 FanDuel Broncos-Raiders 750/1" incident actually happened in **September 2018** and was not litigated (see section 4).
- No class action specifically over voided bets or account limiting was found. Class actions against DraftKings and FanDuel in 2025-26 concern addiction and promotions.
- I did not search PACER dockets directly. The status of Bavas after early 2026 is unknown.

---

## 2. Regulator dispute decisions (IL, MA, NJ, NV, OH, VA)

### Takeaway
Outcomes depend heavily on the state's rule design:
- **Prior approval to void (NJ, MA, PA):** the regulator often forces payment. NJ and CT paid on the Oct 2023 DraftKings feed error that 18 other states allowed to be voided. MA denied DraftKings' $934K void in Dec 2025.
- **Operator voids first, patron appeals later (IL, OH, NV):** the regulator usually upholds the void when there is a clear mispricing.
- **Integrity-based cancellations** without hard evidence have been denied (IL/Caesars 2025).

### Cited Findings
**Illinois Gaming Board (Rule 11 Ill. Adm. Code 1900.1170). Primary documents read.**

Under Rule 1170(k) the operator may void for "obvious error" (incorrect odds, etc.). Under Rule 1170(j) the patron may seek Administrator review, and the void is upheld if there is a "reasonable basis." Under Rule 1170(c)/(d) the operator asks the Administrator to cancel a class of wagers, judged on integrity, illegality, fairness and public policy. — [IGB 1170 orders page](https://igb.illinois.gov/sports-wagering/1170-orders.html)

| Date | Operator / case | What happened | Outcome |
|---|---|---|---|
| Mar 15, 2021 | PointsBet (Hawthorne), Rule 1170(c) | Human configuration error let correlated parlays bypass manual review: NFL Conference Championship moneyline + Super Bowl futures priced as independent legs. Many accounts appeared to knowingly exploit it, including new accounts and shared devices. | **Granted**: wagers cancelled. [PDF](https://igb.illinois.gov/content/dam/soi/en/web/igb/documents/sports/1170-orders/20210315-rule1170d-order-pointsbetillinoisllc-hawthorneracecourseinc.pdf) |
| Jun 2021 | PointsBet, Rule 1170(c) | Technical error left a manually built "first basket" prop open after the outcome was known (May 22, 2021, Trail Blazers v. Nuggets). Two bets placed (past-posting). | **Granted**, refunded "regardless of outcome." [PDF](https://igb.illinois.gov/content/dam/soi/en/web/igb/documents/sports/1170-orders/20210611-rule1170d-order-pointsbetillinoisllc-hawthorneracecourseinc.pdf) |
| Jan 12, 2022 | Llewellyn v. DraftKings (Casino Queen) | DraftKings voided 97 wagers placed Oct 18, 2021 (Bucks-Nets) on grounds of obvious error in the cash-out feature. Across the season, 15 patrons placed 458 wagers and cashed out on the erroneous calculations. | **Patron denied**, voids stand. [PDF](https://igb.illinois.gov/content/dam/soi/en/web/igb/documents/sports/1170-orders/20220112-rule1170j-order-llewellyn-draftkings.pdf) |
| Feb 18, 2022 | Hattab v. DraftKings | Single wager, obvious error. | **Patron denied**. [PDF](https://igb.illinois.gov/content/dam/soi/en/web/igb/documents/sports/1170-orders/20220218-rule1170j-order-hattab-draftkings.pdf) |
| Apr 2022 | BetMGM (Par-A-Dice), Rule 1170(c) | PFL Challenger Series week 7 was filmed about a week before its Apr 1, 2022 broadcast, so the outcome may have been knowable (integrity). | **Granted**: all IL operators' wagers on the event cancelled. [PDF](https://igb.illinois.gov/content/dam/soi/en/web/igb/documents/sports/1170-orders/20220424-rule1170d-order-professionalfightersleague-betmgm.pdf) |
| Apr 24, 2023 | Patrons v. PointsBet | PointsBet offered Jones double-double at +1700 against a fair price of about +300 (a competitor had +311). Total IL stake $512. | **Patrons denied**. [PDF](https://igb.illinois.gov/content/dam/soi/en/web/igb/documents/sports/1170-orders/20230424-rule1170j-order-patrons-pointsbetillinoisllc.pdf) |
| Nov 27, 2023 | Patrons v. DraftKings | On Oct 24, 2023 (Lakers-Nuggets), data supplier Sportcast fed first-quarter prop lines that DraftKings' system read as full-game lines. The error lasted 11 minutes (3:22–3:33 pm CDT), and the feed was disabled at 3:35. 301 SGP wagers were voided, with total IL stake $19,048.60. | **Patrons denied**. [PDF](https://igb.illinois.gov/content/dam/soi/en/web/igb/documents/sports/1170-orders/20231127-rule1170j-order-patrons-draftkings.pdf) |
| Feb 20, 2025 | Caesars (Grand Victoria Elgin), Rule 1170(c) | Request to cancel 11 wagers by 3 related (family) accounts on the 1H spread of Norfolk State v. Stony Brook, Dec 1, 2024, flagged as "suspicious" by size, volume and pattern. Stakes $5,850, potential payout about $11,103. More than 60 days later IGB staff had found no probative evidence. | **Denied**: "suspicion without more is insufficient." Caesars ordered to honor. [PDF](https://igb.illinois.gov/content/dam/soi/en/web/igb/documents/sports/1170-orders/20250220-rule1170c-order-americanwageringinc-elginriverboatresort-ncaa%20game.pdf) |
| Jun 3, 2025 | Aiello v. BetMGM | On Mar 1, 2025 (Bulls-Pacers), stale leg pricing inflated SGP odds. Four $500 SGPs were placed at +17500, +25000, +35000 and +35000, against correct prices of +1860, +2700, +3200 and +3600 (about 9–10x too high). Potential payout about $389K. | **Patron denied**. [PDF](https://igb.illinois.gov/content/dam/soi/en/web/igb/documents/sports/1170-orders/20250603-rule%201170j-order-betmgm-chicago-bulls-indiana-pacers-parlay.pdf); [Yogonet](https://www.yogonet.com/international/news/2025/06/09/107575-illinois-regulators-uphold-betmgms-decision-to-void-389-000-in-bets-over-odds-error) |
| Mar 27, 2026 | Levian v. Fanatics | 39 wagers (Nov 20–29, 2025) voided on suspicion of proxy betting or account sharing. Evidence: a login from Great Neck, NY, then a bet from Chicago two hours later, and a stake $15,000 above any prior stake. Voided under Rule 1120(g) (prohibited wagers are void). | **Patron denied**. [PDF](https://igb.illinois.gov/content/dam/soi/en/web/igb/documents/sports/1170-orders/20260327-rule-1170-j-order-fanatics-ny-deposit.pdf) |

- Illinois scorecard from the 10 orders on the IGB page: every patron challenge (6 of 6) was denied, and operator cancellation requests were granted 3 of 4. The one denial was the integrity/suspicion case. — [IGB 1170 orders page](https://igb.illinois.gov/sports-wagering/1170-orders.html)
- The IGB's stated principle: the operator's acceptance of risk "does not mean that patrons are permitted to take advantage of inadvertent errors… whether human or technological." In contrast, "the sports wagering industry presents inherent risks to sportsbook operators when setting lines" (Caesars denial). — IGB orders of Jun 2021 and Feb 20, 2025 (PDFs above)

**Massachusetts Gaming Commission (205 CMR 238.35).** Operators may not void for obvious error without prior Commission approval. The Commission issues a written order and may order the wager honored if there is "no reasonable basis to believe there was obvious error." — [205 CMR 238.35 (Justia)](https://regulations.justia.com/states/massachusetts/205-cmr/title-205-cmr-238-00/section-238-35); [MGM Springfield house rules](https://massgaming.com/wp-content/uploads/MGM-House-Rules-3.30.23.pdf)
- **Nov 2023, DraftKings, 178 bets** (the same Oct 24, 2023 Sportcast first-quarter error). Winnings totaled $575,336. The MGC voted 3-2 to allow the void, but required credits to the affected bettors; Sports Handle says the 138 affected patrons received three times their stakes. — [SportsBettingDime](https://www.sportsbettingdime.com/news/industry/massachusetts-mulling-over-draftkings-request-to-void-178-bets-placed-on-incorrect-odds/); [Sports Handle](https://sportshandle.com/massachusetts-gaming-commission-allows-draftkings-void-wagers/); [VegasSlotsOnline](https://www.vegasslotsonline.com/news/2023/11/17/massachusetts-at-odds-over-draftkings-request-to-void-nba-bets-worth-575000/) (search summary; 178 bets vs. 138 patrons may both be correct)
- **Dec 2025, DraftKings, 27 parlays on Nathan Lukes hits (2025 ALCS).** A trader misclassified Lukes as a non-participant, which allowed correlated 5+ to 8+ hit ladders. Lukes got 9 hits, and the winnings totaled $934,137 (some reports say $934,147). DraftKings offered a partial void paying about $96K. The MGC **denied 5-0**. Commissioner Skinner called it "the cost of doing business." Commissioner O'Brien said an obvious error is "a factual and legal impossibility," and that DraftKings' own configuration created it; this was an in-house error, not a third-party feed. — [Bookies.com](https://bookies.com/news/draftkings-seeks-permission-to-void-934137-payout-in-massachusetts); [VegasSlotsOnline](https://www.vegasslotsonline.com/news/2025/12/19/draftkings-error-stands-as-massachusetts-commission-upholds-934k-parlay-win/); [SportsBettingDime](https://www.sportsbettingdime.com/news/betting/massachusetts-denies-draftkings-void-request-leading-to-934k-win-for-sports-bettor/) (search summary)
- **NJ followed MA on the same ALCS error.** The NJ DGE also denied the void, and DraftKings paid about $2.7M–$3M in total across MA and NJ. — [SBC Americas (Dec 22, 2025)](https://sbcamericas.com/2025/12/22/draftkings-mlb-error-millions-payouts/) (search summary)

**New Jersey DGE.** House-rule odds changes require DGE approval.
- **bet365.** On July 22, 2024 the DGE ordered bet365 to repay 199 bettors $519,323 on wagers it had voided or resettled at changed odds, citing "human or technical error." Interim Director Mary Jo Flaherty wrote that once bet365 accepted the wagers, "its only recourse was to seek Division permission to alter or void the wagers." bet365 did not contest and paid. — [Covers (Aug 5, 2024)](https://www.covers.com/industry/new-jersey-gaming-regulators-force-bet365-pay-back-voided-sports-betting-wagers-august-5-2024); [Fortune](https://fortune.com/2024/08/08/bet365-pay-519000-customers-won-sports-bets-shorted-on-payouts/) (search summary)
- **Separate bet365 fine.** NJ fined bet365 $33K in Sept 2024 for accepting bets after outcomes were known (past-posting on the operator side). — [Covers](https://www.covers.com/industry/njdge-fines-bet365-for-known-outcome-wagers-sept-9-2024); [ABC News](https://abcnews.go.com/Sports/wireStory/sports-betting-firm-bet365-fined-33k-taking-bets-113460446)
- **Oct 24, 2023 DraftKings feed error across states.** DraftKings was allowed to void in 18 states (including Indiana). NJ and CT were the only jurisdictions that forced payment. — [ESPN, "A 13-minute error and the erosion of the bettor-bookie relationship" (D. Purdum)](https://www.espn.com/espn/betting/story/_/id/39274104/a-13-minute-error-erosion-bettor-bookie-relationship); mirror at [ABC7](https://abc7.com/sports/a-13-minute-error-and-the-erosion-of-the-bettor-bookie-relationship/14310613) (search summary)
- **NJ's stated policy.** A DGE spokesperson said NJ typically makes operators pay bets even if they were accepted with an "obvious error." — [SportsBettingDime](https://www.sportsbettingdime.com/news/industry/new-jersey-may-not-void-draftkings-bets-accepted-on-incorrect-totals/) (search summary)

**Nevada Gaming Control Board.**
- Two golf bettors were in dispute with William Hill/Caesars over 2023 Australian Open golf longshots. Tison was owed $40,200 and Fowler $40,200 in total ($12,200 + $28,000).
- Board agent Jason Plum initially ruled for Tison after a Jan 9, 2024 hearing.
- William Hill appealed, and the rehearing was set for Oct 2024. The hearing examiner recommended paying Tison $1,000 and Fowler $12,200.
- On June 11, 2025 the NGCB voted to reverse the payouts, accepting the "obvious error" defense under the house rule allowing correction of "misquoted" odds.
- [Las Vegas Review-Journal](https://www.reviewjournal.com/business/casinos-gaming/sports-bettors-thought-they-won-40200-nevada-sportsbook-says-odds-were-obvious-error-3384460/); [CDC Gaming](https://cdcgaming.com/two-nevada-golf-bettors-denied-payments-on-bets-with-incorrect-odds/); [GamblingNews](https://www.gamblingnews.com/news/nevada-regulator-voids-two-bettors-80k-in-golf-bets-over-sportsbook-odds-error/) (search summary)
- William Hill's Nevada house rules (approved 10/3/24, effective 1/14/25) contain the error-correction clause. — [PDF](https://assets.contentstack.io/v3/assets/blt07f2225743220ad0/bltce4b6d095f484bee/686419718628606c603476ad/William_Hill_Nevada_Sportsbook_House_Rules_Approved_10.03.24_Effective_01.14.25.pdf)

**Virginia (Lottery).**
- In 2023, BetMGM cancelled about $214,500 in winnings on three Women's World Cup parlays by teacher Kris Benton, citing obvious error. The void came about 8 hours after placement.
- After media coverage and a Virginia Lottery inquiry, BetMGM paid in full while maintaining the error claim. — [Action Network](https://www.actionnetwork.com/news/betmgm-pays-out-214000-parlay-to-virginia-math-teacher); [WUSA9](https://wusa9.com/article/sports/betmgm-honors-214k-win/65-87882eae-7b10-49af-9811-6a55a5ff297a) (search summary)

**Ohio.** Ohio uses an operator-void model, and the Ohio Casino Control Commission requires operators to "clearly convey the reason for the cancellation." The OCCC did not investigate the Oct 24, 2023 NBA voids, but it reversed two voids sportsbooks sought the prior year. — [WCPO 9 I-Team](https://www.wcpo.com/news/local-news/i-team/ohio-sportsbooks-voided-77-million-in-bets-over-13-months-frequently-citing-obvious-errors) (search summary)

**Pennsylvania.** PGCB found DraftKings' house rules gave it the right to "void wagers accepted in error." PA requires pre-approval for voids, per WCPO. — [Covers, "The House (Rules) Always Wins"](https://www.covers.com/industry/the-house-rule-always-wins-in-sports-betting-aug-29-2025) (search summary)

### Inferences
- **Why bets get voided, by regulator record:**
  1. Odds or pricing errors, by far the most common. These include third-party data-feed misinterpretation (Sportcast), stale leg pricing in SGPs, in-house trader misconfiguration, and correlated-parlay mispricing.
  2. Past-posting or known outcomes (open props, pre-recorded events).
  3. Integrity or suspicion (coordinated accounts).
  4. Account-rule violations (proxy betting, account sharing, out-of-state).
  5. Settlement-rule edge cases (weather-shortened events).
- **Regulators distinguish by who caused the error and by how big the price gap is.** Clear multiples (4–10x a fair price) and third-party feed errors tend to be voidable. Errors in the operator's own configuration (MA 2025) and errors the operator cannot show (bet365 NJ) tend to be honored.
- **Exploitation evidence matters.** Signs that bettors knowingly exploited an error (new accounts, shared devices, max ladders) supports voiding (PointsBet 2021), yet MA honored the ALCS ladders despite apparent exploitation.

### Gaps
- I could not locate full-text NJ DGE orders or MGC written orders. The MGC orders should be in meeting packets at massgaming.com.
- NGCB patron-dispute decisions are not published systematically online. One third-party summary says the NGCB denied nearly $40,000 across four patron disputes in Jan 2025 (unverified).
- No PGCB, Michigan, Colorado or Indiana void-dispute decisions were found.

---

## 3. Aggregate complaint and void statistics

### Takeaway
No US regulator that I found publishes patron complaint counts broken out by "voided bet" category. The best aggregate figure is Ohio's: **$77M+ voided in the first ~13 months (Jan 2023–Jan 30, 2024), about 0.91% of $8.5B handle**, with "obvious error" frequently cited. Another report gives **$82.5M in the first 14 months**.

### Cited Findings
- Ohio sportsbooks voided more than $77M in wagers between launch (Jan 1, 2023) and Jan 30, 2024, about 0.91% of the roughly $8.5B wagered, frequently citing "obvious errors." — [WCPO 9 I-Team](https://www.wcpo.com/news/local-news/i-team/ohio-sportsbooks-voided-77-million-in-bets-over-13-months-frequently-citing-obvious-errors) (search summary)
- Ohio sportsbooks voided $82.5M during their first 14 months. — [PlayOhio](https://www.playohio.com/news/ohio-sportsbooks-void-82-5-million-bets-first-14-months/)
- A per-operator breakdown of Ohio voids exists ("Which Ohio sportsbooks voided the most bets?"). — [Yahoo/WCPO](https://www.yahoo.com/news/ohio-sportsbooks-voided-most-bets-221551635.html) (not read)
- **Caveat on scale:** voided handle includes routine voids such as player non-participation and postponements, not only disputed palpable-error voids. WCPO's figure is not a count of disputes. (Inference from definitions; WCPO says obvious error was "frequently" cited.)
- **Massachusetts reporting:** operators must report every cancelled or voided wager to the Commission (205 CMR 238), and voided amounts are deducted from GGR. They must also keep complaint records for five years. I found no published complaint tallies. — [205 CMR 238 PDF](https://massgaming.com/wp-content/uploads/205-CMR-238_.pdf)
- **Illinois:** 10 published Rule 1170 orders from 2021 to Mar 2026 (6 patron reviews, 4 operator requests), which is a very low rate of formal escalation relative to handle. — [IGB](https://igb.illinois.gov/sports-wagering/1170-orders.html)
- **Anecdotal only:** a Reddit-post analysis puts "bet grading, voiding, odds and payout disputes" at about 30% of sportsbook customer-service complaints. This is not regulator data. — [Sportsbooks.ag](https://sportsbooks.ag/reddit/sportsbook-customer-service-reddit/)

### Inferences
- Voids are economically material (about 1% of handle in Ohio), but formal disputes are rare (about 10 IL orders in 5 years). Most patrons either accept voids or settle informally. Media pressure is an effective channel (FanDuel 2018, BetMGM/VA 2023).

### Gaps
- No BBB, CFPB-style or NCPG data on void complaints was found.
- Whether OH, CO, MI or NY publish complaint counts by category is unverified. NY's 2025 impact report ([PDF](https://gaming.ny.gov/system/files/documents/2026/09/2025mswimpactreport_final.pdf)) covers accounts and wagers, not complaint categories.
- A public-records request for MA 205 CMR 238 void reports would be the best next step.

---

## 4. Famous incidents with numbers (US and non-US)

### Takeaway
High-profile incidents cluster around in-play feed glitches, SGP/correlation mispricing, and data-supplier errors. Operators frequently reverse course and pay when publicity is high.

### Cited Findings
- **FanDuel, Sept 2018 (NJ Meadowlands), Broncos-Raiders.** The live-odds feed showed Denver at 750-1 (+75000) instead of -600. Anthony Prince bet $110 to win $82,610, against $18.35 profit at the correct price. FanDuel first refused, citing "palpable error." After a NJ DGE inquiry it paid in full and also credited 82 random customers $1,000 each. — [ABC News](https://abcnews.com/Sports/fanduel-honoring-bet-paid-82000-due-line-error/story?id=57920419); [NPR](https://www.npr.org/2018/09/19/649622527/what-are-the-odds-fanduel-says-it-wont-honor-huge-payouts-after-error); [Action Network](https://www.actionnetwork.com/news/fanduel-sportsbook-mistake-pay-out-82000-bet)
- **DraftKings/Sportcast, Oct 24, 2023 (Lakers-Nuggets).** First-quarter lines were offered as full-game lines for about 11–13 minutes. Voided in 18 states. NJ and CT paid. MA approved the void with credits (178 bets, $575,336). IL upheld the void (301 SGPs, $19,048.60 stake). — sources in section 2
- **DraftKings, NY, January (year per article).** A vendor mistake led to about $300K in voided NY bets. — [SportsBettingDime](https://www.sportsbettingdime.com/news/industry/draftkings-vendor-mistake-leads-to-300k-in-voided-ny-bets-this-past-january/) (headline only)
- **DraftKings ALCS 2025 (Nathan Lukes).** $934K in MA, denied. About $2.7M total paid across MA and NJ after void requests were rejected. — section 2
- **BetMGM (2023, VA).** $214.5K voided, then paid. **BetMGM (2025, IL).** $389K voided and upheld. — section 2
- **bet365 (2024, NJ).** 199 bets, $519,323, ordered repaid. — section 2
- **William Hill/Caesars (NV).** About $80K in golf voids, upheld by NGCB June 2025. — section 2
- **PointsBet (2021, IL).** Correlated NFL conference/Super Bowl parlays cancelled. Exploitation indicators included new accounts and shared devices. — section 2
- **Integrity-based cancellation attempt.** Caesars asked to cancel 11 suspicious NCAA wagers ($5,850 stake). IL denied. — section 2
- **Non-US:** Betfred (UK) was ordered to pay a £1.7M jackpot withheld for "glitch" (2021). — section 1

### Inferences
- In-play and SGP products, which have automated pricing and many correlated legs, are where errors scale fastest. A single feed glitch produced voids in about 20 states at once (Oct 2023).

### Gaps
- No confirmed figures were found on "hot-hand" or arbitrage cancellations. Sportsbooks typically limit such accounts rather than void their bets, and void-after-the-fact for arbitrage was not documented in regulator records. Voids of bonus-abuse winnings were also not documented in the US records I found.
- Match-fixing-driven cancellations at scale (e.g., Jontay Porter 2024 props) were not researched here. Operators generally paid or held funds rather than voided en masse; unverified.

---

## 5. Operator house-rule language on palpable/obvious error

### Takeaway
Operators' house rules reserve broad rights to void or resettle bets for "obvious error," "palpable error," or odds "misquoted because of human or system error." Their practical breadth depends on state rules: regulator pre-approval in NJ, MA and PA; patron review in IL; operator discretion with notice in OH.

### Cited Findings
- **William Hill (Caesars) Nevada** house rules allow correction of odds or terms "misquoted because of human or system error." — [William Hill NV House Rules PDF](https://assets.contentstack.io/v3/assets/blt07f2225743220ad0/bltce4b6d095f484bee/686419718628606c603476ad/William_Hill_Nevada_Sportsbook_House_Rules_Approved_10.03.24_Effective_01.14.25.pdf); [CDC Gaming](https://cdcgaming.com/two-nevada-golf-bettors-denied-payments-on-bets-with-incorrect-odds/)
- **FanDuel** cited its "palpable error" house rule in 2018. — [CBS Sports](https://www.cbssports.com/nfl/news/fanduel-nj-sportsbook-refuses-to-pay-bettor-82k-on-winning-ticket-claims-glitch-caused-win)
- **DraftKings (MA)** house rules are filed with the MGC. Versions exist for 6.1.23, 8.1.24 and 8.18.25, and the 2025 update revised the definition of "error" that can void a bet. — [DK House Rules 8.18.25](https://massgaming.com/wp-content/uploads/DraftKings-House-Rules-8.18.25.pdf); [8.1.24](https://massgaming.com/wp-content/uploads/DraftKings-House-Rules-8.1.24.pdf); [Covers](https://www.covers.com/industry/the-house-rule-always-wins-in-sports-betting-aug-29-2025)
- **MGM Springfield (MA)**: it "will not cancel or void a wager due to an 'obvious error' without prior approval of the Commission." — [MGM House Rules 3.30.23](https://massgaming.com/wp-content/uploads/MGM-House-Rules-3.30.23.pdf)
- **bet365** argued its house rules allow odds changes for clearly incorrect prices due to human or technical error. NJ responded that house rules are approved on condition that odds changes are approved by the DGE. — [Covers](https://www.covers.com/industry/new-jersey-gaming-regulators-force-bet365-pay-back-voided-sports-betting-wagers-august-5-2024)
- **Illinois Rule 1900.1170(k)** lets operators void where "a reasonable basis exists to believe there was obvious error," including "the wager was placed with incorrect odds." — IGB orders (PDFs above)
- **Criticism.** A compliance expert called obvious-error clauses a "get out of jail free" card. — [WCPO](https://www.wcpo.com/news/local-news/i-team/ohio-sportsbooks-voided-77-million-in-bets-over-13-months-frequently-citing-obvious-errors) (search summary). Academic commentary: [Villanova Sports Law blog, "Rigged Against You" (2025)](https://www.villanova.edu/villanova/law/academics/sportslaw/commentary/mslj_blog/2025/RiggedAgainstYou.html); IMGL proposal for fair resolution: [IMGL Magazine (Apr 2024)](https://imgl.org/publications/imgl-magazine-volume-3-no-1/beating-the-odds-resolving-sportsbook-mistakes-fairly)
- **Operator push for regulatory fixes.** William Hill US has called for regulators to gain power to fix errors. — [CasinosToPlay](https://www.casinostoplay.com/news/william-hill-us-calls-for-regulators-to-gain-power-to-fix-errors/)

### Inferences
- The rule text itself is broad. Asymmetry arises because the operator controls detection and timing; BetMGM's VA void came 8 hours after placement, and voids are typically applied only to winning bets in practice.

### Gaps
- I was unable to retrieve verbatim palpable-error clauses from the DraftKings, FanDuel, BetMGM or bet365 US terms because fetches were blocked. The MGC-hosted house-rule PDFs above are the place to extract exact text.
