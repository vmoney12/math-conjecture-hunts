# No dumbbell maximises the Wiener index of ℓ-apex trees with ℓ = n − 4 (every n ≥ 7): counterexample to the Wiener survey's Conjecture 67 (Knor–Imran–Jamil–Škrekovski)

Nov 25, 2026 (about 11:35 PM ET). Exact closed forms, checked by a second code path (networkx Wiener index and brute-force apex number) and by exhaustive search over all connected graphs with n ≤ 10. Nothing has been posted or submitted anywhere.

**Status: looks still open in print.** The 2023 survey lists it as open; no later paper on the maximum Wiener index of ℓ-apex trees was found (see the last section). The original 2020 paper could not be read (its publisher's page showed a bot check), so the statement below is the survey's.

## The conjecture

An *ℓ-apex tree* is a connected graph $G$ with a set $S$ of $\ell$ vertices such that $G-S$ is a tree, $\ell$ being the smallest such size.

Knor, Škrekovski et al., "Selected topics on Wiener index" (arXiv 2303.11405, 2023), Conjecture 67, from Knor–Imran–Jamil–Škrekovski, *Symmetry* 12(5) (2020) 802:

> Let G be an l-apex tree on n vertices, where l ≥ 3 and n ≥ l + 1, such that G has maximum Wiener index. Then G is the balanced dumbbell graph, i.e. G ≅ D_c(a,b), where a = ⌈l/2⌉, b = ⌊l/2⌋, and c = n − l.

(Quoted from the survey through a fetch tool; check against the PDF before quoting.) There, $D_c(a,b)$ is a path $P_c$ with $K_a$ and $K_b$ attached at its two ends.

**The statement as written is inconsistent.** A clique $K_t$ costs $t-2$ apex vertices, so $K_{\lceil\ell/2\rceil}$ and $K_{\lfloor\ell/2\rfloor}$ attached to a path give an $(\ell-4)$-apex tree, not an $\ell$-apex tree (for $\ell=3$ it is a path). The counts $a+b+c=n$ and $a+b=\ell$ fit if each clique is joined to the *two* end vertices of the path, i.e. the graph is $K_{\lceil\ell/2\rceil+2}$ and $K_{\lfloor\ell/2\rfloor+2}$ joined by a path. Below we refute **every** reading in which the extremal graph is two cliques joined by a path: no graph of that shape, of any clique sizes and path length, attains the maximum.

## Result

For $a,b,c\ge1$ let $T(a,b,c)$ be a triangle $xyz$ with $x$ in a clique $K_{a+1}$, $y$ in a clique $K_{b+1}$ and $z$ in a clique $K_{c+1}$ (the three cliques otherwise disjoint). It has $n=a+b+c+3$ vertices.

**Apex number.** $T(a,b,c)$ is an $(n-4)$-apex tree. To leave a tree, $S$ must contain a corner, say $x$; then the rest of $x$'s clique is cut off and must go too ($a+1$ vertices), and the other two cliques need $b-1$ and $c-1$ more. Total $a+b+c-1=n-4$, whichever corner is chosen. (Brute force agrees for 7 graphs with $9\le n\le14$, `results/verify_core.txt`.)

**Wiener index.**
$$W(T(a,b,c))=\tbinom{a+1}2+\tbinom{b+1}2+\tbinom{c+1}2+3+4(a+b+c)+3(ab+bc+ca).$$

**Dumbbells with $\ell=n-4$.** Two cliques $K_s,K_t$ joined by a path with $p$ internal vertices have $n=s+t+p$ and apex number $s+t-4$ (for $s,t\ge2$), so $\ell=n-4$ forces $p=0$: $K_s$ and $K_t$ joined by an edge, $s+t=n$ (this includes $t=2$, i.e. $K_{n-2}$ with a pendant $P_2$, and the "two end vertices" reading). Then
$$W=\tfrac{n^2-n}2-n+2st\le\tfrac{n^2-3n}2+2\lfloor n^2/4\rfloor .$$
Two cliques sharing a vertex have apex number $n-3$, so they do not occur.

**Theorem.** For every $n\ge7$, with $\ell=n-4$ (so $\ell\ge3$ and $n\ge\ell+1$), the balanced $T(a,b,c)$ ($a+b+c=n-3$, parts differing by at most 1) has larger Wiener index than every dumbbell. With $S=n-3$,
$$W(T)-\max W(\text{dumbbell})=3S+3+2\lfloor S^2/3\rfloor-2\lfloor (S+3)^2/4\rfloor\ \ge\ \frac{S^2-13}{6}>0 .$$
So no dumbbell attains the maximum, and the margin grows like $n^2/6$ (ratio $7/6$ to leading order).

| n | ℓ | $T(a,b,c)$ | $W(T)$ | best dumbbell | its $W$ | exhaustive max (all graphs) |
|---|---|---|---|---|---|---|
| 7 | 3 | (1,1,2) | 39 | $K_4$–$K_3$ | 38 | 39, only $T$ |
| 8 | 4 | (1,2,2) | 54 | $K_4$–$K_4$ | 52 | 54, only $T$ |
| 9 | 5 | (2,2,2) | 72 | $K_5$–$K_4$ | 67 | 72, only $T$ |
| 10 | 6 | (2,2,3) | 91 | $K_5$–$K_5$ | 85 | 91, only $T$ |
| 22 | 18 | (6,6,7) | 509 | $K_{11}$–$K_{11}$ | 451 | – |
| 1000 | 996 | (332,332,333) | 1,164,166 | $K_{500}$–$K_{500}$ | 998,500 | – |

Full table $7\le n\le5000$: `results/family_l_eq_n_minus_4.txt` (margin positive throughout, smallest at $n=7$).

**Not only ℓ = n − 4.** Graphs with a triangle core and three arms (each arm a path ending in a clique) beat every dumbbell for many other pairs, e.g. $n=10,\ \ell=5$ (105 vs 103, also the exhaustive maximum), and for $n=22$ every $9\le\ell\le18$ (e.g. $\ell=12$: 1151 vs 1071). See `results/cmp.txt` ($9\le n\le22$). In that data the dumbbell wins or ties once $\ell\lesssim0.4n$.

## Where the conjecture may still be true

For fixed $\ell$ and $n\to\infty$, $W$ of "two end gadgets + long path" is $n^3/6$ plus a linear term, and each end gadget $H$ (rooted where the path leaves) contributes $\sum_v d(v,r)-\binom{|H|}2\le0$. Over every rooted connected graph with at most 10 vertices (`code/gad.c`, `results/gad9.txt`, `results/gad10.txt`), the unique cheapest gadget with apex number $k$ is the clique $K_{k+2}$ (cost $k(k+1)/2$), and by convexity the split is balanced. So a version with "$n$ large compared with $\ell$" is consistent with everything here; our data say such a version needs at least about $n\ge2.5\,\ell$.

## How it is computed

- `code/apex.c`: graph6 from `geng -c n`, apex number by searching vertex sets $S$ in increasing size (Gosper's hack) and testing whether $G-S$ is a tree (edge count, then connectivity by bitmask BFS); prints the maximum $W$ for each $\ell$ with witnesses. Run for every connected graph with $n\le10$ (`results/a678.txt`, `a9.txt`, `a10.txt`; a skip rule drops graphs whose $W$ is below every current maximum for $\ell\le6$, so only $\ell\le6$ is reported).
- `code/core.py`, `code/cmp.py`: the triangle-core family with the apex formula, against every dumbbell (all clique sizes, path lengths, and two cliques sharing a vertex), $9\le n\le22$.
- `code/family_nm4.py`: the two closed forms for $7\le n\le5000$.

## Checks

- `code/verify_core.py`: networkx Wiener index and brute-force apex number agree with the formulas for $T(a,b,c)$ at $n=9$–$14$ and for five dumbbells (`results/verify_core.txt`, "ALL OK").
- The exhaustive maxima at $\ell=n-4$ for $n=7,\dots,10$ are attained only by $T(a,b,c)$, with the same values as the formula.

## Limits

- The original paper was not read; if its statement has an extra hypothesis (for example a lower bound on $n$ in terms of $\ell$) that the survey dropped, only the survey's version is refuted.
- The maximum over all $\ell$-apex trees is not determined here beyond $n\le10$; only "no dumbbell is a maximiser" is claimed.

## Is it still open?

Checked Nov 25, 2026:

- The 2023 survey (arXiv 2303.11405) states Conjecture 67 as open, with Theorems 65–66 (the $K_\ell+T$ and 1-apex cases) proved.
- Web searches for maximum Wiener index of ℓ-apex trees, dumbbells, counterexample, 2024–2026, found only unrelated work (degree-based indices of $r$-apex trees; Borovićanin et al., arXiv 2507.17885, on trees of given diameter). Not read: every paper citing the 2020 paper.
