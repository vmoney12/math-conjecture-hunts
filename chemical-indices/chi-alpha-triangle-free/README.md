# General sum-connectivity of triangle-free graphs with minimum degree k: the conjecture fails for k ≥ 5

Nov 25, 2026. Computer search plus a short proof. Nothing has been posted or submitted anywhere.

## The conjecture

$\chi_\alpha(G)=\sum_{uv\in E}(d_u+d_v)^\alpha$. Let $\beta_0\approx-0.817$ be the root of $5\cdot4^x=6\cdot5^x$, so $\beta_0=-\ln(6/5)/\ln(5/4)=-0.8170594925\ldots$

Posed by I. Tomescu, "2-Connected graphs with minimum general sum-connectivity index", *Discrete Appl. Math.* 178 (2014) 135–141, DOI 10.1016/j.dam.2014.06.023. Tomescu restates it in *ROMAI J.* 10(2) (2014) 45–51:

> Let n, k ∈ N, n ≥ 4, k ≤ n/2 and −1 ≤ α < β0. Then for any triangle-free graph of order n with δ(G) ≥ k ≥ 2 we have χα(G) ≥ k(n − k)n^α with equality if and only if G = K_{k,n−k}.

It is Conjecture 154 in A. Ali, L. Zhong, I. Gutman, *MATCH Commun. Math. Comput. Chem.* 81 (2019) 249–311:

> If −1 ≤ α < β0 ≈ −0.817 and 2 ≤ k ≤ n/2, then among connected triangle-free n-vertex graphs with minimum degree at least k, the complete bipartite graph K_{k,n−k} is the unique graph with minimum χα value, where β0 is the unique root of 5 · 4^x = 6 · 5^x.

Proved cases: $k=2$ (Tomescu), $\alpha=-1$ (Chang–Zhu 2012), and whenever $m\ge k(n-k)$ (survey, after Conj. 154).

## Counterexample

$n=12$, $k=5$, $\alpha=-5/6$ (note $-1<-5/6<\beta_0$).

$G_5=K_{6,6}$ minus a perfect matching: connected, bipartite (so triangle-free), 5-regular, 30 edges, every edge of type $(5,5)$.

- $\chi_\alpha(G_5)=30\cdot10^{\alpha}$
- $\chi_\alpha(K_{5,7})=35\cdot12^{\alpha}$

$30\cdot10^{\alpha}<35\cdot12^{\alpha}\iff \tfrac67<(1.2)^{\alpha}$. At $\alpha=-5/6$ raise both sides to the 6th power: this is $6^6\cdot12^5<7^6\cdot10^5$, i.e. $11{,}609{,}505{,}792<11{,}764{,}900{,}000$. True. Numerically $\chi_{-5/6}(G_5)\approx4.40340$ and $\chi_{-5/6}(K_{5,7})\approx4.41317$.

So $K_{5,7}$ is not the minimizer. The inequality holds for every $\alpha\in(-0.84549,\ \beta_0)$.

$G_5$ is also 5-connected and 5-edge-connected (checked with networkx), so the $k$-connected version that Tomescu derives from the conjecture (ROMAI J., after Cor. 4.2) fails the same way. The same holds for every $G_k$: it is $k$-connected and $k$-edge-connected for $3\le k\le7$, checked.

## The general family

$G_k=K_{k+1,k+1}$ minus a perfect matching has $n=2k+2$, minimum degree $k$ (so $k=n/2-1\le n/2$), and $k(k+1)$ edges of type $(k,k)$:
$$\chi_\alpha(G_k)=k(k+1)(2k)^\alpha,\qquad \chi_\alpha(K_{k,k+2})=k(k+2)(2k+2)^\alpha.$$
$G_k$ is smaller exactly when $\alpha>-c_k$, where $c_k=\dfrac{\ln\frac{k+2}{k+1}}{\ln\frac{k+1}{k}}$.

| k | 4 | 5 | 6 | 7 | 8 | 10 | 20 | 100 |
|---|---|---|---|---|---|---|---|---|
| $c_k$ | 0.81706 | 0.84549 | 0.86624 | 0.88206 | 0.89453 | 0.91293 | 0.95347 | 0.99015 |

$c_4=-\beta_0$ exactly: the threshold $\beta_0$ in the conjecture is the point where $K_{4,6}$ and $G_4$ tie. But $c_k$ increases with $k$ and tends to 1, so for every $\alpha$ in $(-1,\beta_0)$ there is a $k$ where the conjecture fails. For example: $\alpha=-0.82$ fails from $k=5$ ($n=12$), $\alpha=-0.85$ from $k=6$ ($n=14$), $\alpha=-0.9$ from $k=9$ ($n=20$), $\alpha=-0.95$ from $k=19$ ($n=40$). Only $\alpha=-1$ survives this family: there $(k+1)^2>k(k+2)$, so $K_{k,k+2}$ wins.

## Exhaustive search

All connected triangle-free graphs with minimum degree at least $k$ (`nauty-geng -c -t -dk`), at $\alpha\in\{-1,-0.95,-0.9,-0.85,-5/6,-0.82\}$:

| n | k | graphs | result |
|---|---|---|---|
| 8–14 | 3 | up to 29.1 million (n=14) | $K_{3,n-3}$ unique minimizer |
| 10–14 | 4 | up to 169,168 | $K_{4,n-4}$ unique minimizer |
| 15 | 4 | 9,426,008 | $K_{4,11}$ unique minimizer (at all six $\alpha$, plus $-0.83$) |
| 10, 11, 13 | 5 | ≤ 21 | $K_{5,n-5}$ unique minimizer |
| 12 | 5 | 8 | fails at $\alpha=-5/6$ and $-0.82$: minimizer is $G_5$ |
| 12, 13 | 6 | 1 | only $K_{6,6}$, $K_{6,7}$ exist |
| 14 | 6 | 9 | fails at $\alpha=-0.85,-5/6,-0.82$: minimizer is $G_6$ |

## Verification

- **Path 1:** `tf.c` (C, double precision) reads every graph from `nauty-geng` and computes $\chi_\alpha$.
- **Path 2:** networkx rebuilds the graphs found, checks connectivity, triangle-freeness, minimum degree and isomorphism to $K_{k+1,k+1}$ minus a perfect matching, and recomputes $\chi_\alpha$ in 50-digit interval arithmetic. $\chi_\alpha(K_{k,n-k})-\chi_\alpha(G_k)$ is certified positive for $(k,\alpha)=(5,-5/6),(5,-0.82),(6,-0.85),(6,-5/6),(6,-0.82)$.
- **By hand:** the $k=5$ case reduces to the integer comparison above.
- **Lean:** not done (no Lean/Mathlib here); the key step is one integer inequality.

## Is it still open?

Checked Nov 25, 2026. Read the survey's statement (Conj. 154, Thms 152–153), Tomescu's ROMAI J. restatement, and the papers citing Tomescu's DAM 178 paper (12 on OpenAlex, 13 on Semantic Scholar, by title), plus nearby papers by Ali–Ahmed–Du–Gao–Malik (IEEE Access 2019), Gerbner (arXiv 2402.13403), Sun–Gao–Du–Xu (Filomat 2018), Tomescu (EJGTA 2016), Tomescu–Arshad–Jamil (Filomat 2015), Jamil–Tomescu–Imran (2020), Swartz–Vetrík (2025). None proves, disproves or restricts the conjecture, and none mentions $K_{k+1,k+1}$ minus a perfect matching or a $k$-dependent threshold. Not read: the DAM 178 full text (paywalled) and the survey's pages after Theorem 158.

Both versions are refuted by $G_5$: it is connected, triangle-free, has $n=12\ge4$, $\delta=5=k\le n/2$, and $-1\le-5/6<\beta_0$.

## What is still open

- $\alpha=-1$ is proved. For each $k\ge5$ the conjecture could still hold for $\alpha\in[-1,-c_k)$; the corrected statement would be "for $-1\le\alpha<-c_k$" if no other graph does better. The exhaustive data above is consistent with that.
- $k=3,4$: the family does not break it ($c_3,c_4\le0.817$), and exhaustive search to $n=14$ finds no failure.

## Files

- `graphs.md`: the graphs.
- `tf.c`: the exhaustive search (`nauty-geng -c -t -dK -q N | ./tf K`).
