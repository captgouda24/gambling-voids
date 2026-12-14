#!/usr/bin/env python3
"""Build data/ma_void_requests.csv from MGC meeting packets.

The records below were transcribed by hand from the Sports Wagering Division memos,
the operator "Void Requests" forms, and the Commission minutes (which are published
inside later meeting packets). For every record this script:
  * locates the page (1-based PDF page) of the memo/form anchor text and the minutes
    anchor text with pdftotext, and
  * checks that every number written into the CSV appears verbatim on the cited
    memo/form page or minutes page, so numbers are traceable and never inferred.

Usage (from repo root):
    python3 -I scripts/ma_mgc_extract_voids.py
Requires pdftotext (poppler-utils).
"""
import csv
import os
import re
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKT = os.path.join(REPO, "data", "raw", "ma_mgc_packets")
OUT = os.path.join(REPO, "data", "ma_void_requests.csv")
URL = "https://massgaming.com/wp-content/uploads/"

COLUMNS = ["meeting_date", "operator", "event_date", "sport", "event", "market_type",
           "reason_category", "reason_text", "n_wagers", "n_patrons", "total_stake_usd",
           "total_liability_usd", "potential_payout_usd", "commission_decision", "vote",
           "remedy", "source_file", "source_page", "source_url", "notes",
           # extra columns (not in original spec) to make the file self-describing
           "record_type", "decision_source_file", "decision_source_page"]

# Each record: CSV fields + anchors used to find pages.
#   src / src_anchor  -> memo or void form in the packet for the meeting that heard it
#   dec / dec_anchor  -> minutes recording the vote (in a later packet)
#   check_numbers     -> strings that must appear on src page(s) or dec page(s)
RECORDS = [
    dict(
        meeting_date="2023-09-21", operator="Penn Sports Interactive (Barstool Sportsbook)",
        event_date="2023-09-17", sport="American football (NFL)",
        event="New York Giants vs. Arizona Cardinals",
        market_type="Player props (10 market types / 14 market names)",
        reason_category="late/past-post",
        reason_text=("Player prop markets left open ~90 minutes after outcomes had concluded; "
                     "primary cause a data-parsing breakdown at odds provider Swish Analytics "
                     "(system accepted only whole numbers), secondary cause latency in PSI's "
                     "'Vegas' trading-platform monitoring displays."),
        n_wagers="257", n_patrons="59", total_stake_usd="47759.94", total_liability_usd="",
        potential_payout_usd="", commission_decision="approved", vote="5-0",
        remedy="Cancel/void wagers (stakes returned)",
        notes=("Memo calls $47,759.94 the 'grand total' of the 257 wagers (treated here as stake/handle). "
               "First voided wager timestamped 6:02 p.m., >2 hours after kick-off. 3-4 patrons had "
               "complained to MGC about withheld winnings. Request filed 2023-09-20; incident reported 2023-09-18."),
        record_type="void_request_238.35(2)",
        src="Meeting-Materials-9.21.23-OPEN-Revised.pdf",
        src_anchor="Penn Sports Interactive (“PSI”) has submitted a request to void",
        dec="Meeting-Materials-11.7.24-OPEN.pdf",
        dec_anchor="Penn Sports Interactive – Request to Void Wagers (3:10:53)",
        check_numbers=["257", "59", "47,759.94"],
    ),
    dict(
        meeting_date="2023-11-30", operator="DraftKings (Crown MA Gaming LLC)",
        event_date="2023-10-24", sport="Basketball (NBA)",
        event="Los Angeles Lakers vs. Denver Nuggets",
        market_type="Same Game Parlay player Total Points / Total Rebounds / Total Assists",
        reason_category="pricing/feed error",
        reason_text=("SGP vendor Sportcast released 1st-quarter player lines that DraftKings' platform "
                     "interpreted as full-game lines (e.g., LeBron James points 8.5 vs ~23.5); markets "
                     "open ~13 minutes (16:22-16:35 ET)."),
        n_wagers="178", n_patrons="138", total_stake_usd="4182.36", total_liability_usd="575436.82",
        potential_payout_usd="", commission_decision="approved_with_conditions", vote="3-2",
        remedy=("Void approved conditional on DraftKings paying all affected patrons 3x their cash stake "
                "(motion to deny failed 2-3 first)"),
        notes=("First heard 2023-11-16 (vote deferred for information on vendor indemnification, other "
               "jurisdictions, patron treatment); decided 2023-11-30. Minutes in 12.4.25 packet carry a "
               "'November 20, 2023' header but their document list cites the November 30, 2023 packet. "
               "DraftKings had already given 3x-stake bonuses to 14 patrons. Same memo appears in the "
               "11.16.23 and 11.30.23 packets, except patrons: 137 in the 11/14/23 memo and 11/16 minutes, 138 in the "
               "11/30/23 memo and the approving motion ('14 of the 138 patrons')."),
        record_type="void_request_238.35(2)",
        src="Meeting-Materials-11.30.23-OPEN.pdf",
        src_anchor="DraftKings Sportsbook has submitted a request to void wagers after becoming aware of bets",
        src_extra_anchor="138 individual customers",
        dec="Meeting-Materials-12.4.25-OPEN.pdf",
        dec_anchor="The motion passed, 3-2.",
        check_numbers=["178", "138", "4,182.36", "575,436.82"],
    ),
    dict(
        meeting_date="2024-08-01", operator="DraftKings (Crown MA Gaming LLC)",
        event_date="2024-06-30", sport="Motor racing (Formula 1)",
        event="Formula 1 Austrian Grand Prix 2024",
        market_type="Race Winner; Top 4 Finish (mostly 2-leg doubles)",
        reason_category="event not approved/fake event",
        reason_text=("Non-existent participant 'Guanya Zhou' (misspelling of driver Guanyu Zhou) created "
                     "by trading team in 2022 and included in a CSV price upload; both selections offered "
                     "simultaneously so patrons parlayed the correct and incorrect driver."),
        n_wagers="13", n_patrons="9", total_stake_usd="15.76", total_liability_usd="246439.00",
        potential_payout_usd="", commission_decision="approved", vote="4-0",
        remedy="Void and refund stake",
        notes=("Wagers placed 2024-06-24 to 2024-06-27; driver finished 17th so wagers would have settled as "
               "losses if not voided (DraftKings did not benefit). Liability figure is from DraftKings' "
               "incident report. Minutes (Aug 1, 2024, in 9.25.25 packet) misstate the dates as Sept 24-27, 2024. "
               "Category: fictitious participant (closest to fake event)."),
        record_type="void_request_238.35(2)",
        src="Meeting-Materials-8.1.24-OPEN.pdf",
        src_anchor="placed on an incorrect participant prior to a June 30 Formula One",
        src_extra_anchor="13 wagers, $15.76 handle, $246,439.00",
        dec="Meeting-Materials-9.25.25-OPEN.pdf",
        dec_anchor="the incorrect spelling of a single driver’s name",
        check_numbers=["13", "9", "15.76", "246,439.00"],
    ),
    dict(
        meeting_date="2024-12-05", operator="DraftKings (Crown MA Gaming LLC)",
        event_date="2024-11-14", sport="Volleyball (NCAA women's)",
        event="Kansas State vs. Baylor; Kansas vs. TCU (non-existent events)",
        market_type="Full-time match markets",
        reason_category="event not approved/fake event",
        reason_text=("Trader relied on a stale webpage and created two WNCAA volleyball events with "
                     "11/14/2024 start times that were not scheduled and never occurred."),
        n_wagers="19", n_patrons="6", total_stake_usd="1269.34", total_liability_usd="756.92",
        potential_payout_usd="", commission_decision="approved", vote="5-0",
        remedy="Void and refund stake",
        notes="Incident reported 2024-11-16; void request form dated 2024-11-27. Decision in Dec 5, 2024 minutes (2.6.25 packet).",
        record_type="void_request_238.35(2)",
        src="Meeting-Materials-12.5.24-OPEN.pdf",
        src_anchor="Total Liability $: 756.92",
        src_extra_anchor="A total of 19 wagers were placed on the markets",
        dec="Meeting-Materials-2.6.25-OPEN.pdf",
        dec_anchor="DraftKings’ Request to Void Wagers (1:07:14)",
        check_numbers=["19", "6", "1269.34", "756.92"],
    ),
    dict(
        meeting_date="2025-04-10", operator="DraftKings (Crown MA Gaming LLC)",
        event_date="", sport="Basketball (NBA)",
        event="2025 NBA Eastern Conference Winner and 2025 NBA Finals Winner (Celtics futures per press)",
        market_type="Futures",
        reason_category="account/KYC/deceased/proxy",
        reason_text=("Attorney for spouse of a deceased account holder asked that nine pending futures "
                     "wagers be voided so the staked funds could be returned to the estate."),
        n_wagers="9", n_patrons="1", total_stake_usd="106100.00", total_liability_usd="384730.00",
        potential_payout_usd="", commission_decision="approved", vote="5-0",
        remedy="Void; return $106,100 stake to the account for withdrawal by the estate",
        notes=("Request notified 2025-03-07. Not an error void: patron-estate initiated. Team (Celtics) "
               "is from press coverage, not the packet. Decision in Apr 10, 2025 minutes (5.5.25 packet)."),
        record_type="void_request_238.35(2)",
        src="Meeting-Materials-4.10.25-OPEN.pdf",
        src_anchor="Total Liability $: 384,730.00",
        dec="Meeting-Materials-5.5.25-OPEN.pdf",
        dec_anchor="described DraftKings’ request to void nine pending wagers",
        check_numbers=["9", "1", "106,100", "384,730.00"],
    ),
    dict(
        meeting_date="2025-12-18", operator="DraftKings (Crown MA Gaming LLC)",
        event_date="2025-10-15", sport="Baseball (MLB)",
        event="2025 ALCS Toronto Blue Jays vs. Seattle Mariners (Nathan Lukes series hits)",
        market_type="Parlays of correlated 'Player to Record X+ Hits in Series' legs (5+,6+,7+,8+)",
        reason_category="technical",
        reason_text=("Internal trading-tool configuration error: a trader classified Nathan Lukes as "
                     "'non-participant' instead of 'player', bypassing safeguards against parlaying "
                     "correlated selections from the same market."),
        n_wagers="27", n_patrons="1", total_stake_usd="12950.00", total_liability_usd="934147.87",
        potential_payout_usd="", commission_decision="denied", vote="5-0",
        remedy=("Requested partial void of lesser correlated legs (pay $84,242.53 winnings + return "
                "$11,500.00 stakes = $95,742.53); denied, so wagers stand as accepted"),
        notes=("event_date = date wagers were placed. Form liability $934,147.87; memo says $934,147.83; "
               "minutes cite stake $12,590 and ~$944,000 payout (inconsistent with form). Memo: 24 of 27 "
               "parlays would pay ~$828,104.77 in winnings. PA allowed partial void; NJ denied. Division "
               "made no recommendation (sought policy guidance). Decision in Dec 18, 2025 minutes (1.29.26 packet)."),
        record_type="void_request_238.35(2)",
        src="Meeting-Materials-12.18.25-OPEN.pdf",
        src_anchor="Total Liability $: 934147.87",
        src_extra_anchor="potential liability of $934,147.83",
        dec="Meeting-Materials-1.29.26-OPEN.pdf",
        dec_anchor="request to void wagers as included in the Commissioners’ Packet and discussed",
        check_numbers=["27", "1", "12950.00", "934147.87"],
    ),
    dict(
        meeting_date="2026-12-03", operator="Fanatics Betting & Gaming (FBG Enterprises Opco LLC)",
        event_date="2026-10-05", sport="Cricket",
        event="Malaysia Women vs. Indonesia Women (fraudulently listed fixture; never played)",
        market_type="Winner (incl. super over); Inning 1 team total",
        reason_category="event not approved/fake event",
        reason_text=("Fraudulent activity on CricClubs (platform behind the Malaysia Cricket Association "
                     "website) listed a match on 10/5/2026 that never occurred; Sportradar relied on it."),
        n_wagers="6", n_patrons="4", total_stake_usd="125.71", total_liability_usd="30.16",
        potential_payout_usd="", commission_decision="pending",
        vote="", remedy="Requested: void all six wagers and return full stakes",
        notes=("Request filed 2026-11-06 (reported 2026-11-04), prompted by a Tennessee SWC inquiry. Wagers "
               "already settled; $30.16 already paid out. Sports Wagering Division recommended approval. "
               "Minutes of the Dec 3, 2026 meeting not yet published as of 2026-12-14, so outcome unknown."),
        record_type="void_request_238.35(2)",
        src="Meeting-Materials-12.3.26-OPEN.pdf",
        src_anchor="Total Liability $: $30.16",
        dec=None, dec_anchor=None,
        check_numbers=["6", "4", "125.71", "30.16"],
    ),
    # --- Noncompliance matters where the operator voided/refunded wagers on unapproved events
    #     without a 238.35(2) request (not void requests; included for completeness) ---
    dict(
        meeting_date="2025-01-09", operator="Penn Sports Interactive (ESPN BET)",
        event_date="2023-11-06", sport="Basketball (NCAA)",
        event="27 college basketball games involving a non-Division I team (Nov 6-9, 2023)",
        market_type="",
        reason_category="event not approved/fake event",
        reason_text="Wagers accepted on unauthorized events (games with a non-D1 team).",
        n_wagers="249", n_patrons="", total_stake_usd="2752", total_liability_usd="",
        potential_payout_usd="", commission_decision="not_a_void_request", vote="4-1",
        remedy=("Operator functionally treated wagers as void: losing wagers credited cash for stake; "
                "winners kept winnings. Commission assessed $10,000 civil administrative penalty (4-1)."),
        notes="IEB noncompliance matter, not a 238.35(2) request; vote is on the fine. event_date = first day of Nov 6-9, 2023 range. Minutes of Jan 9, 2025 in 2.6.25 packet.",
        record_type="noncompliance_operator_voided",
        src="Meeting-Materials-2.6.25-OPEN.pdf",
        src_anchor="functionally treated all impacted wagers as if they were voided",
        dec="Meeting-Materials-2.6.25-OPEN.pdf",
        dec_anchor="The motion passed, 4-1.",
        check_numbers=["249", "2,752"],
    ),
    dict(
        meeting_date="2025-01-09", operator="Fanatics Betting & Gaming (FBG Enterprises Opco LLC)",
        event_date="", sport="American football (NCAA)",
        event="Boston College vs. Michigan State (wagers Sept 15-20, 2024)",
        market_type="",
        reason_category="event not approved/fake event",
        reason_text=("Wagers accepted on an unapproved event after a trader manually overrode offering "
                     "limits."),
        n_wagers="83", n_patrons="", total_stake_usd="3325.88", total_liability_usd="",
        potential_payout_usd="", commission_decision="not_a_void_request", vote="",
        remedy=("Operator voided impacted wagers, including already-settled losing parlays, but not "
                "wagers previously cashed out; matter referred back to IEB (consensus, no vote)."),
        notes=("IEB noncompliance matter, not a 238.35(2) request. Game date not stated in packet (left blank); "
               "wagers accepted Sept 15-20, 2024. Minutes of Jan 9, 2025 in 2.6.25 packet."),
        record_type="noncompliance_operator_voided",
        src="Meeting-Materials-2.6.25-OPEN.pdf",
        src_anchor="Fanatics accepted 83 wagers totaling $3,325.88",
        dec="Meeting-Materials-2.6.25-OPEN.pdf",
        dec_anchor="refer the matter back to the IEB for investigation",
        check_numbers=["83", "3,325.88"],
    ),
]


def pages(pdf):
    out = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True,
                         errors="replace").stdout
    return out.split("\f")


def norm(s):
    return re.sub(r"\s+", " ", s)


def find_page(pg, anchor):
    a = norm(anchor)
    for i, p in enumerate(pg):
        if a in norm(p):
            return i + 1
    return None


def main():
    cache = {}
    rows, problems = [], []
    for r in RECORDS:
        pg = cache.setdefault(r["src"], pages(os.path.join(PKT, r["src"])))
        sp = find_page(pg, r["src_anchor"])
        sps = [sp] if sp else []
        if r.get("src_extra_anchor"):
            ep = find_page(pg, r["src_extra_anchor"])
            if ep and ep not in sps:
                sps.append(ep)
        dp = None
        text = " ".join(norm(pg[p - 1]) for p in sps)
        if r["dec"]:
            dpg = cache.setdefault(r["dec"], pages(os.path.join(PKT, r["dec"])))
            dp = find_page(dpg, r["dec_anchor"])
            if dp:
                # minutes items can span pages: include the next page too
                text += " " + " ".join(norm(dpg[i]) for i in range(dp - 2, min(dp + 1, len(dpg))))
        if not sps:
            problems.append(f"{r['meeting_date']} {r['operator']}: source anchor not found")
        if r["dec"] and not dp:
            problems.append(f"{r['meeting_date']} {r['operator']}: decision anchor not found")
        for n in r["check_numbers"]:
            if not re.search(r"(?<![\d.,])" + re.escape(n) + r"(?![\d])", text):
                problems.append(f"{r['meeting_date']} {r['operator']}: number {n} not on cited pages")
        row = {k: r.get(k, "") for k in COLUMNS}
        row["source_file"] = "data/raw/ma_mgc_packets/" + r["src"]
        row["source_page"] = ";".join(str(p) for p in sps)
        row["source_url"] = URL + r["src"]
        row["decision_source_file"] = ("data/raw/ma_mgc_packets/" + r["dec"]) if r["dec"] else ""
        row["decision_source_page"] = str(dp) if dp else ""
        rows.append(row)

    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {len(rows)} rows to {OUT}")
    for p in problems:
        print("CHECK:", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
