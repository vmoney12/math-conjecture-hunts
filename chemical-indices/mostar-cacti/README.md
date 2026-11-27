# Mostar indices of proper cacti (Alizadeh et al. 2024, Problem 5): solved

Nov 26 2026, about 6:45 AM ET. Not posted anywhere.

## The problem

Y. Alizadeh, N. Bašić, I. Damnjanović, T. Došlić, T. Pisanski, D. Stevanović, K. Xu, *Solving the Mostar index inverse problem*, J. Math. Chem. 62 (2024) 1079–1093, arXiv 2312.13083, Problem 5:

> "Which nonnegative integers are Mostar indices of proper cacti, i.e., of graphs whose each block is a cycle?"

Literature check (Nov 26): the follow-ups on the Mostar inverse problem treat $c$-cyclic graphs for fixed $c$ (Alex–Gutman, Trans. Comb. 14 (2025) 65–77, bicyclic; Alex–Indulal–Mulloor, Commun. Comb. Optim. 11 (2026) 433–447, tricyclic, whose cactus results are for the Albertson and sigma indices only; Alex–Das, Preprints.org 202501.1987 and Symmetry 17 (2025) 291, all $c\ge3$). None treats proper cacti, which have unbounded cyclomatic number. Došlić's parity note (MATCH 96 (2026) 865–872) is about trees.

## Answer

**Theorem.** A nonnegative integer $p$ is the Mostar index of a proper cactus if and only if $p$ is even and $p\notin\{2,4,6,10,12,18,26,34\}$.

$\mathrm{Mo}(G)=\sum_{uv\in E}|n_u-n_v|$, where $n_u$ is the number of vertices closer to $u$ than to $v$.

## Proof

**1. Parity.** In a proper cactus every vertex has even degree (2 for each cycle through it). For any graph, $n_u-n_v=\mathrm{Tr}(v)-\mathrm{Tr}(u)$ (transmissions), so
$$\mathrm{Mo}(G)\equiv\sum_{uv\in E}\big(\mathrm{Tr}(u)+\mathrm{Tr}(v)\big)=\sum_v\deg(v)\,\mathrm{Tr}(v)\equiv0\pmod 2 .$$
(Proved in section 3 of the README in the neighbouring folder `mostar-inverse`.)

**2. End-cycle contribution.** Let $C_k$ be an end block (a leaf of the block–cut tree) attached at the cut vertex $c$, and let $uv$ be an edge of $C_k$. Shortest paths between vertices of $C_k$ stay in $C_k$, and every vertex outside $C_k$ is reached through $c$. Inside $C_k$ the edge $uv$ splits the cycle evenly (for odd $k$ one vertex is equidistant). Every one of the $n-k$ outside vertices is closer to whichever of $u,v$ is closer to $c$, and is equidistant only when $d(u,c)=d(v,c)$, which happens for no edge if $k$ is even and for exactly one edge if $k$ is odd. Hence the edges of $C_k$ contribute exactly
$$(n-k)\,f(k),\qquad f(k)=\begin{cases}k,&k\text{ even}\\k-1,&k\text{ odd.}\end{cases}$$

**3. A lower bound.** A proper cactus with one cycle is $C_n$, with $\mathrm{Mo}=0$ (the one-vertex graph also gives 0). With at least two cycles there are at least two end blocks, each of length $3\le k\le n-2$. Since $f(k)\ge k-1$ and $(n-k)(k-1)$ is concave in $k$, each end block contributes at least $2(n-3)$. So
$$\mathrm{Mo}(G)\ge 4(n-3)\quad\text{for every proper cactus with at least two cycles.}$$
Consequently any $p<60$ attained by a proper cactus is attained by one with $n\le17$.

**4. The small values.** All proper cacti with $3\le n\le17$ were generated (a proper cactus with at least two cycles is a smaller one with a cycle glued at one vertex, namely remove an end block), deduplicated by nauty canonical labelling: 1, 1, 2, 2, 5, 7, 16, 28, 63, 131, 301, 673, 1,600, 3,773, 9,158 graphs for $n=3,\dots,17$. The counts for $n\le12$ agree with a separate filter of nauty `geng -c -d2` output. Their Mostar indices below 60 are exactly
$$0,8,14,16,20,22,24,28,30,32,36,38,40,42,44,46,48,50,52,54,56,58,$$
so 2, 4, 6, 10, 12, 18, 26 and 34 are not attained, and by step 3 no larger cactus attains them.

**5. Three families.** Glue cycles at vertices of a base cycle $C_k$ ($k$ even in A and B; vertices $0$ and $d$, $0\le d\le k/2$, at distance $d$ along the cycle).

- **T:** $C_k$ with a triangle at vertex 0 ($n=k+2$). Both blocks are end blocks, so step 2 gives $\mathrm{Mo}=2(k-1)+2f(k)$, that is $4k-2$ for even $k$ and $4k-4$ for odd $k$.
- **A:** $C_k$ with triangles at vertices 0 and $d$ ($n=k+4$). The triangles give $2\cdot2(n-3)=4k+4$. On an edge of the even cycle the cycle itself is balanced and each triangle adds its 2 outer vertices to the side nearer its attachment point. The edge and its antipodal edge separate 0 from $d$ for exactly $2d$ of the $k$ edges, so the cycle edges give $4(k-2d)$ and $\mathrm{Mo}=8k+4-8d$.
- **B:** $C_k$ with a triangle at 0 and a $C_4$ at $d$ ($n=k+5$). End blocks: $2(n-3)+4(n-4)=6k+8$. Cycle edges: $5$ on the $k-2d$ edges where both lie on the same side, $|2-3|=1$ on the other $2d$, so $\mathrm{Mo}=11k+8-8d$.

Checked by brute force on 494 graphs ($k\le40$), no failures.

**6. Covering.** By residue of $p$ modulo 8:

- $p\equiv0$: T with odd $k=p/4+1$ gives every $p\ge8$; and $0$ is $C_n$.
- $p\equiv6$: T with even $k=(p+2)/4$ gives every $p\ge14$.
- $p\equiv4$: A with even $k\ge4$ gives $8k+4-8d$ for $0\le d\le k/2$, the residue-4 numbers in $[4k+4,\,8k+4]$; these intervals overlap for consecutive even $k$, so every $p\ge20$.
- $p\equiv2$: B with $k\equiv6\pmod 8$ has $11k+8\equiv2\pmod8$ and gives the residue-2 numbers in $[7k+8,\,11k+8]$. For $k=6$ that is $50,\dots,74$. For $k\ge14$ the next interval, starting at $7(k+8)+8$, begins at most 8 past the end of the current one (this needs $k\ge12$), so $k=14,22,\dots$ give every $p\ge106$. The four values left, 42, 82, 90 and 98, have explicit witnesses:
  - 42: $C_7$ and $C_4$ sharing a vertex (`I??HOj?{?`; step 2 gives $3\cdot6+6\cdot4$).
  - 98, 90, 82: $C_9$ with a triangle at vertex 0 and a $C_4$ at vertex 1, 2, 3 (`MhCGGE@_C?g??@O?_`, `MhCGGE@_C?c??@G?_`, `MhCGGE@_C?a??@C?_`).

Together with steps 1 and 4 this proves the theorem.

Every witness and family value was computed twice: by networkx from the definition ($n_u$, $n_v$ counts) and from transmissions; the 42 witness also by the C program in `mostar-inverse`.

## Files

- `code/gen.py N`: all proper cacti on at most N vertices (graph6), canonical forms by `nauty-labelg`.
- `code/check_counts.py`: separate count from `nauty-geng -c -d2` with a block filter, $n\le12$.
- `code/movals.py N`: Mostar index of every cactus in the list; asserts evenness and the bound of step 3; prints the values below $4(N-2)$.
- `code/families.py`: checks the closed forms of T, A, B and builds a witness for every even $p\le3000$ (checked by brute force up to 600).
- `results/all_proper_cacti_n3_17.g6` (15,761 graphs), `results/all_cacti_n3_17_values.txt`, `results/count_check_geng_n3_12.txt`, `results/families_check.txt`, `results/witnesses_42_82_90_98.txt`.

The scripts import `mostar` from `../mostar-inverse/code/verify.py` (they were run with that file on the path).
