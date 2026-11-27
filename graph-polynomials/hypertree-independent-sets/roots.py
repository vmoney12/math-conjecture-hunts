import flint, sys
from comb import run
for l in range(3,9):
    bad=[]
    for n,p in run(l,45):
        rts=p.complex_roots()        # rigorous arb enclosures with multiplicities
        cnt=sum(m for r,m in rts if r.imag.contains(0))
        if cnt!=p.degree(): bad.append((n,p.degree(),cnt))
    print("l",l,"degrees up to",p.degree(),"non-real-rooted n:",bad[:8],flush=True)
