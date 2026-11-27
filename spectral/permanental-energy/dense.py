import sys, subprocess, numpy as np, networkx as nx
n=int(sys.argv[1]); K=int(sys.argv[2])
def eper_list(g6s):
    out=subprocess.run(['./perpoly'],input='\n'.join(g6s)+'\n',capture_output=True,text=True).stdout.split('\n')
    res={}
    for line in out:
        t=line.split()
        if not t: continue
        c=[int(x) for x in t[1:]]; res[t[0]]=float(np.abs(np.roots(np.array(c,dtype=float))).sum())
    return res
Kn=None
for k in range(0,K+1):
    comps=subprocess.run(f"nauty-geng -q {n} {k}:{k}",shell=True,capture_output=True,text=True).stdout.split()
    full=subprocess.run(['nauty-complg','-q'],input='\n'.join(comps)+'\n',capture_output=True,text=True).stdout.split()
    E=eper_list(full)
    best=max(full,key=lambda g:E[g]); 
    H=nx.complement(nx.from_graph6_bytes(best.encode()))
    ismatch=all(d<=1 for _,d in H.degree())
    vals=sorted(E.values(),reverse=True)
    if k==0: Kn=vals[0]
    gap=vals[0]-vals[1] if len(vals)>1 else float('nan')
    print(f"n={n} k={k} graphs={len(full)} max={vals[0]:.9f} deleted-is-matching={ismatch} gap-to-2nd={gap:.6f} Kn-minus-max={Kn-vals[0]:.6f}",flush=True)
