# Minimum ABS index of trees with n vertices and p leaves: the published answer for n ≥ 3p − 2 is wrong for every p ≥ 20

Nov 26 2026, about 2:20 AM ET. Computer-checked (exact tree DP, an independent hand-built check in interval arithmetic). Not posted anywhere.

## The index

$$\mathrm{ABS}(T)=\sum_{uv\in E(T)}\sqrt{\frac{d_u+d_v-2}{d_u+d_v}},\qquad h(s)=\sqrt{1-2/s}.$$

## What was claimed

Write $\Gamma_{n,p}$ for trees with $n$ vertices and $p$ pendent vertices, and $n=3p-2+t$, $t\ge 0$.

1. T. A. Alraqad, I. Ž. Milovanović, H. Saber, A. Ali, J. P. Mazorodze, A. A. Attiya, *Minimum atom-bond sum-connectivity index of trees with a fixed order and/or number of pendent vertices*, AIMS Mathematics 9(2) (2024) 3707–3721 (arXiv 2211.05218).
   - Theorem 2: for $p\ge3$ and $n\ge 3p-2$, every minimizer in $\Gamma_{n,p}$ has maximum degree 3.
   - Theorem 3: for $p\ge 3$, $t\ge0$, every $T\in\Gamma_{n,p}$ has ABS at least the value of $\Gamma^*_{n,p}$ (a cubic branch tree with every pendent edge subdivided), with equality only there. No upper bound on $p$. (The printed constant is a typo; the paper's own edge counts give the formula below.)
2. V. Maitreyi, S. Elumalai, S. Balachandran, *The minimum ABS index of trees with given number of pendent vertices*, arXiv 2211.05177.
   - Theorem 3.1 (all trees) and Theorem 3.2 (chemical trees, maximum degree ≤ 4): for $3\le p\le\lfloor (n+2)/3\rfloor$,
   $$\mathrm{ABS}(T)\ \ge\ p\Big(\sqrt{\tfrac13}+\sqrt{\tfrac35}\Big)+(n-3p+2)\sqrt{\tfrac12}+(p-3)\sqrt{\tfrac23}.$$
3. The same result is restated as Theorem 3 of the ABS survey (Ali, Gutman, Furtula, Redžepović, Došlić, Raza, MATCH 92 (2024) 271–314), where it is the starting point of its Problems 1 and 2.

## Counterexample, p = 20, n = 58

Take 4 vertices of degree 4 forming a path $a_1a_2a_3a_4$. Join $a_1,a_4$ to 3 new vertices each and $a_2,a_3$ to 2 each (10 vertices of degree 3). Give each degree-3 vertex two pendent paths of length 2 (20 leaves). Insert one more degree-2 vertex on 4 of the pendent paths. Then $n=58=3p-2$, $p=20$, maximum degree 4, and

| edge type (sum) | 1–2 (3) | 2–2 (4) | 2–3 (5) | 3–4 (7) | 4–4 (8) |
|---|---|---|---|---|---|
| count | 20 | 4 | 20 | 10 | 3 |

The claimed extremal tree has $20$ edges of sum 3, $20$ of sum 5 and $17$ of sum 6. Everything else matches, so

$$\mathrm{ABS}(X)-\text{claimed minimum}=4\sqrt{\tfrac12}+10\sqrt{\tfrac57}+3\sqrt{\tfrac34}-17\sqrt{\tfrac23}\approx 13.8780459-13.8804419=-0.0023960<0 .$$

So $\mathrm{ABS}(X)=40.9169846520\ldots<40.9193806443\ldots$. The tree is chemical (maximum degree 4), so it breaks Theorem 3.2 of Maitreyi et al. as well. Putting the 4 degree-4 vertices as a star $K_{1,3}$ instead of a path (degrees 1, 3, 3, 3 to the degree-3 layer) gives the same value.

## Every p ≥ 20 and every n ≥ 3p − 2

Join: take the claimed extremal tree $A$ for $q\ge3$ leaves and the tree $X$ above. At a degree-3 vertex of each, delete one pendent path of length 2, then join those two vertices by an edge. Both keep degree 3, the result has $p=q+18$ leaves and $n_A+58-4\ge 3p-2$ vertices, and the claimed formula is additive under exactly this operation. So the result sits $0.0023960$ below the claimed minimum. Extra degree-2 vertices on pendent paths add $\sqrt{1/2}$ to both sides. Hence for every $p\ge 20$ and every $n\ge 3p-2$ the published minimum is not attained and is not a lower bound, even among chemical trees.

## Exact minimum (computer)

`code/dp.c` is an exact rooted-tree dynamic program over all trees: state (degree of the subtree root, vertices, leaves), children combined by a knapsack, with backpointers to rebuild a minimizer. It agrees with an exhaustive search over all trees with $n\le 24$ (nauty gentreeg, 247 pairs $(n,p)$, `code/tk.c`). Runs to $p\le 60$, $n\le 180$ take about a minute; `code/dpD.c` restricts the maximum degree (4 here).

- The published family is optimal for $3\le p\le19$ (all $n$ from $3p-2$ to 180) and fails for every $p$ from 20 to 60, at every $n\ge 3p-2$ checked, both over all trees and over chemical trees.
- The gap grows with $p$: 0.0024 for $p=20$–23, 0.0049 for 24–27, 0.0075 for 28–29, about 0.031 at $p=60$. So the published bound is off in the coefficient of $p$, not only by a constant.
- True minimizers for large $p$ are three-level trees: a core of degree-4 (later also degree-5) vertices, degree-3 vertices hanging from the core, each with two subdivided pendent paths, and the spare vertices on pendent paths (`results/true_minimum_n_eq_3p-2.txt`).
- The DP also gives the exact minimum for the open range $p+3\le n\le 3p-3$ of the survey's Problem 2 for all $p\le 60$ (the survey had computer data only for $p\le 9$). Files `results/dp_min_*.txt.gz`: one line per $(p,n)$ with the minimum and an edge list of one minimizer.

## Checks

- `code/verify.py` builds the trees by hand in networkx (independent of the DP), checks that each is a tree with the stated order, leaf count and maximum degree, and evaluates both sides in mpmath interval arithmetic at 60 digits. Output in `results/verify_output.txt`: the $p=20$ tree for $n=58, 64, 100$ (path and star cores) and the joined trees for $q=3,4,10,25,42$ ($p=21,22,28,43,60$), all strictly below the claimed minimum by $0.0023959923866707\ldots$.
- The same script checks that its own build of the claimed extremal tree has exactly the claimed value ($q=3,5,19,20,30$).
- Graph files: `results/counterexample_n58_p20.g6` (graph6) and `.edges`.

## Where the proofs go wrong (not checked in detail)

Both proofs remove vertices of degree ≥ 4 by local moves. A move that is good for one degree-4 vertex in a cubic surrounding need not be good when several degree-4 vertices are adjacent: grouping them turns 3–3 edges (sum 6) into 3–4 and 4–4 edges (sums 7 and 8), and the branch vertices saved become cheap 2–2 edges (sum 4). Since $h$ is concave, uneven edge sums win once there are enough leaves to pay for a whole cluster, which first happens at $p=20$.

## Literature check

Searched for errata, comments and later papers on this class (Nov 26). Found none noting the error; the AIMS page shows no erratum. Bicyclic and tricyclic ABS minimum conjectures from the same survey were checked separately: bicyclic proved by K. C. Das (MATCH 95 (2026) 869–883) and Qiu et al.; tricyclic reported resolved by Das, and covered by Liu–Wei–Das, Discrete Appl. Math. 391 (2026) 204–217.
