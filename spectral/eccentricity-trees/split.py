import numpy as np, networkx as nx
exec(open('he.py').read().split('for f in')[0])
for k in [2,3,4,5]:
  row=[]
  for d in range(3,62,2):
    n=d+1+k
    vals={a:rho_ecc(D(n,d,a,k-a)) for a in range(0,k//2+1)}
    best=max(vals,key=vals.get); bal=k//2
    if best!=bal: row.append((n,d,best,round(vals[best]-vals[bal],4)))
  print("k=n-d-1=",k,"failures (n,d,best a,gain):",row)
