import glob
from mpmath import mp, mpf, sqrt
mp.dps=40
from ev import K, vec, claimA, claimB
F={'ASO max':(lambda x,y: sqrt(x*x+y*y)/sqrt(x+y-2), 1), 'RASO min':(lambda x,y: sqrt(x+y-2)/sqrt(x*x+y*y), -1)}
for fn in sorted(glob.glob('sig_*.txt'),key=lambda s:int(s[4:-4])):
    n=int(fn[4:-4])
    if n<8: continue
    rows=[(tuple(map(int,l.split()[:10])),l.split()[10]) for l in open(fn) if len(l.split())>=11]
    if not rows: continue
    for name,(f,sg) in F.items():
        W=[(f(x,y) if (x,y)!=(1,1) else mpf(0)) for x,y in K]
        vals=sorted(((sg*sum(c*w for c,w in zip(v,W)),v,g) for v,g in rows),reverse=True)
        top=vals[0][0]; ties=[v for v in vals if abs(v[0]-top)<mpf(10)**-25]
        ca=sg*sum(c*w for c,w in zip(vec(claimA(n)),W)); cb=sg*sum(c*w for c,w in zip(vec(claimB(n)),W))
        stA='=' if abs(top-ca)<mpf(10)**-25 else ('BEATEN' if top>ca else '?')
        stB='=' if abs(top-cb)<mpf(10)**-25 else ('BEATEN' if top>cb else '?')
        print(f"n={n} {name}: best={mp.nstr(sg*top,14)} | MATCH-97 vector {mp.nstr(sg*ca,14)} {stA} | ContMath vector {mp.nstr(sg*cb,14)} {stB} | best vector {vals[0][1]} ties={len(ties)} {vals[0][2]}")
