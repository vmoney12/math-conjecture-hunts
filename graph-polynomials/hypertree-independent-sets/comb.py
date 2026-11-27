# Galvin-Sharpe hypercomb C_{n,l}: l-uniform hyperpath e_1..e_n, an extra l-edge at each of the n-1 shared vertices,
# and one extra l-edge at a non-shared vertex of e_1 and of e_n. Strong independent sets = at most one vertex per edge.
# Exact transfer DP (python-flint), independent of the paper's recurrence; checks unimodality and log-concavity.
import sys, flint
X=flint.fmpz_poly([0,1])
def run(l, nmax, check_from=2, brute=False):
    one=flint.fmpz_poly([1]); w=one+(l-1)*X; pl=one+(l-2)*X
    K = w*pl + X                       # end edge minus its shared vertex
    f1 = X*w; f0 = w*K                  # f_1(s_1 chosen), f_1(s_1 not chosen), pendant at s_1 included
    out=[]
    for n in range(2,nmax+1):
        tot = f1*w + f0*K
        out.append((n,tot))
        f1, f0 = X*f0, w*(f1 + f0*pl)  # advance through an interior edge e_n
    return out
def check(p):
    c=[int(x) for x in p.coeffs()]
    d=len(c)-1; pk=c.index(max(c))
    uni = all(c[i]<=c[i+1] for i in range(pk)) and all(c[i]>=c[i+1] for i in range(pk,d))
    lcfail=[k for k in range(1,d) if c[k]*c[k]<c[k-1]*c[k+1]]
    return uni, lcfail, pk, d
if __name__=="__main__":
    l=int(sys.argv[1]); nmax=int(sys.argv[2])
    res=run(l,nmax); bad=0; lcbad=[]
    # verify the paper's recurrence C_n=(1+(l-1)x)((1+(l-2)x)C_{n-1}+xC_{n-2}) on our DP output
    one=flint.fmpz_poly([1]); rec_ok=all(res[i][1]==(one+(l-1)*X)*((one+(l-2)*X)*res[i-1][1]+X*res[i-2][1]) for i in range(2,len(res)))
    for n,p in res:
        uni,lcf,pk,d=check(p)
        if not uni: bad+=1; print("NOT UNIMODAL",l,n,flush=True)
        if lcf: lcbad.append((n,lcf[:5]))
    print(f"l={l} n=2..{nmax}: recurrence matches DP: {rec_ok}; non-unimodal: {bad}; non-log-concave n: {len(lcbad)} first {lcbad[:6]}",flush=True)
