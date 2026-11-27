import numpy as np
from gen import mod_info
GL_x,GL_w=np.polynomial.legendre.leggauss(64)
def psum(n,al):
    """sum_{t=1}^n t^al for each al (vector); n int >=0"""
    al=np.asarray(al,float)
    if n<=0: return np.zeros_like(al)
    n0=min(n,400); t=np.arange(1,n0+1,dtype=float)
    s=(t[None,:]**al[:,None]).sum(1)
    if n>n0:
        a=n0+1.0; b=float(n)
        f=lambda x: x**al; fp=lambda x: al*x**(al-1)
        s=s+(b**(al+1)-a**(al+1))/(al+1)+(f(a)+f(b))/2+(fp(b)-fp(a))/12
    return s
def seg_sum(j0,j1,cL,cR,al):
    """sum_{j=j0}^{j1} ((j+cL)(cR-j))^al ; cL,cR exact ints"""
    if j1<j0: return np.zeros_like(al)
    if j1-j0<200:
        v=np.array([np.log(float(j+cL))+np.log(float(cR-j)) for j in range(j0,j1+1)])
        return (np.exp(np.outer(al,v))).sum(1)
    # split into geometric pieces toward both ends for accuracy
    out=np.zeros_like(al)
    edges=[j0]
    L=j1-j0+1; k=1
    while k<L/2: edges.append(j0+k); k*=2
    k=1; tail=[]
    while k<L/2: tail.append(j1+1-k); k*=2
    edges=sorted(set(edges+tail+[j1+1]))
    for a0,b0 in zip(edges[:-1],edges[1:]):
        if b0-a0<=64:
            v=np.array([np.log(float(j+cL))+np.log(float(cR-j)) for j in range(a0,b0)])
            out+=np.exp(np.outer(al,v)).sum(1); continue
        wid=float(b0-a0)
        y=(GL_x+1)/2*wid-0.5; w=GL_w*wid/2
        v=np.log(float(a0+cL)+y)+np.log(float(cR-a0)-y)
        out+=(np.exp(np.outer(al,v))*w).sum(1)
    return out
def H(al,M,mods):
    al=np.asarray(al,float)
    info=[(mod_info(T),p) for T,p in mods]; S=sum(I['s'] for I,p in info); Ni=M+1+S; N=float(Ni)
    pos=np.zeros_like(al); neg=np.zeros_like(al); m=float(M)
    for I,p in info:
        for b,v in I['ed'].items(): pos+=v*float(b)**al
        pos+=I['s']*float(Ni-I['s']+I['nu'])**al; m+=I['me']+I['s']; neg+=I['ne']*2.0**al
    # path edges in segments
    ps=sorted(p for I,p in info); cut=[0]+[p for p in ps]+[M]
    ss={p:I['s'] for I,p in info}
    acc=0; j=0
    bounds=sorted(set([p for p in ps if p<M]))
    start=0
    for p in bounds+[M]:
        # j in [start, p-1] have L=j+1+acc ; then at j=p the module at p joins
        pos+=seg_sum(start,p-1,1+acc,Ni-1-acc,al)
        if p<M:
            acc+=ss[p]; pos+=seg_sum(p,p,1+acc,Ni-1-acc,al); start=p+1
    neg+=m
    for a in range(len(info)):
        for b in range(a+1,len(info)):
            neg+=info[a][0]['s']*info[b][0]['s']*(abs(info[a][1]-info[b][1])+2.0)**al
    for I,p in info:
        neg+=I['s']*(psum(p+1,al)-1+psum(M-p+1,al)-1)
    neg+=(M+1)*(psum(M,al)-1)-(psum_shift(M,al)-1)
    return pos-neg,pos+neg
def psum_shift(n,al): return psum(n,np.asarray(al)+1)
def score(g,al):
    """max theta s.t. exists s0<s1<s2<s3 with g>=th,<=-th,>=th,<=-th"""
    lo,hi=0.0,1.0
    for _ in range(40):
        th=(lo+hi)/2; need=[1,-1,1,-1]; k=0
        for v in g:
            if k<4 and need[k]*v>=th: k+=1
        if k==4: lo=th
        else: hi=th
    return lo
if __name__=='__main__':
    from gen import exact
    import mpmath as mp
    M=300; mods=[(('KC',400),0),(('MP',30,5),120)]
    al=np.linspace(0.01,0.99,9)
    h,t=H(al,M,mods)
    c,N=exact(M,mods)
    mp.mp.dps=40
    he=[float(mp.fsum(v*mp.power(b,a) for b,v in c.items())) for a in al]
    print(np.max(np.abs(h-np.array(he))/t))
    M=5000; mods=[(('KC',4000),0),(('MP',30,5),1200)]
    h,t=H(al,M,mods); c,N=exact(M,mods)
    he=[float(mp.fsum(v*mp.power(b,a) for b,v in c.items())) for a in al]
    print(np.max(np.abs(h-np.array(he))/t))
def soft(g,pattern=(1,-1,1,-1)):
    """max over s0<s1<..<s_{k-1} of min_k pattern[k]*g(s_k), via DP; may be negative"""
    best=[-np.inf]*len(pattern)
    for v in g:
        for k in range(len(pattern)-1,-1,-1):
            cand=pattern[k]*v if k==0 else min(best[k-1],pattern[k]*v)
            if cand>best[k]: best[k]=cand
    return best[-1]
