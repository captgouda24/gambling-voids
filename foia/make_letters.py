"""Generate public-records request letters for voided/cancelled sports wager data.

Reads foia/agencies.csv (channels) and foia/requester.json (who is asking), writes one
letter per agency to foia/letters/<STATE>.md and a tracker foia/tracker.csv.
Usage: python3 -I foia/make_letters.py
"""
import csv, json, os, re, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
TODAY = datetime.date.today().isoformat()

# State-specific provisions and records the regulator is known to hold.
SPECIFIC = {
    "NJ": ["All requests by sports wagering licensees for Division approval to cancel, void or rescind "
           "accepted wagers under N.J.A.C. 13:69N-1.11(d), and the Division's responses, approvals and denials.",
           "Incident Alerts or other notices filed by licensees regarding wagers accepted after the outcome was "
           "known, trader/feed errors, or incorrectly posted odds.",
           "Records of the Division's July 2024 determination ordering bet365 to pay approximately $519,323 to "
           "199 accounts, and its October 2023 determination regarding DraftKings' request to void 215 wagers."],
    "PA": ["Error reports and requests to cancel wagers submitted under 58 Pa. Code § 1408a.8, and the Board's "
           "or Bureau's approvals and denials."],
    "NV": ["Requests for, and grants or denials of, the Chair's written approval to rescind or void wagers "
           "under Nevada Gaming Commission Regulation 22.115.",
           "Patron dispute decisions under NRS 463.362 involving voided, cancelled or resettled wagers "
           "(including the 2025 William Hill golf wager dispute), with patron identifying information redacted."],
    "MA": ["All void requests submitted under 205 CMR 238.35 and the March 2023 waiver (including the "
           "Commission's void request form recording total stake, total liability and number of patrons), and "
           "the Commission's or Sports Wagering Division's decisions.",
           "Any log or spreadsheet maintained by the Sports Wagering Division tracking void requests or "
           "noncompliance matters involving voided wagers."],
    "OH": ["Requests for, and approvals or denials of, the Executive Director's approval to void wagers under "
           "Ohio Adm.Code 3775-16-04(F), and records of voids made by proprietors for obvious error under "
           "3775-16-04(E).",
           "Records defining or explaining the 'Voided Wagers' column in the Commission's monthly sports gaming "
           "revenue reports, and any breakdown of voided wagers by reason (e.g., event cancelled, participant did "
           "not play, obvious error, integrity) by proprietor and month.",
           "Records of any operator voids the Commission has overturned or reversed."],
    "IL": ["The monthly summaries of cancelled, voided and refunded wagers that master sports wagering "
           "licensees file with the Board under 86 Ill. Adm. Code 1900, and notices of voids made under "
           "Section 1900.1170(k).",
           "Requests filed under Sections 1900.1170(d) and (j), and resulting orders, including any not "
           "posted on the Board's website."],
    "MO": ["Monthly or periodic reports of cancelled, voided and refunded sports wagers filed by licensees "
           "under the Commission's sports wagering rules, and any requests to void wagers and decisions."],
    "NY": ["Requests by mobile sports wagering licensees for Commission approval to void or cancel wagers for "
           "obvious error, and the Commission's approvals or denials."],
    "CT": ["Requests by sports wagering licensees to void or cancel wagers, including DraftKings' October 2023 "
           "request concerning approximately 81 wagers on the Lakers-Nuggets game, and the Department's decisions."],
    "ME": ["The supporting monthly reports filed by each operator showing voided or cancelled wagers, "
           "including any reason codes."],
}

CORE = [
    "Any request, petition, notice or application by a sports wagering operator or licensee to void, cancel, "
    "rescind, or resettle accepted sports wagers, and the agency's resulting decision, order, approval, denial "
    "or correspondence.",
    "Any log, spreadsheet, database extract or summary maintained by the agency that tracks such voids or "
    "requests (for example: date, operator, event, number of wagers, amount wagered, potential payout, reason, "
    "outcome).",
    "Any periodic report filed by operators that states the number or dollar amount of voided or cancelled "
    "wagers, by operator and month, with any breakdown by reason.",
    "Patron complaints or disputes concerning voided, cancelled or resettled sports wagers, and their "
    "disposition. A log or summary is acceptable in place of individual files, and patron names and account "
    "identifiers may be redacted.",
    "Notices of violation, consent agreements, settlements, fines or other disciplinary actions involving the "
    "voiding, cancellation or resettlement of sports wagers, or the acceptance of wagers at erroneous odds.",
    "Incident reports by operators concerning pricing or odds errors ('obvious error' or 'palpable error'), "
    "data-feed errors, or wagers accepted after the outcome of an event was known.",
]

LETTER = """Subject: {subject_tag}: voided and cancelled sports wagers

To the Records Access Officer, {agency}:

Under {statute_full}, I request copies of the following records for the period from {start} (or the start of legal \
sports wagering in {state_name}, if later) to the date this request is processed:

{items}

To keep this request narrow and avoid confidential operator information, I am happy to receive aggregate or \
de-identified data in place of underlying files, and I consent to the redaction of patron names, account numbers \
and other personal information. Where a record is partly exempt, please release the non-exempt portions and \
cite the exemption for anything withheld. Records the agency itself generated (decisions, orders, logs, \
summaries) are my highest priority.

Please provide records electronically, by email or download link, in their native format where possible \
(spreadsheets as .xlsx or .csv rather than PDF).

{fee_sentence} This request is for {purpose} and is not for commercial use.

If you have questions or would like to narrow the request, please contact me at {email}. Thank you.

{name}
{affiliation}
{email}
"""

STATE_NAMES = {"NJ": "New Jersey", "PA": "Pennsylvania", "NV": "Nevada", "MA": "Massachusetts", "OH": "Ohio",
               "IL": "Illinois", "MO": "Missouri", "NY": "New York", "CT": "Connecticut", "MI": "Michigan",
               "CO": "Colorado", "IN": "Indiana", "ME": "Maine", "AZ": "Arizona", "MD": "Maryland",
               "TN": "Tennessee", "IA": "Iowa", "KS": "Kansas", "NC": "North Carolina", "VA": "Virginia",
               "KY": "Kentucky", "LA": "Louisiana"}


def main():
    req = json.load(open(os.path.join(HERE, "requester.json")))
    agencies = list(csv.DictReader(open(os.path.join(HERE, "agencies.csv"))))
    os.makedirs(os.path.join(HERE, "letters"), exist_ok=True)
    tracker = []
    for a in agencies:
        st = a["state"].strip().upper()[:2]
        items = CORE + SPECIFIC.get(st, [])
        stat = re.sub(r"\bss\.(?=\d)", "§§ ", a["statute"].replace("NC Public", "North Carolina Public"))
        stat = re.sub(r"\bs\.(?=\d)", "§ ", stat)
        full = re.split(r";| \(as amended", stat)[0].strip() or "the state public records law"
        if not full.lower().startswith("the "):
            full = "the " + full
        short = full[4:].split(",")[0]
        tag = re.search(r"\(([A-Z]{3,5})\)", short)
        subject_tag = f"{tag.group(1)} request" if tag else f"{re.sub(r' \(.*?\)', '', short)} request"
        body = LETTER.format(statute_full=full, subject_tag=subject_tag, agency=a["agency"],
            start=req.get("start_date", "January 1, 2018"), state_name=STATE_NAMES.get(st, st),
            items="\n".join(f"{i}. {t}" for i, t in enumerate(items, 1)),
            fee_sentence=(f"I request a waiver of fees because the records will be used for {req['fee_waiver_basis']}. "
                          "If fees are not waived, please contact me with an estimate before incurring any costs."),
            purpose=req["purpose"], email=req["email"], name=req["name"], affiliation=req.get("affiliation", ""))
        body = body.replace("\n\n\n", "\n\n").replace(req["name"] + "\n\n", req["name"] + "\n")
        path = os.path.join(HERE, "letters", f"{st}.md")
        open(path, "w").write(body)
        tracker.append({"state": st, "agency": a["agency"], "method": a["method"], "email": a["email"],
                        "portal_url": a["portal_url"], "eligibility": a["eligibility"], "deadline": a["deadline"],
                        "letter": f"foia/letters/{st}.md", "status": "drafted", "drafted": TODAY,
                        "sent": "", "reference_no": "", "due": "", "last_update": TODAY, "records_received": "",
                        "notes": ""})
    out = os.path.join(HERE, "tracker.csv")
    if os.path.exists(out):  # keep statuses already recorded
        old = {r["state"]: r for r in csv.DictReader(open(out))}
        tracker = [old.get(r["state"], r) | {"letter": r["letter"]} for r in tracker]
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(tracker[0].keys()))
        w.writeheader(); w.writerows(tracker)
    print(f"{len(tracker)} letters written")


if __name__ == "__main__":
    main()
