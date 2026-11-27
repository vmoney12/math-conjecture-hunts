# Independent checks of the resolvent inequality R_{G(i)}(t) > R_{G(1)}(t)
import sympy as sp, numpy as np, networkx as nx, random
x,y,z,t=sp.symbols('x y z t',nonnegative=True)
def Rsym(n,k,i,t):
    b=n-k-i; sig=2*n+k-4; pi=4*i*b+2*(k-2)*(n-1)
    term_i = (i-1)/(i+k-2+t)
    return k/(n-2+t)+term_i+(b-1)/(b+k-2+t)+(sig+2*t)/(t**2+sig*t+pi)
i=2+x; k=1+z; N=2*i+y; n=N+k
num,den=sp.fraction(sp.together(Rsym(n,k,i,t)-Rsym(n,k,1,t)))
P=sp.Poly(sp.expand(num),x,y,z,t); Dp=sp.Poly(sp.expand(den),x,y,z,t)
print('const num',P.coeff_monomial(1),'const den',Dp.coeff_monomial(1))
print('min coeff num',min(P.coeffs()),'min coeff den',min(Dp.coeffs()))
print('total degree num',P.total_degree(),'den',Dp.total_degree())
# 1) spot-check: polynomial ratio equals difference of actual graph resolvent traces
def Gi(n,k,i):
    H=nx.complete_graph(n)
    A=list(range(k,k+i)); B=list(range(k+i,n))
    for a in A:
        for bb in B: H.remove_edge(a,bb)
    return H
def Rgraph(G,tt):
    A=nx.to_numpy_array(G); Q=np.diag(A.sum(1))+A
    return np.trace(np.linalg.inv(Q+tt*np.eye(len(Q))))
random.seed(1); worst=0
for _ in range(300):
    kk=random.randint(1,8); ii=random.randint(2,7); NN=2*ii+random.randint(0,8); nn=NN+kk; tt=random.choice([0.0,0.01,0.3,1.7,9.0,60.0])
    if kk==1 and tt==0: tt=1e-3
    d_graph=Rgraph(Gi(nn,kk,ii),tt)-Rgraph(Gi(nn,kk,1),tt)
    d_poly=float((num/den).subs({x:ii-2,y:NN-2*ii,z:kk-1,t:tt}))
    worst=max(worst,abs(d_graph-d_poly)/abs(d_graph))
    assert d_graph>0
print('graph vs formula max rel err',worst)
