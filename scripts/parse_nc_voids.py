import re,subprocess,csv,sys,os
d=sys.argv[1]
files={'NCSLC-Sports-Betting-Revenue-Report-June-2024.pdf':(2024,'https://ncgaming.gov/wp-content/uploads/2026/04/NCSLC-Sports-Betting-Revenue-Report-June-2024.pdf'),
'NCSLC-Sports-Betting-Revenue-Report-June-2025.pdf':(2025,'https://ncgaming.gov/wp-content/uploads/2026/04/NCSLC-Sports-Betting-Revenue-Report-June-2025.pdf'),
'NCSLC-Monthly-Revenue-Report-June-2026.pdf':(2026,'https://ncgaming.gov/wp-content/uploads/2026/07/NCSLC-Monthly-Revenue-Report-June-2026.pdf'),
'NCSLC-Sports-Betting-Revenue-Report-October-2026.pdf':(2027,'https://ncgaming.gov/wp-content/uploads/2026/12/NCSLC-Sports-Betting-Revenue-Report-October-2026.pdf')}
M=['January','February','March','April','May','June','July','August','September','October','November','December']
rows=[]
for f,(fy,url) in files.items():
    t=subprocess.run(['pdftotext','-layout',os.path.join(d,f),'-'],capture_output=True,text=True).stdout
    res={}
    for m in re.finditer(r'A resettlement in the amount of \$([\d,]+) was applied by an operator for (\w+) (\d{4})',t):
        res[(m.group(2),int(m.group(3)))]=int(m.group(1).replace(',',''))
    for line in t.splitlines():
        mm=re.match(r'\s*([A-Za-z]+)\d?\s+((?:\$[\d,]+\s*){7})$',line)
        if not mm or mm.group(1).upper()=='TOTAL': continue
        mon=mm.group(1); vals=[int(x.replace(',','')) for x in re.findall(r'\$([\d,]+)',mm.group(2))]
        mi=M.index(mon)+1; yr=fy-1 if mi>=7 else fy
        paid,promo,tot,void,win,ggr,tax=vals
        rows.append(dict(state='NC',month=f'{yr}-{mi:02d}',paid_handle=paid,promo_handle=promo,total_handle=tot,cancelled_void_wagers=void,winnings_paid=win,gross_wagering_revenue=ggr,est_tax=tax,resettlement_amount=res.get((mon,yr),0),void_share_of_total_handle=round(void/tot,5),void_to_ggr=round(void/ggr,4) if ggr else '',source_file=f,source_url=url))
rows.sort(key=lambda r:r['month'])
w=csv.DictWriter(sys.stdout,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
