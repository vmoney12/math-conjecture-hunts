import numpy as np
def dK_res(W,x,y):
    n=len(W); d=W.sum(1); m=d.sum()/2; Lc=np.diag(d)-W; Lp=np.linalg.pinv(Lc)
    dg=np.diag(Lp); R=dg[:,None]+dg[None,:]-2*Lp
    b=np.zeros(n); b[x]=1; b[y]=-1; u=Lp@b; U=(u[:,None]-u[None,:])**2
    dd=np.zeros(n); dd[x]=dd[y]=1
    S=0.5*(np.outer(d,d)*R).sum(); dS=0.5*((np.outer(dd,d)+np.outer(d,dd))*R - np.outer(d,d)*U).sum()
    return dS/(2*m)-S*2/(2*m)**2
def barbell(r,s):
    n=2*r+s; W=np.zeros((n,n)); W[:r,:r]=1; W[r+s:,r+s:]=1; np.fill_diagonal(W,0)
    ch=[r-1]+list(range(r,r+s))+[r+s]
    for a,b in zip(ch,ch[1:]): W[a,b]=W[b,a]=1
    return W
def path(n):
    W=np.zeros((n,n))
    for i in range(n-1): W[i,i+1]=W[i+1,i]=1
    return W
for n in [20,40,60,90,120,180]:
    best=(0,None)
    for r in range(2,n//2):
        s=n-2*r; W=barbell(r,s); v=dK_res(W,0,n-1)
        if v<best[0]: best=(v,r)
    p=dK_res(path(n),0,n-1)
    print(n,'path',f'{p:.1f}',f'p/n^3={p/n**3:.4f}','| barbell best r',best[1],f'{best[0]:.1f}',f'/n^3={best[0]/n**3:.4f}',f'/n^4={best[0]/n**4:.6f}')
