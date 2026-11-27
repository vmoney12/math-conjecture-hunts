import numpy as np, sys
sys.path.insert(0,'.')
from swdp import values
X=91727
bits=np.fromfile('ex/le26.bits',dtype=np.uint64)
ex=np.unpackbits(bits.view(np.uint8),bitorder='little')[:X+1].astype(bool)
dp=np.zeros(X+1,bool)
for n in range(1,27):
    v=values(n,4,X); dp[:len(v)]|=v[:X+1]
# note: SW_4 of trees with n<=3 is 0
d1=np.nonzero(ex[1:]!=dp[1:])[0]+1
print("window 1..%d: exhaustive(graph6 code) attained %d, DP(n<=26) attained %d, mismatches %d"%(X,ex[1:].sum(),dp[1:].sum(),len(d1)), d1[:10])
