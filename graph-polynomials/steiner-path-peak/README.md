# Jana–Mahato–Sivasubramanian, arXiv 2407.03309 (Comput. Appl. Math. 44 (2025) 223), Conjectures 29 and 30

$\mathfrak D_{P_n}=\mathfrak D_2(P_n)[B,B]$, the 2-Steiner distance matrix of the path restricted to $B=(e_1,f_1,e_2,\dots,f_{n-2},e_{n-1})$, $e_i=\{i,i+1\}$, $f_j=\{j,j+2\}$; entry = number of edges of the smallest subpath containing the four vertices. $\operatorname{CharPoly}(x)=\det(xI-\mathfrak D_{P_n})=\sum_{i=0}^{2n-3}a_ix^i$.

## Conjecture 29 (peak of $|a_i|$, $0\le i\le 2n-4$, is at $i=n-1$ for $n>5$): FALSE from $n=16$, but already found by others

- Exact (python-flint) and independent (sympy, matrix built from $(\mathrm{Max4PC}+\mathrm{Min4PC})/2$): peak at $n-1$ for $6\le n\le15$, at $n$ for $16\le n\le24$, then drifts up ($n+1$ from 25, $n+2$ from 35, ..., 164 at $n=150$).
- $n=16$: $|a_{15}|=939{,}602{,}445{,}008<|a_{16}|=956{,}326{,}515{,}118$.
- The authors checked only $5<n<15$.
- The same $n=16$ counterexample, with the same two numbers, is in a public GitHub issue opened Oct 19, 2026 (the-omega-institute/trureturing #19152). So not new; not relayed.
- Sanity checks that our matrix is theirs: $\det=n-1$, $|a_0|=n-1$, $|a_1|=4n^2-14n+13$, $|a_{2n-4}|=3n-5$ (their Theorem 28 proof), peak $n-1$ on their range, and Conjecture 30 below.
- Unimodality (their Theorem 5) and the bound $\ell\le\lfloor 7n/5\rfloor$ (Theorem 28) hold in every case computed.

## Conjecture 30 ($a_{2n-5}=-\tfrac16(n-1)(n-2)(2n^2+6n-15)$): TRUE, short proof

$a_{2n-5}=e_2(\text{eigenvalues})=\tfrac12\big((\operatorname{tr}\mathfrak D)^2-\sum_{a,b}\mathfrak D_{ab}^2\big)$, $\operatorname{tr}=3n-5$. Every entry depends only on the index difference $d$ ($|d|+1$ for $e$–$e$, $|d|+2$ for $f$–$f$, $\max(d+1,2)-\min(d,0)$ for $e_i$–$f_j$), so the sum of squares is a Faulhaber sum; `c30proof.py` does it symbolically and gets exactly the conjectured polynomial (also checked numerically for $3\le n\le150$).
