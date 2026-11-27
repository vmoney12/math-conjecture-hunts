# Graovac–Ghorbani index: four open questions checked by computer (no counterexample)

Nov 26, 2026, about 1:35 AM ET, extended about 1:50 AM ET (Δ = 3 to n = 18, Δ = 4 to n = 13). Nothing posted anywhere.

$$ABC_{GG}(G)=\sum_{uv\in E}\sqrt{\frac{n_u+n_v-2}{n_u\,n_v}},$$
where $n_u$ counts vertices strictly closer to $u$ than to $v$. `code/gg.c` reads graph6 from nauty's geng and keeps the max and min per edge count. It was checked against networkx on 23 random graphs, and the n = 20 values below were rechecked with networkx.

## 1. Pacheco–de Lima–Oliveira, Conjecture 5.1 (bicyclic lower bound): HELD

Source: arXiv 2005.02141 (MATCH 86 (2021) 429–448). For bicyclic $G$ of order $n\ge9$:
- odd $n$: $ABC_{GG}\ge 2(n+1)\sqrt{(n-2)/(n^2-1)}$, equality only at $\theta(2,2,n-3)$;
- even $n$: $ABC_{GG}\ge \tfrac6n\sqrt{n-2}+2(n-2)\sqrt{1/(n+2)}$, equality only at $\theta(3,3,n-5)$.

Checked: every connected bicyclic graph for $9\le n\le18$ (30,134,509 at $n=18$, `results/bic_n.txt`): the minimum equals the formula and has one minimiser. Every pendant-free bicyclic graph (theta, figure-eight and dumbbell shapes, `code/theta.c`) for $n\le90$ (`results/theta_31_90.txt`): the minimum is the conjectured graph, difference below $4\times10^{-14}$.

In print: Song–Liu–Ou–Cui (MATCH 91 (2024) 513–532) settled the upper-bound half (Conj. 5.2) only. No proof of the lower bound found.

## 2. Dimitrov–Ikica–Škrekovski, Conjecture 4.1 (max with max degree Δ is (almost) Δ-regular): HELD in the usual sense

Source: arXiv 1609.01406 (Appl. Math. Comput. 293 (2017) 370–376): "Let G be a graph with maximal GG index amongst all graphs on n ≫ Δ vertices. Then G is an (almost) Δ-regular graph."

- Δ = 3, every connected graph $n\le18$ (`results/d3_n.txt`; 72.6 million at $n=18$): every maximum has all degrees 2 or 3, so it is almost cubic in the sense max degree − min degree ≤ 1. At $n=18$ the maximum (17.6191) has four degree-2 vertices; the best cubic graph gets 16.4766.
- Δ = 4, $n\le13$ (`results/d4_n.txt`; 68.5 million at $n=13$): the maxima are 4-regular for $n\le11$. At $n=12$ and $n=13$ the maximum has two degree-3 vertices (16.1798 vs 15.9723 for the best 4-regular graph at $n=12$; 17.2771 vs 17.0042 at $n=13$).
- Δ = 3, $n=20$: all 510,489 cubic graphs (`results/cub_20.txt`) top out at 18.9657; annealing (`code/sa.c`, `results/sa.txt`) finds a graph with two degree-2 vertices at 19.6096. Same pattern at $n=24$ (23.354 vs 22.975). At $n=30$ the best found is cubic (29.035), and local search from it finds nothing better.

So if "almost regular" means "regular, or one vertex of lower degree", the statement fails for Δ = 3 at $n=10,11,12,15,16,18,20,24$ and for Δ = 4 at $n=12,13$. The paper does not define the term and asks for $n\gg\Delta$, so these are small-$n$ exceptions, not a counterexample.

## 3. Same paper, Conjecture 4.2 (min is the cycle): HELD

Among connected graphs with max degree 3, the cycle is the unique minimum for $8\le n\le18$; the path wins at $n=6,7$. With max degree 4, cycle for $8\le n\le13$. (Without a degree bound the statement is false, since $K_n$ gives 0; it only makes sense with Δ fixed.)

## 4. Minimum over unicyclic graphs (Das's open problem): HELD, partly in print

Every unicyclic graph $6\le n\le18$ (2,497,405 at $n=18$, `results/uni_n.txt`): $C_n$ is the unique minimum, value $2\sqrt{n-2}$ (even $n$) or $2n\sqrt{n-3}/(n-1)$ (odd $n$). Majstorović Ergotić (Mathematics 12 (2024) 384) solved the even-girth case and gave partial results for odd girth.
