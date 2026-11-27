import sys
for k in range(int(sys.argv[1]),int(sys.argv[2])+1):
    rows=[l.split() for l in open(f'H_{k}.txt')]
    rows=[(float(c),float(E),int(v),g) for c,E,v,g in rows]
    cmin=min(r[0] for r in rows)
    best=[r for r in rows if abs(r[0]-cmin)<1e-12]
    assert len(best)==1, (k,len(best))
    c0,E0,v0,g0=best[0]
    def argmax(n):
        vals=[((n-1)*(n-1-c)+E, g) for c,E,v,g in rows if v<=n-1]
        m=max(vals)[0]; return [g for val,g in vals if val>m-1e-9]
    n0=v0+1; worst=None
    for c,E,v,g in rows:
        if g==g0: continue
        gap=c-c0; assert gap>1e-12
        if E>E0:
            need=int((E-E0)/gap)+2
            if need>n0: n0=need; worst=g
    ok=all(argmax(n)==[g0] for n in range(n0,n0+60))
    prev=argmax(n0-1) if n0-1>=v0+1 else None
    print(f"k {k}: H_k={g0} ({v0} vertices, cost {c0:.6f}, E {E0:.4f}); hub-class SDD maximiser = ID maximiser for every n >= {n0} (direct check {n0}..{n0+59}: {ok}); at n={n0-1} SDD picks {prev} (binding H {worst})",flush=True)
