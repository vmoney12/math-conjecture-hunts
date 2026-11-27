# Edge cover polys of generalized theta graphs theta(L1..Lk): two branch vertices u,v joined by k internally
# disjoint paths of lengths Li (at most one Li = 1 so the graph is simple). Method 1: path transfer DP.
# Method 2 (cross-check, small cases): generic inclusion-exclusion C code on the graph6 of the graph.
import sys, subprocess, itertools, networkx as nx
from sympy import Poly, symbols, sqf_list
x=symbols('x')
def padd(a,b):
    n=max(len(a),len(b)); return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)]
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b): r[i+j]+=u*v
    return r
def path_states(L):
    # path of L edges e_1..e_L between u and v, internal vertices 1..L-1 must be covered.
    # returns dict (first_taken, last_taken) -> poly
    out={}
    for f in (0,1):
        st={f:[0,1] if f else [1]}   # state: whether last processed edge is taken
        for i in range(2,L+1):       # internal vertex i-1 between e_{i-1} and e_i
            new={}
            for t,p in st.items():
                for c in (0,1):
                    if t or c:
                        new[c]=padd(new.get(c,[0]), pmul(p,[0,1]) if c else p)
            st=new
        for t,p in st.items():
            key=(f,t if L>1 else f)
            out[key]=padd(out.get(key,[0]),p)
    return out
def theta_E(Ls):
    # combine: track (u covered, v covered)
    acc={(0,0):[1]}
    for L in Ls:
        ps=path_states(L); new={}
        for (cu,cv),p in acc.items():
            for (f,l),q in ps.items():
                k=(cu|f, cv|l); new[k]=padd(new.get(k,[0]), pmul(p,q))
        acc=new
    return acc.get((1,1),[0])
def strip(p):
    while p and p[-1]==0: p=p[:-1]
    return p
def nreal(e):
    lo=next(i for i,c in enumerate(e) if c); a=e[lo:]
    P=Poly(list(reversed(a)),x); _,f=sqf_list(P)
    return sum(Poly(g,x).count_roots()*m for g,m in f), len(a)-1
def theta_graph(Ls):
    G=nx.Graph(); u,v='u','v'; c=0
    for L in Ls:
        prev=u
        for i in range(L-1): G.add_edge(prev,c); prev=c; c+=1
        G.add_edge(prev,v)
    return nx.convert_node_labels_to_integers(G)
if __name__=='__main__':
    # cross-check
    cases=[Ls for k in (3,4) for Ls in itertools.combinations_with_replacement(range(1,6),k) if Ls.count(1)<=1 and sum(Ls)-k+2<=16]
    lines=[nx.to_graph6_bytes(theta_graph(Ls),header=False).decode().strip() for Ls in cases]
    out=subprocess.run(['./edgecover'],input='\n'.join(lines)+'\n',capture_output=True,text=True).stdout.splitlines()
    mm=sum(strip([int(t) for t in o.split(' | ')[-1].split()])!=strip(theta_E(Ls)) for Ls,o in zip(cases,out))
    print('theta DP vs incl-excl C code: mismatches',mm,'of',len(cases),flush=True)
    N=int(sys.argv[1]) if len(sys.argv)>1 else 20
    hits=[]
    for k in (3,4,5):
        for Ls in itertools.combinations_with_replacement(range(1,N+1),k):
            if Ls.count(1)>1: continue
            if k>3 and max(Ls)>12: continue
            r,d=nreal(strip(theta_E(Ls)))
            if r==d: hits.append(Ls)
    print('real-rooted generalized theta graphs (3 paths: lengths<=%d; 4-5 paths: lengths<=12):'%N, len(hits))
    for h in hits: print('  theta',h)
