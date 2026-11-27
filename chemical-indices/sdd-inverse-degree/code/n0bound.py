# Explicit order beyond which, among hub graphs K_1 v (H u iso), SDD picks H* (the unique cost minimiser).
# SDD(H*) - SDD(H) = (n-1)(cost_H - cost_H*) + E_H* - E_H, E_H <= E(star K_{1,k}) (each edge term <= (k+1)/2 + 2/(k+1)).
import re, sys
from fractions import Fraction as F
from base import distinct_parts, degs
def costseq(seq): return sum(F(d,d+1) for d in seq)
def thr_edges(S):
    S=set(S); N=max(S)+1; E=[(p,q) for p in range(N) if p in S for q in range(p)]
    deg=[0]*N
    for p,q in E: deg[p]+=1; deg[q]+=1
    return E,deg
exact={6:14,7:19,8:20,9:21,10:21,11:25,12:26,13:27,14:28,15:28}
gaps={}
for fn in ['gap_6_20.txt','gap_21_40.txt']:
    for line in open(fn):
        m=re.match(r'k (\d+) .*min \S+ \[([\d,]+)\] second \S+ \[([\d,]+)\]',line)
        if m: k=int(m.group(1)); gaps[k]=(list(map(int,m.group(2).split(','))),list(map(int,m.group(3).split(','))))
print("k | H* degrees | gap delta_k | E(H*) | E(star) | bound n0 | exact n0")
for k in sorted(gaps):
    s1,s2=gaps[k]; delta=costseq(s2)-costseq(s1)
    S=min(distinct_parts(k),key=lambda S:costseq(degs(S)))
    E,deg=thr_edges(S); assert sorted([d for d in deg if d],reverse=True)==s1 and len(E)==k
    EH=sum(F(1+deg[u],1+deg[v])+F(1+deg[v],1+deg[u]) for u,v in E)
    Es=k*(F(k+1,2)+F(2,k+1))
    r=(Es-EH)/delta; n0=int(r)+2   # need n-1 > r
    n0=max(n0,len(s1)+1)
    print(k,s1,delta,f"{float(EH):.3f}",f"{float(Es):.3f}",n0,exact.get(k,'-'))
