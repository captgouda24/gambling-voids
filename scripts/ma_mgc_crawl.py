#!/usr/bin/env python3
"""Discover Massachusetts Gaming Commission (MGC) meetings and flag those with
sports-wagering void requests.

Steps (as run on 2026-12-14):
  1. Crawl the "Meeting Notifications & Agendas" listing at
     https://massgaming.com/news-events/article-type/meeting-notifications-agendas/page/N/
     (10 meeting articles per page; pages 1-70 reach back to 2022).
  2. Fetch each 2023-2026 meeting article and collect its wp-content/uploads PDF links
     (Meeting-Notice/Notification-and-Agenda-*.pdf and Meeting-Materials-*.pdf).
  3. Download all OPEN-meeting / adjudicatory agendas and packets to a WORK directory,
     convert with pdftotext -layout, and grep for void-request language
     ("request to void", "void request", "238.35(2)", "Total Liability", "obvious error").
     Minutes of earlier meetings are embedded in later packets, so decisions are taken
     from the minutes ("Date/Time:" header identifies which meeting the minutes cover).
  4. Writes WORK/meeting_index.csv (one row per meeting article, with agenda/packet URLs
     and hit counts).

Usage:  python3 -I scripts/ma_mgc_crawl.py WORK_DIR
Note: massgaming.com is behind Cloudflare; requests with a browser User-Agent were
blocked (403) while plain curl/urllib requests succeeded.
"""
import csv
import os
import re
import subprocess
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

BASE = "https://massgaming.com/news-events/article-type/meeting-notifications-agendas/"
PATTERNS = {
    "request_to_void": re.compile(r"request(s)? to void|void request", re.I),
    "cmr_238_35_2": re.compile(r"238\.35\(2\)"),
    "total_liability": re.compile(r"total liability", re.I),
    "obvious_error": re.compile(r"obvious error", re.I),
}


def get(url, path=None):
    req = urllib.request.Request(url)  # no browser UA: Cloudflare blocks it
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    if path:
        with open(path, "wb") as f:
            f.write(data)
    return data


def pdf_text(pdf):
    txt = pdf[:-4] + ".txt"
    if not os.path.exists(txt):
        subprocess.run(["pdftotext", "-layout", pdf, txt], stderr=subprocess.DEVNULL)
    try:
        return open(txt, errors="replace").read()
    except FileNotFoundError:
        return ""


def main(work, max_pages=70):
    os.makedirs(work, exist_ok=True)
    arts = set()
    for p in range(1, max_pages + 1):
        url = BASE if p == 1 else f"{BASE}page/{p}/"
        html = get(url).decode("utf-8", "replace")
        arts |= set(re.findall(r'https://massgaming.com/news-events/article/[^"]+', html))
    arts = sorted(a for a in arts if re.search(r"202[3-6]", a))

    def links(a):
        html = get(a).decode("utf-8", "replace")
        return a, sorted(set(re.findall(r"https://massgaming.com/wp-content/uploads/[^\"]+\.pdf", html)))

    with ThreadPoolExecutor(8) as ex:
        art_links = list(ex.map(links, arts))

    rows = []
    pdfdir = os.path.join(work, "pdf")
    os.makedirs(pdfdir, exist_ok=True)
    for a, ls in art_links:
        slug = a.rstrip("/").split("/")[-1]
        agendas = [u for u in ls if re.search(r"agenda", u, re.I)]
        packets = [u for u in ls if re.search(r"material", u, re.I)]
        row = {"article": a, "slug": slug, "agenda_urls": " ".join(agendas),
               "packet_urls": " ".join(packets)}
        hits = {k: 0 for k in PATTERNS}
        if re.search(r"open-meeting|adjudicatory", slug):
            for u in agendas + packets:
                local = os.path.join(pdfdir, u.split("/")[-1])
                if not os.path.exists(local):
                    get(u, local)
                t = pdf_text(local)
                for k, rx in PATTERNS.items():
                    hits[k] += len(rx.findall(t))
        row.update(hits)
        rows.append(row)

    with open(os.path.join(work, "meeting_index.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} meeting articles indexed; "
          f"{sum(1 for r in rows if r['request_to_void'])} with void-request language")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "ma_mgc_work")
