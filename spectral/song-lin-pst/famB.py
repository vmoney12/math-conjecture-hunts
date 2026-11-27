import numpy as np, scipy.linalg as sl, sympy as sp
# exact base: triangle 0-1 undirected, 0-2 undirected, arc 1->2
I=sp.I; H=sp.Matrix([[0,1,1],[1,0,I],[1,-I,0]])
x=sp.symbols('x'); print('base charpoly', sp.factor(H.charpoly(x).as_expr()))
print('H^3-3H =', sp.simplify(H**3-3*H))
t=2*sp.pi/(3*sp.sqrt(3))
def U(t): return sp.simplify(sp.eye(3)+(sp.cos(sp.sqrt(3)*t)-1)*H**2/3 - I*sp.sin(sp.sqrt(3)*t)*H/sp.sqrt(3))
print('U(tau) =',U(t)); print('U(2tau)=',U(2*t))
print('|U(s)_{1,0}|^2 =',sp.simplify(sp.expand((U(sp.Symbol('s',real=True))[1,0]*sp.conjugate(U(sp.Symbol('s',real=True))[1,0])))))
# numeric product with K_{3j,9j}
Hn=np.array(H.evalf(),dtype=complex)
def Kab(a,b):
    A=np.zeros((a+b,a+b)); A[:a,a:]=1; A[a:,:a]=1; return A
tau=2*np.pi/(3*np.sqrt(3))
for j in [1,2]:
    K=Kab(3*j,9*j); m=K.shape[0]
    P=np.kron(Hn,np.eye(m))+np.kron(np.eye(3),K)
    ev=np.unique(np.round(np.linalg.eigvalsh(P),8))
    for xv in [0,m-1]:
        u=0*m+xv; v=1*m+xv
        Ut=sl.expm(-1j*tau*P); U2=sl.expm(-1j*2*tau*P)
        ts=np.linspace(1e-3,2*tau,4000)
        f01=[abs(sl.expm(-1j*s*P)[v,u]) for s in ts[::40]]; f10=[abs(sl.expm(-1j*s*P)[u,v]) for s in ts[::40]]
        print(f"j={j} ({3*m} vertices) x={xv}: H[u,v]={P[u,v]:.0f}, |U(tau)[v,u]|={abs(Ut[v,u]):.15f}, |U(tau)[u,v]|={abs(Ut[u,v]):.3f}, |U(2tau)[u,v]|={abs(U2[u,v]):.15f}; grid max u->v {max(f01):.6f} first near t/tau={ts[::40][int(np.argmax(np.array(f01)>0.999999))]/tau:.3f}; v->u first near t/tau={ts[::40][int(np.argmax(np.array(f10)>0.999999))]/tau:.3f}")
    print('  distinct eigenvalues',ev)
