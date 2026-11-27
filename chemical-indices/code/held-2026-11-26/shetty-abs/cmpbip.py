import sys, networkx as nx
from math import sqrt
def ABS(G): return sum(sqrt((G.degree(u)+G.degree(v)-2)/(G.degree(u)+G.degree(v))) for u,v in G.edges())
def claim(n,k):
    if n%2==0 and 1<=k<=(n-4)//2: return n*(n-2*k-2)/4*sqrt(1-2/(n-1))+(n*k/2)*sqrt(1-2/n)+k*sqrt(1-4/(2*k+n+2))
    if n%2==1 and 1<=k<=(n-3)//2: return (n-1)*(n-2*k-1)/4*sqrt(1-2/(n-1))+((n-1)*k/2)*sqrt(1-2/n)+k*sqrt(1-4/(2*k+n+1))
    return k*(n-k)*sqrt(1-2/n)
bad=0
for f in sys.argv[1:]:
  for line in open(f):
    t=line.split(); n=int(t[0][2:]); k=int(t[1][6:]); mx=float(t[4]); c=t[5]; g=t[6]
    cl=claim(n,k); st="equal" if abs(mx-cl)<1e-8 else ("BEATEN" if mx>cl else "not attained")
    if st!="equal" or c!="x1": bad+=1
    print(n,k,"max %.8f"%mx,c,"claim %.8f"%cl,st)
print("non-matching",bad)
