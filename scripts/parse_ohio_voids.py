import re,sys,collections
for fn in sys.argv[1:]:
    t=open(fn).read().splitlines()
    month=None; tot=[0,0]; ops=collections.defaultdict(lambda:[0,0]); months=[]
    section=None
    for l in t:
        m=re.search(r'([A-Z]+ \d{4}) OHIO SPORTS GAMING REVENUE',l)
        if m: month=m.group(1); months.append(month)
        if 'TYPE A' in l: section='A'
        if 'TYPE B' in l: section='B'
        if l.startswith('Total Online and Retail'):
            n=[int(x.replace(',','')) for x in re.findall(r'\(?[\d,]+\)?',l) if x[0]!='(']
            tot[0]+=n[0]; tot[1]+=n[2]
        m=re.match(r'^(\S.*?)\s{3,}([\d,]+|-)\s+([\d,]+|-)\s+([\d,]+|-)\s',l)
        if m and section=='A' and not l.startswith(('Subtotal','Total','Statewide')):
            f=lambda s:0 if s=='-' else int(s.replace(',',''))
            name=m.group(1).strip()
            ops[name][0]+=f(m.group(2)); ops[name][1]+=f(m.group(4))
    print('==',fn.split('/')[-1],'months:',months[0] if months else None,'..',months[-1] if months else None,len(months))
    print('TOTAL gross %d voided %d rate %.3f%%'%(tot[0],tot[1],100*tot[1]/tot[0]))
    for k,v in sorted(ops.items(),key=lambda x:-x[1][0]):
        if v[0]>0: print('  %-55s gross %14d voided %12d %.2f%%'%(k,v[0],v[1],100*v[1]/v[0]))
