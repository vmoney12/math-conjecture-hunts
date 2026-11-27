# The maximum of W(L(G)) over n-vertex graphs is not attained by any dumbbell for 4 ≤ n ≤ 162: counterexample to Knor–Škrekovski–Tepeh, Conjecture 7.9 (survey Conjecture 69), as stated

Nov 25, 2026 (about 10:30 PM ET). Exact computation with a closed form, checked by a second code path. Nothing has been posted or submitted anywhere.

**Status: looks still open in print.** The conjecture is stated for every $n$, with no "large $n$" condition, in the 2016 survey and again in the 2023 survey. No paper found that notes the small-$n$ failure (see the last section). The failure is of the "missing hypothesis" kind: it shows that any true version needs $n\ge163$. Whether a dumbbell is the maximiser from 163 on is not settled here.

## The conjecture

$W(L(G))$ is the Wiener index of the line graph (the edge-Wiener index). A *dumbbell* is "a graph comprised of two disjoint cliques connected by a path".

Knor, Škrekovski, Tepeh, "Mathematical aspects of Wiener index", Ars Math. Contemp. 11 (2016) 327–352 (arXiv 1510.00800), Conjecture 7.9:

> In the class of graphs G on n vertices, W(L(G)) attains maximum for some dumbell graph.

Restated in Knor, Škrekovski et al., "Selected topics on Wiener index" (arXiv 2303.11405, 2023), Conjecture 69:

> Among all graphs G on n vertices, W(L(G)) attains maximum for some dumbbell graph on n vertices.

There, $D_c(a,b)$ is a path $P_c=v_1\cdots v_c$ with $v_1$ joined to a vertex of $K_a$ and $v_c$ to a vertex of $K_b$, of order $a+b+c$. The neighbouring bipartite Conjecture 70 says "Let n be large"; Conjecture 69 does not. (Wording read through a fetch tool; check against the PDFs before quoting. The published Ars Math. Contemp. text could not be fetched.)

## Result

Write $D(a,b,\ell)$ for $K_a$ and $K_b$ joined by a path with $\ell\ge1$ edges, so $n=a+b+\ell-1$. This family contains every $D_c(a,b)$ (take $\ell=c+1$) and also $\ell=1$.

**Theorem.** For every $4\le n\le162$,
$$W(L(K_n))>\max_{a,b,\ell}W(L(D(a,b,\ell))).$$
So for these $n$ no dumbbell attains the maximum of $W(L(G))$, and Conjecture 7.9/69 is false. For $n\le10$ the maximum over all connected graphs is attained only by $K_n$ (exhaustive). From $n=163$ to $300$ the best dumbbell beats $K_n$.

| n | $W(L(K_n))$ | best dumbbell $(a,b,\ell)$ | its $W(L)$ | margin |
|---|---|---|---|---|
| 4 | 18 | (1, 3, 1) | 7 | 11 |
| 10 | 1620 | (1, 9, 1) | 1072 | 548 |
| 100 | 24,012,450 | (1, 99, 1) | 23,066,407 | 946,043 |
| 161 | 163,833,600 | (66, 67, 29) | 162,703,395 | 1,130,205 |
| 162 | 167,968,080 | (67, 67, 29) | 167,678,050 | 290,030 |
| 163 | 172,180,323 | (67, 68, 29) | 172,736,923 | −556,600 |

Full table: `results/margins_4_300.txt` (the margin is positive exactly for $4\le n\le162$).

## How it is computed

- $W(L(K_n))$: $L(K_n)$ has $N=\binom n2$ vertices, is $2(n-2)$-regular and has diameter 2, so $W=E+2\big(\binom N2-E\big)$ with $E=N(n-2)$.
- For $e\ne f$, $d_{L(G)}(e,f)=1+\min_{x\in e,\,y\in f}d_G(x,y)$. In $D(a,b,\ell)$ split the edges into clique edges at the attachment vertex, other clique edges, and path edges $e_1,\dots,e_\ell$; every pairwise distance is then explicit (e.g. two clique edges: 1 if they share a vertex, else 2; a non-attachment edge of $K_a$ and one of $K_b$: $\ell+3$). `code/dumbf.py` sums these exactly in integers and scans every $(a,b,\ell)$ for each $n$.
- Intuition: $W(L(K_n))\approx n^4/4$, the best balanced dumbbell ($a\approx b\approx 2n/5$, $\ell\approx n/5$) gives about $4n^5/3125$, so the crossover is near $n\approx195$ to leading order; the exact one is 163.

## Checks

- `code/dumbf.py`: the closed form equals a direct networkx computation of $W(L(G))$ for every $1\le a\le b\le6$, $1\le\ell\le5$.
- `code/wlfast.c` + `code/wlc.py`: independent evaluator (all-pairs BFS on $G$, then the minimum over the four endpoint pairs for every pair of edges, exact integers). It agrees with networkx on random connected graphs (up to 25 vertices) and with the closed form. `code/verify162.py` reruns $n=162$ and $163$ with it over every dumbbell (6561 and 6642 of them) and over $K_n$: same numbers (`results/verify_162_163.txt`).
- `code/asowl.c` (also used for another conjecture): over every connected graph with $n\le10$ vertices (11.7 million at $n=10$), the maximum of $W(L(G))$ is attained only by $K_n$ (`results/out_*.txt`, `maxWL` lines).
- Above the threshold: `code/hybrid.py` tries every class of single-edge addition or deletion on the best dumbbell at $n=163$, $170$, $200$ (498–782 classes). None increases $W(L)$ (`results/hybrid_163_170_200.txt`). This is consistent with the conjecture for $n\ge163$ but proves nothing there.

## Limits

- Only the statement as written is refuted. A version with "for $n\ge n_0$" is untouched, and our data say $n_0\ge163$.
- For $11\le n\le162$ we do not claim $K_n$ is the maximiser, only that it beats every dumbbell, which is all the refutation needs.

## Is it still open?

Checked Nov 25, 2026:

- The 2023 survey (arXiv 2303.11405, Section 10) states Conjecture 69 for every $n$ and gives no status beyond "supported by a result from [15]" (Dankelmann, Gutman, Mukwembi, Swart, Discrete Math. 309 (2009) 3452–3457, an asymptotic bound).
- Knor–Škrekovski–Tepeh, "An inequality between the edge-Wiener index and the Wiener index of a graph" (Appl. Math. Comput., 2015): asymptotic upper bound and a minimum result only; no mention of the dumbbell conjecture or of $K_n$.
- Cambie, DMTCS 23:3 (2021) #10, and Knor–Sedlar–Škrekovski, arXiv 2610.39966: do not address $W(L(G))$.
- Web searches for the conjecture with "complete graph", "counterexample", "small n" found nothing further. Not read: every paper citing the 2016 survey.
