import sys, networkx as nx
# Z[phi] arithmetic on pairs (a,b) = a + b*phi
def mul(x,y): a,b=x; c,d=y; return (a*c+b*d, a*d+b*c+b*d)
def pw(x,k):
    r=(1,0)
    for _ in range(k): r=mul(r,x)
    return r
def sign(x):
    a,b=x; s=2*a+b; t=b   # value*2 = s + t*sqrt5
    if s>=0 and t>=0: return 0 if (s==0 and t==0) else 1
    if s<=0 and t<=0: return -1
    if s>0: return 1 if s*s>5*t*t else (-1 if s*s<5*t*t else 0)
    return 1 if 5*t*t>s*s else (-1 if 5*t*t<s*s else 0)
mphi=(0,-1)
cnt=0; eq=0; strict=0; viol=0; zero=0; eq_nonplanar=0; planar_strict=0; minrel=None
for line in sys.stdin:
    p=line.split(); g6=p[0]; E=int(p[1]); f1=(int(p[2]),int(p[3])); f2=(int(p[4]),int(p[5]))
    cnt+=1
    if f1==(0,0) and f2==(0,0):
        zero+=1
        if not nx.has_bridges(nx.from_graph6_bytes(g6.encode())): print('BOTHZERO_BRIDGELESS',g6,flush=True)
        continue
    L=mul(pw(mphi,E),f1); R=mul(f2,f2); D=(L[0]-R[0],L[1]-R[1]); s=sign(D)
    G=None
    if s<0: viol+=1; print("VIOLATION",g6,L,R,flush=True)
    elif s==0:
        eq+=1; G=nx.from_graph6_bytes(g6.encode())
        if not nx.check_planarity(G)[0] and not nx.has_bridges(G): eq_nonplanar+=1; print("EQUALITY_NONPLANAR",g6,flush=True)
    else:
        strict+=1
        phi=(1+5**0.5)/2; Lv=L[0]+L[1]*phi; Rv=R[0]+R[1]*phi
        rel=(Lv-Rv)/Lv
        if minrel is None or rel<minrel[0]: minrel=(rel,g6)
print(f"graphs {cnt} F=0(bridge) {zero} equality {eq} strict {strict} violations {viol} equality_but_nonplanar {eq_nonplanar} min_rel_gap {minrel}")
