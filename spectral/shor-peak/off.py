import sys
sys.argv=['x','3']
exec(open('pathpeak.py').read().split('# sanity')[0])
from math import sqrt
a=1-1/sqrt(5)
rows=[]
for n in list(range(100,601,1)):
    ps,d=peak(n); rows.append((ps[0]-a*n, n))
import statistics
print("max p - a n over n=100..600:", max(rows), " min:", min(rows))
for n in [1000,1500,2000]:
    ps,d=peak(n); print(n, ps, ps[0]-a*n)
