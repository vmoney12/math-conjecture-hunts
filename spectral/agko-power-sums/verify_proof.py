import numpy as np, networkx as nx, sympy as sp
from scipy.integrate import quad
rng=np.random.default_rng(1)
# 1) lemma: (1+y)^{n+1} g^{(n)}(y) coefficients, g=y^N/(1+y), N odd, n odd <= N-2
y=sp.symbols('y')
for N in range(3,32,2):
    g=y**N/(1+y)
    for n in range(1,N-1,2):
        P=sp.expand(sp.cancel(sp.diff(g,y,n)*(1+y)**(n+1)))
        pred=sum(sp.factorial(n)*(N-n)*sp.binomial(N,n)*sp.binomial(n,s)*sp.Rational(1,N-n+s)*y**(N-n+s) for s in range(n+1))
        assert sp.expand(P-pred)==0,(N,n)
print("lemma closed form verified for N<=31")
# 2) rho = g' identity: t^{2k+1}/(x+t)^2 - polynomial part == t^{2k-1} * d/dy[y^{2k+1}/(1+y)] at y=x/t
x,t=sp.symbols('x t',positive=True)
for k in range(1,7):
    poly=sum((r+1)*(-x)**r*t**(2*k-1-r) for r in range(2*k))
    R=t**(2*k+1)/(x+t)**2-poly
    rho=sp.diff(y**(2*k+1)/(1+y),y).subs(y,x/t)*t**(2*k-1)
    assert sp.simplify(R-rho)==0
print("remainder identity verified k<=6")
# 3) matrix decomposition on random graphs: F_k(t) = sum_{j odd} Psi_j(t), Psi_j>=0
def check(G,k,ts):
    A=nx.to_numpy_array(G); n=len(A); d=A.sum(1); D=np.diag(d)
    Q=D+A; L=D-A; q=np.linalg.eigvalsh(Q); mu=np.clip(np.linalg.eigvalsh(L),0,None)
    # coefficient matrices of (D+sA)^i
    P=[np.eye(n)]; c={}
    cur=[np.eye(n)]
    for i in range(1,2*k+1):
        nxt=[np.zeros((n,n)) for _ in range(i+1)]
        for j,Mj in enumerate(cur):
            nxt[j]+=D@Mj; nxt[j+1]+=A@Mj
        cur=nxt
        for j in range(1,i+1,2): c[(i,j)]=2*np.trace(cur[j])
    worst=1e9; maxerr=0
    for tt in ts:
        F=np.sum(q**(2*k+1)/(q+tt))-np.sum(mu**(2*k+1)/(mu+tt))
        Minv=np.diag(1/(d+tt)); X=Minv@A
        tot=0; Xp=X.copy()
        for j in range(1,200,2):
            hj=2*np.trace(Xp@Minv)
            psi=tt**(2*k+1)*hj+sum((-1)**i*c[(i,j)]*tt**(2*k-i) for i in range(j,2*k+1) if (i,j) in c)
            tot+=psi
            if 3<=j<=2*k-1: worst=min(worst,psi/ (abs(tt**(2*k+1)*hj)+1e-300))
            Xp=Xp@X@X
            if abs(hj)*tt**(2*k+1)<1e-14*abs(F)+1e-300 and j>2*k+1: break
        maxerr=max(maxerr,abs(tot-F)/max(abs(F),1e-12))
    return worst,maxerr
ts=[0.05,0.3,1,3,10,40]
for trial in range(12):
    nn=int(rng.integers(6,11)); G=nx.gnp_random_graph(nn,0.45,seed=int(rng.integers(1e9)))
    if not nx.is_connected(G) or nx.is_bipartite(G): continue
    for k in (2,3):
        w,e=check(G,k,ts)
        print(f"n={nn} m={G.number_of_edges()} k={k}: min Psi_j/scale (odd j<=2k-1) {w:.3e}, rel err of sum vs spectral F_k {e:.2e}")
# 4) integral representation vs direct f
G=nx.petersen_graph(); G.add_edge(0,2)
A=nx.to_numpy_array(G); d=A.sum(1); q=np.linalg.eigvalsh(np.diag(d)+A); mu=np.clip(np.linalg.eigvalsh(np.diag(d)-A),0,None)
for k,b in ((2,0.3),(3,0.7)):
    a=2*k+b; f=np.sum(q[q>1e-9]**a)-np.sum(mu[mu>1e-9]**a)
    F=lambda tt: np.sum(q**(2*k+1)/(q+tt))-np.sum(mu**(2*k+1)/(mu+tt))
    I=quad(lambda tt: tt**(b-1)*F(tt),0,1,limit=200)[0]+quad(lambda tt: tt**(b-1)*F(tt),1,np.inf,limit=200)[0]
    print(f"Petersen+edge alpha={a}: direct f={f:.10g}, integral={np.sin(np.pi*b)/np.pi*I:.10g}")
