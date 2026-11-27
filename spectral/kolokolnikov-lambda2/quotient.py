# Cioabă–Koolen–Nozaki–Vermette (SIAM J. Discrete Math. 2016, arXiv 1503.06286), Thm 2.3 / Cor 2.5:
# a connected k-regular graph with at least M(k,t,c) vertices has second eigenvalue >= lambda_2(T(k,t,c)).
# With k = 3, t = K+1, c = 3: M = 2^{K+1} - 2 and lambda_2(T) = 2 sqrt2 cos(pi/K) (checked here), which is Kolokolnikov's Conj 4.5(b).
import numpy as np
def T(k,t,c):
    M=np.zeros((t,t))
    for i in range(t):
        ci=0 if i==0 else (1 if i<t-1 else c); bi=k if i==0 else (k-1 if i<t-1 else 0)
        M[i,i]=k-bi-ci
        if i>0: M[i,i-1]=ci
        if i<t-1: M[i,i+1]=bi
    return M
def Mb(k,t,c): return 1+sum(k*(k-1)**i for i in range(t-2))+k*(k-1)**(t-2)/c
for K in range(2,13):
    ev=np.sort(np.linalg.eigvals(T(3,K+1,3)).real)[::-1]
    print(f"K={K}: M(3,{K+1},3)={Mb(3,K+1,3):.0f} (2^(K+1)-2={2**(K+1)-2}); lambda2(T)={ev[1]:.12f}; 2*sqrt2*cos(pi/K)={2*np.sqrt(2)*np.cos(np.pi/K):.12f}")
