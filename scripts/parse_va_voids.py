import re,subprocess,csv,sys,os,glob
D=sys.argv[1];M=['January','February','March','April','May','June','July','August','September','October','November','December']
rows=[]
def num(s): return float(s.replace('$','').replace(',','').replace('(','').replace(')',''))
for f in sorted(glob.glob(D+'/VA_*.pdf')):
    t=subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout
    y,rd=os.path.basename(f)[3:-4].split('_')
    m=re.search(r'Virginia Lottery\s+(\w+) (\d{4}) Sports Betting Report',open(D+'/../../../../research_notes/.x').read() if False else '') 
    g=lambda lab: re.search(lab+r'\s+\(?(\$[\d,\.]+)\)?\s+\(?(\$[\d,\.]+)\)?',t)
    tw=g(r'Total wagers');vd=g(r'Void and Cancelled wagers');wn=g(r'\n\s*(?:Cash )?Winnings');nc=g(r'Noncash Winnings[^\n$]*');ag=g(r'Total, Virginia Adjusted Gross Revenues')
    mm=re.search(r'(?:month of|During the month of)\s+(\w+)',t)
    if 'Annual' in t[:3000] and not mm: continue
    if not (tw and vd): print('skip',f,file=sys.stderr);continue
    rows.append((os.path.basename(f),y,rd,mm.group(1) if mm else '',num(tw.group(1)),num(vd.group(1)),num(wn.group(1)) if wn else '',num(nc.group(1)) if nc else '',num(ag.group(1)) if ag else ''))
w=csv.writer(sys.stdout);w.writerow(['file','pub_year','rd','month_name','total_wagers','void_cancelled_wagers','winnings','noncash_winnings','adjusted_gross_revenue'])
for r in rows: w.writerow(r)
