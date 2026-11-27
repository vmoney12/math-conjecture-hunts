# For fixed q, explore effective edge interactions y_G(q) = a/b of two-terminal series-parallel graphs.
# edge y=0; parallel y1*y2; series f(f(y1)f(y2)), f(y)=1+q/(y-1) (an involution). Zero of G <=> y_G = 1-q.
# If some reachable |y|>1 (with y not locally constant), zeros accumulate at q (Bencs-Huijben-Regts, Thm 5 type argument).
import numpy as np, sys
def f(q,y): return 1+q/(y-1)
def explore(q,rounds=8,K=400,seed=0):
    rng=np.random.default_rng(seed)
    V=np.array([0j]); best=0; bestx=0; mind=np.inf
    for r in range(rounds):
        S=V if len(V)<=K else np.concatenate([V[np.argsort(-np.abs(V))[:K//4]], V[np.argsort(-np.abs(f(q,V)))[:K//4]],
            V[np.argsort(np.abs(V-(1-q)))[:K//4]], rng.choice(V,K//4,replace=False)])
        A=S[:,None]; B=S[None,:]
        P=(A*B).ravel(); X=f(q,A)*f(q,B); Ser=f(q,X).ravel()
        W=np.concatenate([V,P,Ser]); W=W[np.isfinite(W)]
        key=np.round(W.real*1e9)+1j*np.round(W.imag*1e9)
        _,idx=np.unique(key,return_index=True); V=W[idx]
        best=max(best,np.abs(V).max()); bestx=max(bestx,np.abs(f(q,V[np.abs(V-1)>1e-12])).max())
        d=np.abs(V-(1-q)); mind=min(mind,d.min()/abs(1-q))
        if len(V)>20000: V=np.concatenate([V[np.argsort(-np.abs(V))[:5000]],V[np.argsort(np.abs(V-(1-q)))[:5000]],rng.choice(V,10000,replace=False)])
    return best,bestx,mind,len(V)
if __name__=='__main__':
    for r in map(float,sys.argv[1:]):
        out=[]
        for th in np.linspace(0,np.pi,25):
            q=1+r*np.exp(1j*th)
            b,bx,md,n=explore(q)
            out.append((round(th/np.pi,3),round(b,4),round(bx,3),round(md,4)))
        print('r',r,'(theta/pi, max|y|, max|x|, min|y-(1-q)|/|1-q|):'); print(out,flush=True)
