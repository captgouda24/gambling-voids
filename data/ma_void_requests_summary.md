# Massachusetts Gaming Commission: operator requests to void sports wagers, Mar 2023 – Dec 2026

Files:
- `data/ma_void_requests.csv`: one row per matter (9 rows).
- `data/ma_mgc_meetings_searched.csv`: coverage log, one row per meeting.
- `data/raw/ma_mgc_packets/`: the source packets (16 PDFs).
- `scripts/ma_mgc_crawl.py`: discovery.
- `scripts/ma_mgc_extract_voids.py`: builds the CSV. It looks up page numbers and checks that every number in the CSV appears on the cited packet page.

Compiled 2026-12-14.

## What is counted

- **7 formal void requests under 205 CMR 238.35(2)** (`record_type = void_request_238.35(2)`). These are 2023-09-21 through 2026-12-03.
- **2 related IEB noncompliance matters** (`noncompliance_operator_voided`). In each, the operator voided or refunded wagers on an unapproved event without filing a void request. They are excluded from every statistic below.

There are fewer formal requests than one might expect, for two reasons:
- Nondiscretionary voids under 238.35(1), such as cancelled or postponed events and non-participants, need no Commission approval.
- No other agenda item or minutes entry from March 2023 to December 2026 mentions a void request.

## Formal void requests (n = 7)

| Meeting | Operator | Reason | Wagers | Patrons | Stake $ | Liability $ | Liab/Stake | Decision (vote) |
|---|---|---|---|---|---|---|---|---|
| 2023-09-21 | Penn Sports Interactive (Barstool) | late/past-post: NFL props open 90 min after outcomes known | 257 | 59 | 47,759.94 | – | – | approved (5-0) |
| 2023-11-30 | DraftKings | pricing/feed error: Sportcast 1Q lines shown as full-game | 178 | 138 | 4,182.36 | 575,436.82 | 137.6 | approved with conditions, 3x cash stake to all (3-2) |
| 2024-08-01 | DraftKings | fictitious F1 participant "Guanya Zhou" | 13 | 9 | 15.76 | 246,439.00 | 15,637 | approved (4-0) |
| 2024-12-05 | DraftKings | fake events: two WNCAA volleyball matches | 19 | 6 | 1,269.34 | 756.92 | 0.6 | approved (5-0) |
| 2025-04-10 | DraftKings | deceased account holder (NBA futures) | 9 | 1 | 106,100.00 | 384,730.00 | 3.6 | approved (5-0) |
| 2025-12-18 | DraftKings | technical: correlated-parlay control bypass (Lukes ALCS hits) | 27 | 1 | 12,950.00 | 934,147.87 | 72.1 | **denied (5-0)** |
| 2026-12-03 | Fanatics | fake event: fraudulently listed cricket match | 6 | 4 | 125.71 | 30.16 | 0.24 | pending: staff recommends approval; minutes not yet published |

Totals across the 7 requests:
- 509 wagers.
- $172,403.11 staked.
- $2,141,540.77 total liability. Six requests reported liability; PSI's did not.
- Excluding the deceased-account request, the six error-type requests total 500 wagers, $66,303.11 stake and $1,756,810.77 liability.

By operator:

| Operator | Requests | Wagers | Stake $ | Liability $ | Outcome |
|---|---|---|---|---|---|
| DraftKings | 5 | 246 | 124,517.46 | 2,141,510.61 | 4 approved (1 with conditions), 1 denied |
| Penn Sports Interactive | 1 | 257 | 47,759.94 | – | 1 approved |
| Fanatics | 1 | 6 | 125.71 | 30.16 | 1 pending |

By reason:

| Reason | Requests | Stake $ | Liability $ |
|---|---|---|---|
| Event not approved / fake event (including the fictitious participant) | 3 | 1,410.81 | 247,226.08 |
| Pricing/feed error | 1 | 4,182.36 | 575,436.82 |
| Late/past-post | 1 | 47,759.94 | – |
| Technical | 1 | 12,950.00 | 934,147.87 |
| Account/deceased | 1 | 106,100.00 | 384,730.00 |

## Decisions

Of the 6 decided requests:
- **5 were approved (83%)**:
  - 4 outright: PSI, DraftKings F1, DraftKings volleyball, DraftKings deceased account.
  - 1 with conditions: DraftKings Lakers–Nuggets. A motion to deny first failed 2-3. The void then passed 3-2 on condition that DraftKings pay every affected patron 3x their cash stake, about $12.5K versus $575K liability.
- **1 was denied**: DraftKings' Dec 2025 ALCS parlays, 5-0. DraftKings had asked only to void the lesser correlated legs, which would have paid $95,742.53 instead of $934K.
- **1 is pending**: Fanatics, Dec 3, 2026.

The pattern by size:
- Every approval where liability far exceeded stake was either tiny in dollars or conditioned on compensation: the F1 bets were $15.76 staked and would have lost anyway; Lakers–Nuggets required 3x stake.
- The only large-liability request caused by the operator's own internal control failure was denied.
- Requests about non-existent events or participants, where stakes are refunded and no one is denied a real win, were approved without dissent.

**Liability-to-stake ratios** (requests with both figures):
- Median 37.9x (midpoint of 3.6x and 72.1x; six requests).
- Range 0.24x to 15,637x.
- The palpable-error cases are extreme: 138x (feed error), 72x (correlated parlays) and 15,637x (fictitious-driver doubles at 151–501 odds).

"Total Liability" is the operator's own figure on the MGC form. Its meaning varies: Fanatics reported payouts already made ($30.16), and DraftKings' volleyball figure is below the stake. It is not a uniform measure of potential payout. `potential_payout_usd` is left blank because no packet states a separate potential-payout figure.

## Related noncompliance matters (not void requests)

Both were heard 2025-01-09; the minutes are in the 2.6.25 packet.

- **PSI.** It took 249 wagers ($2,752) on 27 non-D1 college basketball games, Nov 6–9, 2023. It "functionally treated all impacted wagers as if they were voided": losers were refunded and winners kept their winnings. It was fined $10,000 on a 4-1 vote.
- **Fanatics.** It took 83 wagers ($3,325.88) on the unapproved BC vs. Michigan State game, Sept 15–20, 2024. It voided them, including settled losing parlays but not cashed-out bets. The matter was referred back to the IEB.
- Other IEB matters about unauthorized events (boxing, Heisman, collegiate props, etc.) appear on agendas. I did not code them because the packets reviewed do not describe them as voids.

## Coverage and method

- **Meetings found.** I crawled the massgaming.com "Meeting Notifications & Agendas" listing (pages 1–70) and found 397 meeting articles dated Mar 2023 – Dec 2026.
- **Meetings searched.** Of the 168 Commission open meetings and adjudicatory hearings, I downloaded and text-searched every linked agenda (254 PDFs) and packet (157 PDFs) for "request to void", "void request", "238.35(2)", "Total Liability" and "obvious error". Hits were then read manually.
- **Agendas checked.** Every meeting agenda with a void item was found: 9/21/23, 11/16/23, 11/30/23, 8/1/24, 12/5/24, 4/10/25, 12/18/25 and 12/3/26, plus 10/10/24, which was a review of the form only.
- **Decisions.** Each decision was taken from the approved minutes, which are printed in later packets.

Known gaps and caveats:
- **Missing packets.** About 38 searched meetings have an agenda but no linked packet. None of those agendas mentions voids, so a missed request would have had to be unlisted on the agenda.
- **Committee meetings.** Subcommittee and advisory-committee meetings (GPAC, LCMAC, etc.) were indexed but not text-searched.
- **Fanatics decision unknown.** The Dec 3, 2026 minutes were not yet posted.
- **Site access.** massgaming.com blocks browser User-Agents (Cloudflare 403); plain requests work. The WordPress media REST endpoint returns only part of the library, so the meeting-article pages were used as the index.
- **Inconsistent figures in the sources**, recorded in `notes`:
  - Lakers–Nuggets patrons: 137 vs 138.
  - ALCS stake: $12,950 (form) vs $12,590 (minutes). ALCS liability: $934,147.87 vs $934,147.83.
  - F1 dates are misstated in the minutes.
  - The minutes header for the Nov 30, 2023 meeting reads "November 20, 2023".
- **Correction to earlier notes.** The Fanatics fake cricket match (Malaysia v. Indonesia) is a Nov 2026 request heard Dec 3, 2026, not January 2024 as `us_state_regulation.md` says.
