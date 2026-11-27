# Ali–Husin–Nadeem (arXiv 2411.11850): the claimed ABC lower bound for trees with given Roman domination number fails for every n ≥ 11

Nov 26 2026, about 3:32 AM ET. Computer-checked, with an explicit family for every n ≥ 11 in exact arithmetic. Not posted anywhere.

## The paper

W. Ali, M. N. Husin, M. F. Nadeem, *Extremal Values of the Atom-Bond Connectivity Index for Trees with Given Roman Domination Numbers*, arXiv 2411.11850v1 (Oct 31 2024, math.GM). A record with a similar title, *Extremal Bounds of the Atom-Bond Connectivity Index in Trees with a Fixed Roman Domination Number*, appears in a citation index (ouci.dntb.gov.ua), so a journal version probably exists; that page did not load, so the published statements were not checked.

$\mathrm{ABC}(T)=\sum_{uv\in E}\sqrt{\frac{d_u+d_v-2}{d_ud_v}}$. Roman domination number $\Gamma_R$: least weight of $f:V\to\{0,1,2\}$ with every 0-vertex adjacent to a 2-vertex.

- Theorem 3.2: for every tree $T$ of order $n$,
$$\mathrm{ABC}(T)\ \ge\ \mho_{\min}(n,\Gamma_R)=\frac{n-1}{\sqrt2}+\Big\lceil\frac{2n}{3}\Big\rceil\Big(\frac34-\frac1{\sqrt2}\Big)+\Gamma_R\Big(\frac1{\sqrt2}-\frac34\Big).$$
- Theorem 3.4: equality iff $T=P_n$.
- Theorem 3.3 (upper bound) $\mho_{\max}=\sqrt{n-\Gamma_R+1}\sqrt{n-\Gamma_R}-(\Gamma_R-2)\big(\frac12-\frac3{\sqrt5}\big)$, equality iff star (Theorem 3.5).

Since $\frac34-\frac1{\sqrt2}\approx0.0429>0$, the lower bound is $\frac{n-1}{\sqrt2}+0.0429\,(\lceil 2n/3\rceil-\Gamma_R)$, which is at least $\mathrm{ABC}(P_n)$ whenever $\Gamma_R\le\lceil 2n/3\rceil$.

## Counterexamples

**Odd $n=2k+1\ge11$:** the spider $S(2^k)$ ($k$ legs of length 2). Every edge has an end of degree 2, so $\mathrm{ABC}=\frac{n-1}{\sqrt2}$ exactly. $\Gamma_R=k+2$ (2 on the centre, 1 on each leaf; a short argument shows nothing smaller works). Then
$$\mho_{\min}-\mathrm{ABC}=\Big(\frac34-\frac1{\sqrt2}\Big)\Big(\Big\lceil\frac{4k+2}{3}\Big\rceil-k-2\Big)>0\quad\text{for }k\ge5.$$

**Even $n=2k+4\ge14$:** the spider $S(3,2^k)$. Again $\mathrm{ABC}=\frac{n-1}{\sqrt2}$, and $\Gamma_R\le k+4$ (2 on the centre, 2 on the middle of the 3-leg, 1 on each other leaf), so the gap is at least $(\frac34-\frac1{\sqrt2})(\lceil\frac{4k+8}{3}\rceil-k-4)>0$ for $k\ge5$.

**$n=12$:** graph6 `KhD?K?@?K??@` (two adjacent degree-3 vertices, every leg of length at least 2): $\Gamma_R=8=\lceil 24/3\rceil$, $\mathrm{ABC}=\frac23+5\sqrt2\approx7.73773<\frac{11}{\sqrt2}\approx7.77817=\mho_{\min}$. It is smaller than the path itself, so Theorem 3.4 fails too.

Smallest case, $n=11$: $S(2,2,2,2,2)$ (`JhE?GC@_??_`), $\Gamma_R=7$, $\mathrm{ABC}=5\sqrt2\approx7.07107<\frac34+\frac92\sqrt2\approx7.11396$. For $n\le10$ the bound holds.

The gap grows like $0.0072\,n$ (for $S(2^k)$ it is $0.0429\,(\lceil\frac{4k+2}3\rceil-k-2)\approx0.0143\,k$), so the bound is off by more than any constant for large $n$.

## Why

Two slips. The proof uses $\Gamma_R\le\lceil 2n/3\rceil$ for every tree, which is false (the first tree with $\Gamma_R>\lceil 2n/3\rceil$ has 9 vertices). And it treats the path as the ABC-minimal tree, but trees with legs of length 2 tie with the path and trees with adjacent degree-3 vertices go below it (well known from the minimum-ABC tree literature).

## What still holds

- Upper bound (Theorems 3.3, 3.5): holds in all 109 pairs $(n,\Gamma_R)$ for every tree with $n\le18$.
- Same authors' first hyper-Zagreb bound (W. Ali, M. N. Husin, J. Prime Research in Math. 21(1) (2025) 49–54, Theorem 2.3: $HM_1(T)\ge\frac{50n}{3}-30-\Gamma_R$, equality iff $P_n$ with $3\mid n$): holds for every tree with $n\le16$, and the path is the only equality case (checked $n=6,9,12,15$). `code/hm.py`, `code/hm_eq.py`.

## Checks

- `code/exhaustive.py` (with `code/rd_lib.py`): all trees $n\le18$ (nauty gentreeg), Roman domination by tree DP, floating point. Output `results/exhaustive_n_le_18.txt`: the lower bound fails at $n=11,12$ and for several $\Gamma_R$ at every $n$ from 13 to 18 (24 pairs in all); the upper bound never fails.
- `code/verify_bruteforce.py`: second code path for the smallest cases; Roman domination by brute force over $\{0,1,2\}^n$ and ABC in exact sympy radicals. Output `results/smallest_cases_bruteforce_exact.txt`.
- `code/family.py`: builds $S(2^k)$ and $S(3,2^k)$ in networkx, checks tree and order, checks an explicit Roman dominating function (so $\Gamma_R$ is at most its weight, which is all the counterexample needs), and compares in exact sympy arithmetic for odd $n$ from 11 to 401 and even $n$ from 14 to 400 (390 cases, all below the bound). Output `results/family_exact.txt`.
- Graph files: `results/spider_S2222_2_n11.g6`, `results/tree_n12.g6`.

## Literature check

Searched Nov 26 for an erratum, a v2 or later work on ABC with Roman domination. Found none. The arXiv page lists only v1 with no journal reference.
