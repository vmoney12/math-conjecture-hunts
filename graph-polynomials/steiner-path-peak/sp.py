# Jana-Mahato-Sivasubramanian (arXiv 2407.03309) Conj 29/30: 2-Steiner distance matrix of P_n restricted to
# B=(e_1,f_1,e_2,...,f_{n-2},e_{n-1}), e_i={i,i+1}, f_j={j,j+2}. Entry = Steiner distance of the union = max-min on a path.
import sys, flint
def mat(n):
    B=[]
    for i in range(1,n):
        B.append((i,i+1))
        if i<=n-2: B.append((i,i+2))
    N=len(B); M=flint.fmpz_mat(N,N)
    for a in range(N):
        for b in range(N):
            s=B[a]+B[b]; M[a,b]=max(s)-min(s)
    return M,B
def coeffs(n):
    M,B=mat(n); cp=M.charpoly(); c=[int(cp[i]) for i in range(cp.degree()+1)]
    return M,c
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for n in range(lo,hi+1):
    M,c=coeffs(n); N=2*n-3
    assert len(c)==N+1 and c[N]==1
    ab=[abs(x) for x in c[:N]]            # indices 0..2n-4
    m=max(ab); peaks=[i for i,x in enumerate(ab) if x==m]
    conj30=-(n-1)*(n-2)*(2*n*n+6*n-15)//6
    chk=(abs(c[0])==n-1, ab[1]==4*n*n-14*n+13, ab[N-1]==3*n-5, M.det()==n-1 or M.det()==-(n-1))
    r_lo = ab[n-2]/ab[n-1]; r_hi = ab[n]/ab[n-1] if n<len(ab) else 0
    print(n, "peaks",peaks,"n-1=",n-1, "OK" if peaks==[n-1] else "FAIL", "a_{2n-5}",c[N-2], "conj30", conj30, "match" if c[N-2]==conj30 else "DIFF", "sanity",chk, f"nbr ratios {r_lo:.6f} {r_hi:.6f}", flush=True)
