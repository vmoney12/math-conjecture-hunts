# Rigorous sign certification of h(alpha) = Sz^alpha - W^alpha for the modules-on-a-path family,
# using mpmath interval arithmetic and piecewise bounds on the long sums (no approximation).
import mpmath as mp
from mpmath import iv
from gen import mod_info
iv.prec=256
def P(x): return iv.mpf(x)
def pw(b,a): return iv.exp(a*iv.log(P(b)))  # b^a for b>=1 exact int, a interval
def geo_breaks(lo,hi,eps):
    """integers lo<=x<=hi+1 where x is a breakpoint so that on [x_k, x_{k+1}) values grow by <= (1+eps)"""
    out=[lo]; x=lo
    while x<=hi:
        nx=max(x+1,int(x*(1+eps)))
        out.append(min(nx,hi+1)); x=nx
    return out
def powsum(a0,b0,al,eps):
    """sum_{t=a0}^{b0} t^al, al>=0, t>=1 : interval"""
    if b0<a0: return P(0)
    s=P(0); br=geo_breaks(a0,b0,eps)
    for u,v in zip(br[:-1],br[1:]):
        cnt=v-u; lo=pw(u,al); hi=pw(v-1,al)
        s+=P(cnt)*iv.mpf([lo.a,hi.b])
    return s
def wpowsum(M,al,eps):
    """sum_{d=2}^{M} (M+1-d) d^al"""
    if M<2: return P(0)
    s=P(0); br=geo_breaks(2,M,eps)
    for u,v in zip(br[:-1],br[1:]):
        # sum_{d=u}^{v-1} (M+1-d) exact
        w=(v-u)*(M+1)-((v-1)*v//2-(u-1)*u//2)
        lo=pw(u,al); hi=pw(v-1,al); s+=P(w)*iv.mpf([lo.a,hi.b])
    return s
def segsum(j0,j1,cL,cR,al,eps):
    """sum_{j=j0}^{j1} ((j+cL)(cR-j))^al ; q(j)=(j+cL)(cR-j) concave in j"""
    if j1<j0: return P(0)
    br=set([j0,j1+1])
    # geometric in (j+cL)
    for x in geo_breaks(j0+cL,j1+cL,eps): br.add(x-cL)
    # geometric in (cR-j): y=cR-j from cR-j1 .. cR-j0
    for y in geo_breaks(cR-j1,cR-j0,eps): br.add(cR-y+1)
    br=sorted(b for b in br if j0<=b<=j1+1)
    s=P(0)
    for u,v in zip(br[:-1],br[1:]):
        a,b=u,v-1
        qa=(a+cL)*(cR-a); qb=(b+cL)*(cR-b)
        jv=(cR-cL)//2; cands=[qa,qb]
        for j in (jv,jv+1):
            if a<=j<=b: cands.append((j+cL)*(cR-j))
        qmin=min(qa,qb); qmax=max(cands)
        s+=P(v-u)*iv.mpf([pw(qmin,al).a,pw(qmax,al).b])
    return s
def H_iv(al,M,mods,eps=1e-3):
    al=iv.mpf(al)
    info=[(mod_info(T),p) for T,p in mods]; S=sum(I['s'] for I,p in info); Ni=M+1+S
    pos=P(0); neg=P(0); m=M
    for I,p in info:
        for b,v in I['ed'].items(): pos+=P(v)*pw(b,al)
        pos+=P(I['s'])*pw(Ni-I['s']+I['nu'],al); m+=I['me']+I['s']; neg+=P(I['ne'])*pw(2,al)
    ss={p:I['s'] for I,p in info}; acc=0; start=0
    for p in sorted(set(p for I,p in info if p<M))+[M]:
        pos+=segsum(start,p-1,1+acc,Ni-1-acc,al,eps)
        if p<M:
            acc+=ss[p]; pos+=segsum(p,p,1+acc,Ni-1-acc,al,eps); start=p+1
    neg+=P(m)
    for a in range(len(info)):
        for b in range(a+1,len(info)):
            neg+=P(info[a][0]['s']*info[b][0]['s'])*pw(abs(info[a][1]-info[b][1])+2,al)
    for I,p in info:
        neg+=P(I['s'])*(powsum(2,p+1,al,eps)+powsum(2,M-p+1,al,eps))
    neg+=wpowsum(M,al,eps)
    return pos-neg, pos+neg
def exact_endpoints(M,mods):
    """exact integers h(0)=m-C(N,2) and h(1)=Sz-W"""
    info=[(mod_info(T),p) for T,p in mods]; S=sum(I['s'] for I,p in info); N=M+1+S
    m=M+sum(I['me']+I['s'] for I,p in info); h0=m-N*(N-1)//2
    Sz=0
    for I,p in info:
        Sz+=sum(b*v for b,v in I['ed'].items())+I['s']*(N-I['s']+I['nu'])
    def seg1(j0,j1,cL,cR):
        if j1<j0: return 0
        # sum (j+cL)(cR-j) = sum (-j^2 + (cR-cL) j + cL cR)
        def S1(n): return n*(n+1)//2
        def S2(n): return n*(n+1)*(2*n+1)//6
        s1=S1(j1)-S1(j0-1); s2=S2(j1)-S2(j0-1); cnt=j1-j0+1
        return -s2+(cR-cL)*s1+cL*cR*cnt
    ss={p:I['s'] for I,p in info}; acc=0; start=0
    for p in sorted(set(p for I,p in info if p<M))+[M]:
        Sz+=seg1(start,p-1,1+acc,N-1-acc)
        if p<M:
            acc+=ss[p]; Sz+=seg1(p,p,1+acc,N-1-acc); start=p+1
    W=m+sum(I['ne']*2 for I,p in info)
    for a in range(len(info)):
        for b in range(a+1,len(info)):
            W+=info[a][0]['s']*info[b][0]['s']*(abs(info[a][1]-info[b][1])+2)
    def T(a,b): return (b*(b+1)-(a-1)*a)//2 if b>=a else 0
    for I,p in info: W+=I['s']*(T(2,p+1)+T(2,M-p+1))
    W+=sum_w(M)
    return h0, Sz-W, N
def sum_w(M):
    # sum_{d=2}^{M} (M+1-d) d
    if M<2: return 0
    s1=M*(M+1)//2-1; s2=M*(M+1)*(2*M+1)//6-1
    return (M+1)*s1-s2
if __name__=='__main__':
    # self-test against exact small cases
    from gen import exact
    import random
    mp.mp.dps=120
    for trial in range(6):
        M=random.randint(30,300); mods=[(('KC',random.randint(6,200)),0),(('MP',random.randint(2,30),random.randint(1,9)),random.randint(0,M))]
        c,N=exact(M,mods)
        for a in ['0.17','0.5','0.93']:
            he=mp.fsum(v*mp.power(b,mp.mpf(a)) for b,v in c.items())
            hi,_=H_iv(mp.mpf(a),M,mods,eps=1e-2)
            ok=hi.a<=he<=hi.b
            print(M,mods,a,'contains exact' if ok else 'FAIL', mp.nstr(he,8), mp.nstr(hi.a,8), mp.nstr(hi.b,8))
        h0,h1,N=exact_endpoints(M,mods)
        print('  h0',h0==sum(v for b,v in c.items()),'h1',h1==sum(v*b for b,v in c.items()))
