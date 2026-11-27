# Delsarte/Nozaki LP bound for k-regular graphs: if every nontrivial eigenvalue lies in [-k, theta], then
# v <= f(k)/f_0 for any f = sum f_i F_i (F_i: non-backtracking walk polynomials) with f_i >= 0, f_0 > 0, f <= 0 on [-k, theta].
import numpy as np, sys
from scipy.optimize import linprog
k=3
def Fvals(x,N):
    F=[np.ones_like(x), x, x*x-k]
    for i in range(2,N): F.append(x*F[i]-(k-1)*F[i-1])
    return np.array(F[:N+1])
def lpbound(theta,N,grid=4000):
    xs=np.linspace(-k,theta,grid); A=Fvals(xs,N).T     # rows: f(x_j) <= 0
    c=Fvals(np.array([float(k)]),N)[:,0]               # minimize f(k)
    A_eq=np.zeros((1,N+1)); A_eq[0,0]=1
    r=linprog(c,A_ub=A,b_ub=np.zeros(grid),A_eq=A_eq,b_eq=[1],bounds=[(0,None)]*(N+1),method='highs')
    return r.fun if r.status==0 else None, r.x
for K in [2,3,4,5,6,7,8]:
    th=2*np.sqrt(2)*np.cos(np.pi/K); n=2**(K+1)-2
    out=[]
    for eps in [1e-3,1e-6]:
        best=min((lpbound(th-eps,N)[0] or 1e18) for N in range(K, 2*K+3))
        out.append((eps,best))
    print(f"K={K} n={n} theta*={th:.6f}", ' '.join(f"eps={e:g}: LP bound {b:.4f} ({'<' if b<n else '>='} n)" for e,b in out))
