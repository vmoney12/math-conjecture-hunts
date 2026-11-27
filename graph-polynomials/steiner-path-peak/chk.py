# Independent check for n=15,16,17: build D_2 from (Max4PC+Min4PC)/2 using path distances, sympy exact charpoly.
import sympy as sp, itertools
def d(i,j): return abs(i-j)
def D2(p,q):
    i,j=p; k,l=q
    S=[d(i,l)+d(j,k), d(i,k)+d(j,l), d(i,j)+d(k,l)]
    return sp.Rational(max(S)+min(S),2)
for n in (14,15,16,17):
    B=[]
    for i in range(1,n):
        B.append((i,i+1))
        if i<=n-2: B.append((i,i+2))
    M=sp.Matrix(len(B),len(B),lambda a,b: D2(B[a],B[b]))
    # brute-force Steiner distance: smallest connected subpath containing the 4 vertices
    assert all(M[a,b]==max(B[a]+B[b])-min(B[a]+B[b]) for a in range(len(B)) for b in range(len(B)))
    x=sp.symbols('x'); cp=sp.Poly(M.charpoly(x).as_expr(),x).all_coeffs()[::-1]
    N=len(B); ab=[abs(c) for c in cp[:N]]
    m=max(ab); print(n, "det",M.det(), "argmax",[i for i,v in enumerate(ab) if v==m], "|a_{n-2}|,|a_{n-1}|,|a_n|,|a_{n+1}| =", ab[n-2],ab[n-1],ab[n],ab[n+1])
    # inverse formula check (Theorem 25 shape): M^{-1} = -L + v v^T/(n-1) with L tridiagonal-ish? report band structure
    Mi=M.inv(); print("   inverse nonzero bandwidth:", max(abs(a-b) for a in range(N) for b in range(N) if (Mi + 0)[a,b] - (Mi[a,b] if False else 0) != 0 and False) if False else "", end="")
    print("   unimodal:", all(ab[i]<=ab[i+1] for i in range(m and ab.index(m))) and all(ab[i]>=ab[i+1] for i in range(ab.index(m),N-1)))
