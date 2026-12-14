"""Parse Ohio Casino Control Commission sports gaming revenue reports (pdftotext -layout output)
into a tidy operator-month CSV of gross receipts, winnings paid, voided wagers, promo, revenue.
Usage: python3 -I scripts/ohio_voids_to_csv.py out.csv file1.txt file2.txt ..."""
import re, sys, csv
MONTHS = {m: i for i, m in enumerate(['JANUARY','FEBRUARY','MARCH','APRIL','MAY','JUNE','JULY',
          'AUGUST','SEPTEMBER','OCTOBER','NOVEMBER','DECEMBER'], 1)}
def num(s):
    s = s.strip()
    if s in ('-', ''): return 0
    neg = s.startswith('(')
    v = int(s.strip('()').replace(',', ''))
    return -v if neg else v
rows = []; seen = set()
for fn in sys.argv[2:]:
    month = None; section = None
    for l in open(fn):
        m = re.search(r'([A-Z]+) (\d{4}) OHIO SPORTS GAMING REVENUE', l)
        if m and m.group(1) in MONTHS:
            month = f"{m.group(2)}-{MONTHS[m.group(1)]:02d}"; section = None; continue
        if 'TYPE A' in l and 'ONLINE' in l: section = 'online'; continue
        if 'TYPE A' in l or 'TYPE B' in l or 'TYPE C' in l:
            section = 'retail_' + re.search(r'TYPE ([ABC])', l).group(1); continue
        if not month or not section: continue
        m = re.match(r'^(\S.*?)\s{3,}((?:\(?[\d,]+\)?|-)(?:\s+(?:\(?[\d,]+\)?|-)){5})\s*$', l.rstrip())
        if not m: continue
        name = m.group(1).strip()
        if name.startswith(('Subtotal', 'Total', 'Statewide')): continue
        vals = [num(x) for x in m.group(2).split()]
        key = (month, section, name)
        if key in seen: continue
        seen.add(key)
        rows.append([month, section, name] + vals + [fn.rsplit('/', 1)[-1]])
with open(sys.argv[1], 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['month','channel','proprietor_operator','gross_receipts','winnings_paid','voided_wagers',
                'promotional','revenue','taxable_revenue','source_text'])
    w.writerows(sorted(rows))
print(len(rows), 'rows;', len({r[0] for r in rows}), 'months')
