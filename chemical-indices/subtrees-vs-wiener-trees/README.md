# Subtree number versus Wiener index for trees with the same degree sequence

Nov 26 2026, about 5:47 AM ET. Computer-checked, with a short proof for the infinite family. Not posted anywhere.

## The question

M. Knor, J. Sedlar, R. Škrekovski, Y. Yang, *Subtree Number versus Wiener Index*, MATCH Commun. Math. Comput. Chem. 96(3) (2026) 961–974. For every $n\ge14$ they build two **unicyclic** graphs $G,H$ on $n$ vertices with the same degree sequence and $W(G)<W(H)$, $N(G)<N(H)$ ($N$ = number of subtrees), so the "negative correlation" of $W$ and $N$ fails away from the extremal graphs. Their conclusion: "A particularly natural case is that of acyclic graphs, i.e., trees." It is a suggested direction, not a numbered problem. The paper cites no tree example of this kind.

## Answer: yes, for every n ≥ 10, and 10 is the smallest

**Smallest case.** No two trees with at most 9 vertices and the same degree sequence have $W(T)<W(T')$ and $N(T)<N(T')$. At $n=10$ there are exactly 6 such pairs. One of them, with degree sequence $(3,3,2,2,2,2,1,1,1,1)$:

- $T$: branch vertices $b_1,b_2$ at distance 2; $b_1$ carries legs of lengths 3 and 2, $b_2$ carries two leaves. $W(T)=134$, $N(T)=92$.
- $T'$: adjacent branch vertices $a_1,a_2$, each carrying legs of lengths 3 and 1. $W(T')=135$, $N(T')=94$.

**Every n ≥ 10.** Lengthen the length-3 leg at $b_1$ and at $a_1$ by $t$ vertices to get $T_t$, $T'_t$ on $n=10+t$ vertices, still with the same degree sequence. Then for every $t\ge0$
$$W(T'_t)-W(T_t)=1+t>0,\qquad N(T'_t)-N(T_t)=2>0.$$

*Proof.* Attaching a path $x_1\cdots x_t$ at a vertex $u$ of an $n$-vertex tree $S$ gives
$$W=W(S)+t\,\mathrm{Tr}_S(u)+n\binom{t+1}2+\binom{t+1}3,\qquad N=N(S)+t\,N_u(S)+\binom{t+1}2,$$
where $\mathrm{Tr}_S(u)$ is the distance sum from $u$ and $N_u(S)$ the number of subtrees containing $u$. For the leg ends $u\in T$, $u'\in T'$: $\mathrm{Tr}_T(u)=36$, $\mathrm{Tr}_{T'}(u')=37$, $N_u(T)=N_{u'}(T')=21$, and both have degree 1. Subtracting gives the two differences. ∎

So for trees with the same degree sequence the negative correlation fails at every order $n\ge10$ (Knor et al.'s unicyclic version needs $n\ge14$). The number of trees $T'$ that beat some $T$ in both indices grows fast: 6, 13, 128, 467, 1776, …, 115,373 for $n=10,\dots,18$.

## Checks

- `code/wn.c` + `code/find.py`: every tree with $n\le18$ (nauty gentreeg), $W$ by subtree sizes and $N$ by the rooted product DP, grouped by degree sequence. `results/counts_n4_18.txt`.
- `code/verify10.py`, `code/verifyn.py`: second code path for $n\le10$, networkx trees, $W$ by BFS and $N$ by brute force over all vertex subsets. Same answer: none for $n\le9$, the same 6 pairs at $n=10$ (`results/n10_pairs_bruteforce.txt`).
- `code/family_check.py`: builds $T_t,T'_t$ for $t=0,\dots,200$, checks tree, order and equal degree sequences, computes $W$ and $N$ directly (subtree count also by brute force for $t\le5$), and confirms both differences. `results/family_t0_200.txt`.

## Literature

Xu–Li–Luo (RAIRO Oper. Res. 56 (2022) 2495–2511), cited by Knor et al. as the source of the question, compare $N(G)$ with $W(G)$ of the same graph, which is a different question. The concluding section of that paper could not be read. No tree example of this kind was found.
