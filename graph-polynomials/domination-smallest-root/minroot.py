import sys, numpy as np
files=sys.argv[1:]
seen={}
for f in files:
    for line in open(f):
        a=line.split(); g=a[0]; c=tuple(map(int,a[1:]))
        seen.setdefault(c,g)
rows=[]
for c,g in seen.items():
    cc=list(c)
    while cc and cc[-1]==0: cc.pop()
    # strip x factors (d_0 = 0 always for n>=1, d_k=0 for k<gamma)
    lo=0
    while lo<len(cc) and cc[lo]==0: lo+=1
    p=cc[lo:]
    if len(p)<2: rr=np.array([]) 
    else: rr=np.roots(list(reversed(p)))
    real=[z.real for z in rr if abs(z.imag)<1e-7]
    mr=min(real) if real else 0.0
    mm=max(abs(rr)) if len(rr) else 0.0
    rows.append((mr,mm,g,c))
rows.sort()
print('distinct polynomials',len(rows))
print('smallest real roots:')
for r in rows[:4]: print('  %.9f'%r[0], r[2], r[3])
rows.sort(key=lambda r:-r[1])
print('largest modulus:')
for r in rows[:4]: print('  %.9f'%r[1], r[2], r[3])
