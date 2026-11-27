import sys, time, mpmath as mp
from verify import H_iv, exact_endpoints
def certify(M,mods,points,eps=1e-3):
    h0,h1,N=exact_endpoints(M,mods)
    print('N =',N,'(%d digits)'%len(str(N)))
    print('h(0) = m - C(N,2) =', 'negative' if h0<0 else 'NONNEG', '; h(1) = Sz - W =', 'positive' if h1>0 else 'NONPOS', '(exact integers)')
    signs=[]
    for a in points:
        t=time.time(); h,T=H_iv(mp.mpf(a),M,mods,eps)
        lo,hi=mp.mpf(h.a),mp.mpf(h.b)
        s=1 if lo>0 else (-1 if hi<0 else 0)
        rel=float(((lo+hi)/2)/mp.mpf(T.b))
        print('alpha=%s  h in [%s, %s]  sign %+d  h/(Sz+W) ~ %.4f  (%.1fs)'%(a,mp.nstr(lo,6),mp.nstr(hi,6),s,rel,time.time()-t),flush=True)
        signs.append(s)
    seq=[-1 if h0<0 else 1]+signs+[1 if h1>0 else -1]
    if 0 in signs: print('UNCERTIFIED'); return None
    ch=sum(1 for i in range(len(seq)-1) if seq[i]!=seq[i+1])
    print('sign sequence',seq,'=> at least',ch,'roots in (0,1)'); return ch
if __name__=='__main__':
    M=452014454960684759774448; mods=[(('KC', 9808035516924511672450855599381145452544), 0), (('MP', 26011999094376013062209536, 1063139732), 10533467376)]
    certify(M,mods,['0.3','0.65','0.85','0.97'])
