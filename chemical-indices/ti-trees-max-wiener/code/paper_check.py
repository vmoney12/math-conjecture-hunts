# Compare ti.c's exhaustive maximum with the trees named in Damnjanović–Xu–Xu (arXiv 2512.13585) for 7 <= n <= 24.
import networkx as nx, subprocess, math
def sq(x): r=math.isqrt(x); return x>=0 and r*r==x
def W(G): return int(nx.wiener_index(G))
def TI(G):
    t=[sum(nx.single_source_shortest_path_length(G,x).values()) for x in G]; return len(set(t))==len(t)
def starlike(*legs):
    G=nx.Graph(); G.add_node(0); c=1
    for a in legs:
        prev=0
        for _ in range(a): G.add_edge(prev,c); prev=c; c+=1
    return G
def gcat(m, pairs):  # path v1..vm, pendant path of b vertices at v_a for each (a,b)
    G=nx.path_graph(range(1,m+1)); c=m+1
    for a,b in pairs:
        prev=a
        for _ in range(b): G.add_edge(prev,c); prev=c; c+=1
    return G
def paper(n):
    if n%2:
        if not (sq(n-2) or sq(n-1)): return starlike((n-1)//2,(n-3)//2,1)
        if not (sq(2*n-6) or sq(2*n-2)): return starlike((n-1)//2,(n-5)//2,2)
        if sq(n-2): return gcat(n-2,[((n-1)//2,1),((n-3)//2+math.isqrt(n-2),1)])
        return gcat(n-2,[((n+1)//2,1),((n-3)//2+math.isqrt(n-1),1)])
    if n==14: return gcat(9,[(3,1),(5,1),(5,3)])
    if n==22: return gcat(17,[(11,2),(13,3)])
    if n==24: return gcat(21,[(11,2),(12,1)])
    if not any(sq(x) for x in (4*n-15,4*n-7,8*n-23,8*n-15)): return starlike(n//2-1,n//2-2,2)
    if sq(4*n-15):
        s=math.isqrt(4*n-15); bad=any(sq(x) for x in (8*n-23,8*n-11-4*s,8*n-27+4*s))
        return gcat(n-3,[(n//2-1,2),(n//2+(s-1)//2-(3 if bad else 2),1)])
    if sq(8*n-23): return gcat(n-3,[(n//2-1,2),(n//2+(math.isqrt(8*n-23)-1)//2-2,1)])
    return None
for n in range(7,25):
    if n==24: out=open('n24.out').read()
    else: out=subprocess.run(f"nauty-gentreeg -pq {n} | ./ti",shell=True,capture_output=True,text=True).stdout
    h=out.split('\n')[0].split(); best=int(h[3]); k=int(h[-1])
    P=paper(n)
    pw = (W(P), TI(P), len(P)) if P is not None else None
    print(n, "exhaustive max W", best, "attained by", k, "| paper tree:", pw, "MATCH" if pw and pw[0]==best and pw[1] and k==1 else ("no TI tree" if best<0 else "CHECK"))
