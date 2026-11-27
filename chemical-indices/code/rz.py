import numpy as np, sys, math
sys.path.insert(0,'/home/user/ci'); from load import load
def parts(n):
    x=load(f'conn{n}.bin') if n<10 else load('conn10_*.bin')
    return x if isinstance(x,list) else [x]
res={}
for n in range(3,11):
    p=math.ceil((3*n-2)/4); q=(n+2)//4; bound1=p*math.sqrt(p*q)
    b2=math.sqrt(n-1)+2/n-2
    worst={k:(1e9,None) for k in ['A1','A2','A6']}; cnt={k:0 for k in worst}; v={k:0 for k in worst}; eq1=[]
    for a in parts(n):
        # A1: R*alpha <= p sqrt(pq)
        s=bound1-a['R']*a['ALPHA']; cnt['A1']+=len(a); v['A1']+=(s<-1e-9).sum()
        i=np.argmin(s); 
        if s[i]<worst['A1'][0]: worst['A1']=(s[i],a['g6'][i].decode())
        eq1+= [x.decode() for x in a['g6'][np.abs(s)<1e-9]]
        # A2: R - lbar >= sqrt(n-1)+2/n-2
        lbar=a['W']/(n*(n-1)/2); s=a['R']-lbar-b2; cnt['A2']+=len(a); v['A2']+=(s<-1e-9).sum()
        i=np.argmin(s)
        if s[i]<worst['A2'][0]: worst['A2']=(s[i],a['g6'][i].decode())
        # A6: triangle-free, n/lbar <= sqrt(M1)
        m=a['TRI']==0; sub=a[m]; s=np.sqrt(sub['M1'])-n/(sub['W']/(n*(n-1)/2)); cnt['A6']+=len(sub); v['A6']+=(s<-1e-9).sum()
        if len(s): 
            i=np.argmin(s)
            if s[i]<worst['A6'][0]: worst['A6']=(s[i],sub['g6'][i].decode())
    print(n, {k:(int(cnt[k]),int(v[k]),round(float(worst[k][0]),5),worst[k][1]) for k in worst}, 'A1 eq', eq1[:3])
