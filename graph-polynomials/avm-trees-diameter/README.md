# Engbers–Erey conjecture on the average size of maximal matchings in trees of given diameter: held to 27 vertices

## Statement

Engbers and Erey's conjecture, as quoted as Conjecture 1.1 in K. Zhang, arXiv 2604.28033:

> Let $T$ be a tree of order $n$ with diameter $d$, where $d\ne 4$ and $d\ge 3$. Then $\operatorname{avm}(T)$ is uniquely minimized by $S_n(1^{n-d},(d-1)^{(1)})$.

Here $\operatorname{avm}(T)=\frac{1}{|\mathcal M(T)|}\sum_{M\in\mathcal M(T)}|M|$ is the average size of the maximal matchings of $T$. The tree $S_n(1^{n-d},(d-1)^{(1)})$ is the spider with $n-d$ legs of length 1 and one leg of length $d-1$.

Engbers and Erey proved the cases $d\le 5$ (with $d\ne 4$), and Sui and Li proved $d=6,7,8$. The cases $d\ge 9$ are open.

## Result

HELD for every tree with $5\le n\le 27$ and every diameter $3\le d\le n-2$, $d\ne 4$. That is 254 pairs $(n,d)$, including all trees on 27 vertices with $d\ge 9$; there are 89,187,018 trees with $n=27$ and $d=9$ alone. In every case the minimum of $\operatorname{avm}$ over trees with that order and diameter is attained by exactly one tree, and its value equals the spider's. For example, $n=27$, $d=9$ gives a minimum of $541/131$.

## Method

- The trees come from `nauty-gentreeg -p -Z d:d n`.
- `avm.c` computes the number of maximal matchings and their total size with a tree DP. Each vertex has three states: matched to a child, unmatched with all children matched, or left for its parent. The averages are compared exactly as fractions with 128-bit integers.
- The code was cross-checked against brute-force enumeration of the maximal matchings of all 47 trees on 9 vertices.
- The proved cases $d=3$ and $5$ to $8$ came out as expected, which serves as a sanity check.
- `results.txt` has one line per $(n,d)$.

## Graphs with more cycles (Engbers–Erey Question 2)

The question asks to extend the avm results from unicyclic graphs to $k$-cyclic graphs, $k\ge 2$. Zhang proved $k=2$. With `avmg.c` (all maximal matchings of every connected graph from `nauty-geng -c n e:e`, compared exactly), the minimum for $n$ vertices and $n-1+k$ edges is

$$\frac{1+2k(n-3)}{1+k(n-3)},$$

attained only by the book $B_k$ ($k$ triangles on a common edge $uv$) with all $n-k-2$ pendant edges at $u$. This was checked for all $2\le k\le n-2$ with $n\le 11$, for $k\le 6$ at $n=12$, and for $k=3$ at $n=13,14$. The book has one maximal matching $\{uv\}$ and $k(n-3)$ of size 2, which gives the value. This is evidence for a natural answer, not a proof.
