# E(C_a . C_b): two cycles glued at one vertex. Method 1: closed formula via path/cycle edge cover polys
# (computed independently by transfer counting), Method 2: generic incl-excl C code on graph6 (for small sizes).
from sympy import Poly, symbols, sqf_list
import itertools, subprocess, networkx as nx
x=symbols('x')
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b): r[i+j]+=u*v
    return r
def padd(a,b):
    n=max(len(a),len(b)); return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)]
def psub(a,b): return padd(a,[-t for t in b])
def path_E(nv):
    # edge cover poly of path with nv vertices via DP over edges: state = whether current last vertex covered
    if nv==1: return [0]  # isolated vertex: no cover
    # vertices 0..nv-1, edges i=(i,i+1). state after processing edge i: covered status of vertex i+1; vertex i must be covered
    # start: vertex 0 uncovered
    st={False:[1],True:[0]}  # st[c]= poly, c = whether current vertex covered (before considering next edge)
    for i in range(nv-1):
        new={False:[0],True:[0]}
        for c,p in st.items():
            # skip edge i: vertex i must already be covered; vertex i+1 uncovered
            if c: new[False]=padd(new[False],p)
            # take edge: both covered
            new[True]=padd(new[True],pmul(p,[0,1]))
        st=new
    return st[True]
def cycle_E_brute(k):
    m=k; tot=[0]*(m+1)
    for mask in range(1<<m):
        ok=all(((mask>>i)&1) or ((mask>>((i-1)%m))&1) for i in range(m))
        if ok: tot[bin(mask).count('1')]+=1
    return tot
def cycle_E(k):
    # transfer DP around the cycle: condition on whether edge e_{k-1}=(k-1,0) is taken; vertex i has edges e_{i-1}, e_i
    tot=[0]
    for last in (0,1):
        # st[t] = poly over choices of e_0..e_{i-1}, t = whether e_{i-1} taken; vertex 0 neighbours e_{k-1}=last and e_0
        st={last:[1]}
        for i in range(k-1):           # choose e_i, then vertex i+1... ensure vertex i covered by e_{i-1} or e_i
            new={}
            for t,p in st.items():
                for c in (0,1):
                    if not (t or c): continue
                    q=pmul(p,[0,1]) if c else p
                    new[c]=padd(new.get(c,[0]),q)
            st=new
        # vertex k-1 has edges e_{k-2} (state t) and e_{k-1}=last
        for t,p in st.items():
            if t or last: tot=padd(tot, pmul(p,[0,1]) if last else p)
    return tot
def figure8_formula(a,b):
    Ca,Cb=cycle_E(a),cycle_E(b); Pa,Pb=path_E(a-1),path_E(b-1)
    return psub(pmul(padd(Ca,Pa),padd(Cb,Pb)),pmul(Pa,Pb))
def strip(p):
    while p and p[-1]==0: p=p[:-1]
    return p
def realrooted(e):
    lo=next(i for i,c in enumerate(e) if c); a=e[lo:]
    P=Poly(list(reversed(a)),x); _,f=sqf_list(P)
    return sum(Poly(g,x).count_roots()*m for g,m in f)==len(a)-1
def figure8_graph(a,b):
    G=nx.cycle_graph(a); H=nx.cycle_graph(b); H=nx.relabel_nodes(H,{i:(i+a-1 if i>0 else 0) for i in range(b)})
    return nx.compose(G,H)
# cross-check on small sizes against C code
lines=[];pairs=[]
for a in range(3,9):
    for b in range(a,9):
        if a+b-1<=16: lines.append(nx.to_graph6_bytes(figure8_graph(a,b),header=False).decode().strip()); pairs.append((a,b))
out=subprocess.run(['./edgecover'],input='\n'.join(lines)+'\n',capture_output=True,text=True).stdout.splitlines()
mm=0
for (a,b),o in zip(pairs,out):
    got=[int(t) for t in o.split(' | ')[-1].split()]
    if strip(got)!=strip(figure8_formula(a,b)): mm+=1; print('MISMATCH',a,b)
assert all(strip(cycle_E(k))==strip(cycle_E_brute(k)) for k in range(3,15)); print('cycle DP == brute for k<15')
print('figure-8 formula vs incl-excl C code: mismatches',mm,'of',len(pairs))
bad=[]
for a in range(3,31):
    for b in range(a,41):
        if not realrooted(strip(figure8_formula(a,b))): bad.append((a,b))
print('figure-8 C_a.C_b, 3<=a<=b<=30: not real-rooted:',bad[:30], 'count',len(bad))
