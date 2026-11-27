import sys
sys.argv=['x','3']
exec(open('pathpeak.py').read().split('# sanity')[0])
from math import ceil, sqrt
import collections
g=collections.Counter(); tight=[]
for n in range(3,601):
    ps,d=peak(n); hi=ceil((1-1/sqrt(5))*n); gap=hi-max(ps); g[gap]+=1
    if gap<=0: tight.append(n)
    if len(ps)>1: print("tie at",n,ps)
print(g, "gap<=0 at", tight[:30])
