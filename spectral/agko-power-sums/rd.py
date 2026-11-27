import sys,re
for fn in sys.argv[1:]:
    rows=[]
    for line in open(fn):
        m=re.match(r'a=([\d.]+) min\(S\+ - S\)=\s*(\S+) \[(\S*)\]',line)
        if m: rows.append((float(m.group(1)),float(m.group(2)),m.group(3)))
    neg=[r for r in rows if r[1]< -1e-8 and abs(r[0]-round(r[0]))>0.005]
    print(fn, 'alphas',len(rows),'negatives',len(neg), neg[:5])
    for lo in (4,6,8):
        sub=[r for r in rows if lo<r[0]<lo+1 and abs(r[0]-round(r[0]))>0.005]
        if sub: print('  interval',(lo,lo+1),'min',min(sub,key=lambda r:r[1]))
