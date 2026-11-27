import sys, numpy as np, networkx as nx
from scipy.optimize import linprog
from lp import *
def setup(D,A,B,mindeg=1,exclude=()):
    types=[(x,y) for x in range(mindeg,D+1) for y in range(x,D+1) if not (x==1 and y==1) and (x,y) not in exclude]
    vecs={}
    for t in types:
        v={}
        c,r=A(*t); v[r]=v.get(r,0)+c
        c,r=B(*t); v[r]=v.get(r,0)-c
        vecs[t]={k:w for k,w in v.items() if w!=0}
    alive=set(t for t in types if vecs[t])  # types with zero vector are free solutions themselves
    zero=[t for t in types if not vecs[t]]
    changed=True
    while changed:
        changed=False; pos={}; neg={}
        for t in alive:
            for r,w in vecs[t].items(): (pos if w>0 else neg).setdefault(r,set()).add(t)
        for t in list(alive):
            for r,w in vecs[t].items():
                if not (neg if w>0 else pos).get(r): alive.discard(t); changed=True; break
    alive=sorted(alive)
    rads=sorted({r for t in alive for r in vecs[t]}); ri={r:i for i,r in enumerate(rads)}
    Aeq=np.zeros((len(rads)+1,len(alive)))
    for j,t in enumerate(alive):
        for r,w in vecs[t].items(): Aeq[ri[r],j]=float(w)
    Aeq[-1,:]=1; beq=np.zeros(len(rads)+1); beq[-1]=1
    return alive,vecs,Aeq,beq,zero
def tstar(D,A,B,**kw):
    alive,vecs,Aeq,beq,zero=setup(D,A,B,**kw)
    T=[]; 
    for j,t in enumerate(alive):
        c=np.zeros(len(alive)); c[j]=-1
        res=linprog(c,A_eq=Aeq,b_eq=beq,bounds=(0,None),method='highs')
        if res.status==0 and -res.fun>1e-9: T.append(t)
    return T, zero, alive, vecs
if __name__=='__main__':
    D=int(sys.argv[1]); which=sys.argv[2]
    A,B={'gaabc':(GA,ABC),'abcabs':(ABC,ABS)}[which]
    T,zero,alive,vecs=tstar(D,A,B)
    print(which,'D',D,'alive',len(alive),'T*',len(T),'zero-vector types',zero)
    g=nx.Graph(); 
    for x,y in T: g.add_edge(x,y)
    comps=sorted(nx.connected_components(g),key=len,reverse=True)
    print('components (degree classes):',[sorted(c) for c in comps])
    print('T* types:',T)
