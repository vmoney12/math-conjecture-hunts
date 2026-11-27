# Example 1's strong component with t leaves at w=0 vs at v1=1: alpha range of violation for t = 1..12.
# (float scan, step 1e-4; the exact check for t=1 is in verify.py and crossing.py)
import numpy as np
ex1=[(0,1),(0,2),(1,0),(1,2),(1,3),(2,0),(2,3),(3,0)]
A=np.zeros((4,4))
for i,j in ex1: A[i,j]=1
def rho(c,t,al):
    d=A.sum(1).copy(); d[c]+=t
    return max(abs(np.linalg.eigvals(al*np.diag(d)+(1-al)*A)))
for t in range(1,13):
    als=np.arange(1e-4,1,1e-4)
    viol=[al for al in als if rho(0,t,al)>rho(1,t,al)+1e-12]
    print(f"t={t:2d} n={4+t:2d}: violation for alpha in ({viol[0]:.4f}, {viol[-1]:.4f}), contiguous={len(viol)==int(round((viol[-1]-viol[0])/1e-4))+1}, max gap {max(rho(0,t,al)-rho(1,t,al) for al in viol):.5f}")
