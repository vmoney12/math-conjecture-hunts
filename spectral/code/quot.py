import numpy as np, math
def f44(di,mi,dj,mj):
    r=2*((di-1)**2+(dj-1)**2+mi*mj-di*dj)
    return -math.inf if r<0 else 2+math.sqrt(r)
def f46(di,mi,dj,mj):
    r=2*(di*di+dj*dj)-16*di*dj/(mi+mj)+4
    return -math.inf if r<0 else 2+math.sqrt(r)
def f47(di,mi,dj,mj):
    return (2*(di*di+dj*dj)-(mi-mj)**2)/(di+dj)
def f39(di,mi,dj,mj):
    r=2*(di*di+dj*dj)-4*(mi+mj)+4
    return -math.inf if r<0 else 2+math.sqrt(r)
def evalq(B,f):
    B=np.asarray(B,float); d=B.sum(1); m=(B@d)/d
    q=max(np.linalg.eigvals(np.diag(d)+B).real)
    mu=max(np.linalg.eigvals(np.diag(d)-B).real)
    best=-math.inf
    k=len(d)
    for i in range(k):
        for j in range(k):
            if B[i,j]>0: best=max(best,f(d[i],m[i],d[j],m[j]))
    return q,mu,best
if __name__=='__main__':
    B=[[0,2,0,1],[28,0,0,0],[0,0,0,7],[4,0,22,0]]
    print('bound47 control', evalq(B,f47))
    print('reg', evalq([[3]],f44), evalq([[3]],f46))
