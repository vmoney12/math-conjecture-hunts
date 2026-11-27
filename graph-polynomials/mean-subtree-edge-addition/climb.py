# Hill climb over clique-class graphs, minimizing the largest change in mean subtree order over all
# non-edge types (a value <= 0 would be a counterexample to Cambie-Jooken-Wagner Conj 1.4(ii)).
import random, subprocess, sys, time, networkx as nx
seed=int(sys.argv[1]); a0=int(sys.argv[2]); l0=int(sys.argv[3]); budget=float(sys.argv[4]); maxP=int(sys.argv[5]) if len(sys.argv)>5 else 400; NMAX=int(sys.argv[6]) if len(sys.argv)>6 else 10**9
random.seed(seed)
def barbell(a,l):
    m=[a-1,1]+[1]*l+[1,a-1]; k=len(m)
    E={(0,1)}|{(i,i+1) for i in range(1,l+2)}|{(l+2,l+3)}
    return (m,E)
def line(g):
    m,E=g; return f"{len(m)} {' '.join(map(str,m))} {len(E)} {' '.join(f'{x} {y}' for x,y in sorted(E))}"
def ok(g):
    m,E=g; k=len(m)
    if k<2 or k>13 or min(m)<1: return False
    P=1
    for s in m: P*=s
    if P>maxP**2 or sum(m)>NMAX: return False
    H=nx.Graph(); H.add_nodes_from(range(k)); H.add_edges_from(E)
    if not nx.is_connected(H): return False
    if len(E)==k*(k-1)//2: return False
    return True
def evaluate(gs):
    inp="\n".join(line(g) for g in gs)+"\n"
    out=subprocess.run(["./msub"],input=inp,capture_output=True,text=True,timeout=300).stdout.strip().split("\n")
    res=[]
    for o in out:
        t=o.split('|')[1].split(); res.append((float(t[t.index('maxdelta')+1]), int(t[t.index('up')+1]), float(t[1])))
    return res
def relabel_remove(g,c):
    m,E=g; k=len(m); mp={i:(i if i<c else i-1) for i in range(k) if i!=c}
    return ([m[i] for i in range(k) if i!=c], {(min(mp[x],mp[y]),max(mp[x],mp[y])) for x,y in E if c not in (x,y)})
def mutate(g):
    m,E=list(g[0]),set(g[1]); k=len(m); r=random.random()
    if r<0.25:   # toggle a class edge
        x,y=random.sample(range(k),2); e=(min(x,y),max(x,y)); E^={e}
    elif r<0.45: # add a singleton class
        nb=random.sample(range(k),random.randint(1,min(3,k))); m.append(1)
        for x in nb: E.add((x,k))
    elif r<0.55: # remove a singleton class
        sing=[i for i in range(k) if m[i]==1]
        if sing: return relabel_remove((m,E),random.choice(sing))
    elif r<0.75: # change a size
        c=random.randrange(k); m[c]=max(1,m[c]+random.choice([-2,-1,1,2]))
    else:        # split a class with size>=2 into two twin classes, then toggle one adjacency of the new part
        big=[i for i in range(k) if m[i]>=2]
        if big:
            c=random.choice(big); s=random.randint(1,m[c]-1); m[c]-=s; m.append(s)
            for x,y in list(E):
                if c in (x,y): o=y if x==c else x; E.add((min(o,k),max(o,k)))
            E.add((c,k))
            others=[i for i in range(k) if i!=c]
            if others: o=random.choice(others); E^={(min(o,k),max(o,k))}
    return (m,E)
cur=barbell(a0,l0)
if len(sys.argv)>7:
    t=open(sys.argv[7]).read().split(); k=int(t[0]); m=list(map(int,t[1:1+k])); ne=int(t[1+k]); ev=list(map(int,t[2+k:2+k+2*ne]))
    cur=(m,{(min(ev[2*i],ev[2*i+1]),max(ev[2*i],ev[2*i+1])) for i in range(ne)})
cs=evaluate([cur])[0]; best=(cs,cur); t0=time.time(); it=0
print("start",cs,line(cur),flush=True)
while time.time()-t0<budget:
    it+=1; cands=[]
    while len(cands)<16:
        g=cur
        for _ in range(random.randint(1,2)): g=mutate(g)
        if ok(g): cands.append(g)
    try: rs=evaluate(cands)
    except Exception as ex: print("eval fail",ex); continue
    i=min(range(len(cands)),key=lambda i:(rs[i][0],rs[i][1]))
    if (rs[i][0],rs[i][1])<=(cs[0],cs[1]) or random.random()<0.05:
        cur,cs=cands[i],rs[i]
        if (cs[0],cs[1])<(best[0][0],best[0][1]): best=(cs,cur); print(f"it {it} t {time.time()-t0:.0f}s best maxdelta {cs[0]:.4e} up {cs[1]} mu {cs[2]:.4f} :: {line(cur)}",flush=True)
        if cs[0]<=0: print("CANDIDATE",line(cur),flush=True)
print("done",best[0],line(best[1]))
