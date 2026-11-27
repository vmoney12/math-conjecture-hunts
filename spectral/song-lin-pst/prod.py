import numpy as np, scipy.linalg as sl, sys
np.set_printoptions(precision=3,suppress=True)
H0=np.array([[0,1j],[-1j,0]])          # oriented K2: arc 1->2
def Knn(N):
    A=np.zeros((2*N,2*N)); A[:N,N:]=1; A[N:,:N]=1; return A
for j in [1,2,3]:
    N=4*j; K=Knn(N); n=K.shape[0]
    H=np.kron(H0,np.eye(n))+np.kron(np.eye(2),K)
    assert np.allclose(H,H.conj().T)
    ev=np.unique(np.round(np.linalg.eigvalsh(H),9))
    U=sl.expm(-1j*np.pi/2*H)
    x=0; u=x; v=n+x   # vertices (1,x) and (2,x)
    print(f"j={j}: {2*n} vertices, H[u,v]={H[u,v]}, distinct eigenvalues {ev}")
    print("  |U(pi/2)_{v,u}|=%.15f  |U(pi/2)_{u,v}|=%.15f  U e_u - (-e_v) max err %.2e  U e_v - e_u max err %.2e"%(abs(U[v,u]),abs(U[u,v]),np.abs(U[:,u]+np.eye(2*n)[:,v]).max(),np.abs(U[:,v]-np.eye(2*n)[:,u]).max()))
    # first time of PST in each direction
    ts=np.linspace(0,np.pi,20001)[1:]
    f=[abs(sl.expm(-1j*t*H)[v,u]) for t in ts[::100]]
    print("  max |U(t)_{v,u}| on a grid of (0,pi):", max(f), "at t/pi =", ts[::100][int(np.argmax(f))]/np.pi)
