# AG(G) = AG(G − e) does happen: a yes answer to Cui et al.'s Problem 1 (MATCH 85, 2021)

Nov 25, 2026 (about 8:15 PM ET). Exact check by two independent code paths plus a hand check. Nothing has been posted or submitted anywhere.

## The question

Arithmetic-geometric index: $AG(G)=\sum_{uv\in E}\dfrac{d_u+d_v}{2\sqrt{d_ud_v}}$. Geometric-arithmetic index: $GA(G)=\sum_{uv\in E}\dfrac{2\sqrt{d_ud_v}}{d_u+d_v}$.

S.-Y. Cui, W. Wang, G.-X. Tian, B. Wu, "On the arithmetic-geometric index of graphs", *MATCH Commun. Math. Comput. Chem.* 85 (2021) 87–107 (arXiv 2010.03748), end with:

> **Problem 1.** Is there a graph G such that GA(G) = GA(G − e) or AG(G) = AG(G − e) for some edge e ∈ E(G)?

The paper works with finite simple graphs and does not require connectivity here. Its Section 4 shows that deleting an edge can raise or lower either index; Problem 1 asks whether it can leave one exactly unchanged.

## Answer for AG: yes

**Example (56 vertices, 237 edges).** Take an edge $e=uv$ with $d_u=3$, $d_v=6$. Give $u$ two further neighbours of degrees $20$ and $30$, and $v$ five further neighbours of degrees $10,40,40,48,48$. These seven vertices are pairwise non-adjacent and none is adjacent to both $u$ and $v$; each one, of degree $d$, is joined to the first $d-1$ vertices of a pool of $47$ further vertices. Both $G$ and $G-e$ are connected and simple. Files: `ag_3_6_n56.g6`, `ag_3_6_n56.edgelist` (vertices $0$ and $1$ are $u$ and $v$).

Deleting $e$ changes only the edge terms at $u$ and $v$, so with $F(x,y)=\frac{x+y}{2\sqrt{xy}}$,

$$AG(G)-AG(G-e)=F(3,6)+\sum_{d\in\{20,30\}}\big[F(3,d)-F(2,d)\big]+\sum_{d\in\{10,40,40,48,48\}}\big[F(6,d)-F(5,d)\big].$$

Term by term:

| term | value |
|---|---|
| $F(3,6)$ | $\tfrac34\sqrt2$ |
| $F(3,20)-F(2,20)$ | $-\tfrac{11}{20}\sqrt{10}+\tfrac{23}{60}\sqrt{15}$ |
| $F(3,30)-F(2,30)$ | $\tfrac{11}{20}\sqrt{10}-\tfrac{8}{15}\sqrt{15}$ |
| $F(6,10)-F(5,10)$ | $-\tfrac34\sqrt2+\tfrac4{15}\sqrt{15}$ |
| $2[F(6,40)-F(5,40)]$ | $-\tfrac94\sqrt2+\tfrac{23}{30}\sqrt{15}$ |
| $2[F(6,48)-F(5,48)]$ | $\tfrac94\sqrt2-\tfrac{53}{60}\sqrt{15}$ |

Coefficients of $\sqrt2$: $\tfrac34-\tfrac34-\tfrac94+\tfrac94=0$. Of $\sqrt{10}$: $-\tfrac{11}{20}+\tfrac{11}{20}=0$. Of $\sqrt{15}$: $\tfrac{23-32+16+46-53}{60}=0$. So $AG(G)=AG(G-e)$ exactly ($\approx374.90779$).

Attaching anything to the pool vertices keeps the identity, so there are infinitely many such graphs. A second, unrelated example is in `ag_2_9_n82.*` ($d_u=2$, $d_v=9$, 82 vertices).

## How it was found

For $e=uv$ with $d_u=a$, $d_v=b$, the change $AG(G)-AG(G-e)$ depends only on $a$, $b$ and the degrees of the other neighbours of $u$ and $v$. Each term is a rational multiple of $\sqrt r$ for a squarefree $r$, and square roots of distinct squarefree integers are linearly independent over $\mathbb Q$, so the change is $0$ exactly when every radicand's coefficients cancel. For each pair $(a,b)$ that is an integer program in the counts of neighbour degrees (`code/edge2.py`, HiGHS, with columns pruned when their radicand can't be cancelled). Any such degree recipe is realised by the pool construction above (`code/build_verify.py`).

- Smallest maximum degree: the integer program finds no solution with all degrees $\le47$ (every $a\le b\le D$ with neighbour degrees $\le D$, for $D=12,16,\dots,42$ and $43,\dots,47$; HiGHS, 120 s per case, so this is not a certificate). The first appears at $D=48$: the example above (`code/sweepD.py`, `code/sweepD2.py`).
- No connected graph on $\le10$ vertices has $AG(G)=AG(G-e)$ for any edge; the smallest gap at $n=10$ is $0.259$ (`code/ed.c`, all 11.7 million graphs).

## Verification

- **Path 1:** `build_verify.py` builds $G$ in networkx, checks every prescribed degree and the connectivity of $G$ and $G-e$, and sums $AG$ over all edges of $G$ and of $G-e$ in sympy with exact radicals: difference $0$.
- **Path 2:** the same script sums both again in 80-digit mpmath from the degrees networkx reports: both $374.9077898661636835149152742351624507313$, difference $0$.
- **Path 3:** the integer program's own exact `Fraction` radicand bookkeeping, and the hand check above.

## GA: no example found

For $GA(G)=GA(G-e)$ the same method finds nothing: for all $1\le a\le b\le40$ with neighbour degrees $\le800$ (716 pairs infeasible, 103 ruled out because some radicand can't cancel), for $a,b\le12$ with neighbour degrees $\le3000$, and on every graph with $\le10$ vertices (smallest gap $0.371$). The linear relaxation is already infeasible in every case tried, which suggests GA can never stay the same, but that is not proved here.

## Is it still open?

Checked Nov 25, 2026: the arXiv and MATCH versions state Problem 1 the same way. None of the papers citing it that we could find addresses it (18 citers on Semantic Scholar, 12 on OpenAlex, plus the authors' own 2024 follow-up on maximal planar graphs and the full texts of Das–Vetrík–Mo 2024, Hertz et al. MATCH 93 (2025), Moon–Park arXiv 2301.07874). Not read: several paywalled citing papers (abstracts only) and Google Scholar's citation list. As far as we can tell the problem is open.

Since Problem 1 asks for GA **or** AG, the AG example answers it as stated (yes). Whether $GA(G)=GA(G-e)$ can happen is still open.
