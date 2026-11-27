# Xie–Xu Conjecture 4.1: dependence polynomials are ultra log-concave

Source: arXiv 2408.09152, Conjecture 4.1.

$D(G,x)=\sum_k d_k x^k$, where $d_k=\binom nk-i_k$ counts the dependent $k$-subsets of $V(G)$. The conjecture says $d_k^2\binom n{k-1}\binom n{k+1}\ge d_{k-1}d_{k+1}\binom nk^2$ for every $k$.

## Result: holds for every graph up to 11 vertices

- `dep.c` reads graph6 from nauty-geng, counts independent sets of each size with an incremental bitmask, and checks the inequality in exact `__int128` arithmetic.
- Run: `nauty-geng -q 11 $r/6 | nice ./dep` for $r=0..5$ (about 6 minutes per half on 3 cores). Outputs in `runs/`.
- $n=11$: 1,018,997,864 graphs (matches OEIS A000088), 0 failures.
- Smallest nontrivial ratio LHS/RHS, over $k$ with $d_{k+1}<\binom n{k+1}$: 1.0286 ($n=8$), 1.0208 (9), 1.0159 (10), 1.0125 (11).
- `fam.py`: exact `Fraction` check of $H$ plus isolated vertices up to $n=800$ for small $H$; always strictly above 1, margin shrinking polynomially.

No counterexample. Not relayed.
