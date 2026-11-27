# Are all distances in a maximal planar graph dominated by those of the cube of a path? (Dankelmann, MATCH 96(2) 2026): yes for every maximal planar graph up to 14 vertices

Nov 26 2026, about 3:08 PM ET. Not posted anywhere.

## The question

Dankelmann, MATCH Commun. Math. Comput. Chem. 96(2) (2026) 731–751. For a connected graph $G$ of order $n$ let $D(G)$ be the list of all $\binom n2$ pairwise distances, sorted. The paper asks whether every maximal planar graph $G$ of order $n$ satisfies

$$D(G)\le D(P_n^3)\quad\text{elementwise},$$

where $P_n^3$ is the cube of the path ($i\sim j$ when $|i-j|\le3$, so $d(i,j)=\lceil |i-j|/3\rceil$). It is proved there for Apollonian networks. A yes would give sharp bounds for every distance index that is monotone in the distances, such as a minimum Harary index $\sum 1/d$ and a maximum hyper-Wiener index $\sum (d+d^2)/2$.

Elementwise domination of sorted lists is the same as: for every $t\ge1$, the number of pairs at distance at least $t$ in $G$ is at most the same number in $P_n^3$. That is what the code checks.

## Result

**Every maximal planar graph with $4\le n\le14$ satisfies $D(G)\le D(P_n^3)$** (398,438 graphs in all; 339,722 at $n=14$). So also, in this range, no maximal planar graph has a smaller Harary index or a larger hyper-Wiener index than $P_n^3$.

| $n$ | 4–7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|
| maximal planar graphs | 1, 1, 2, 5 | 14 | 50 | 233 | 1,249 | 7,595 | 49,566 | 339,722 |
| with the same distance list as $P_n^3$ | all | 2 | 1 | 1 | 1 | 1 | 1 | 1 |

From $n=9$ on, $P_n^3$ is the only maximal planar graph with its distance list, so in this range it is also the unique extremal graph.

The 15-vertex run (2,406,841 graphs) was stopped: the generator used too many resources for the machine.

## How the graphs were made

- $n\le10$: nauty `geng -c -d3 n 3n-6:3n-6` filtered by `planarg`.
- $n=11$ to $14$: `code/gen.py` builds every triangulation on $n+1$ vertices from those on $n$. Every triangulation has a vertex of degree 3, 4 or 5, and removing it and retriangulating its link gives a triangulation on one vertex fewer, so the three inverse moves (a vertex in a face; a vertex replacing an edge; a vertex replacing two consecutive edges at a vertex) produce them all. Results are canonicalised with `labelg` and deduplicated.
- The generator's lists equal the `geng` + `planarg` lists at $n=7,8,9,10$, and every count matches OEIS A000109.

## Checks

- `code/dseq.c` computes all distances by BFS, compares the tail counts with those of $P_n^3$, and separately compares the Harary and hyper-Wiener indices.

## Files

- `code/dseq.c`, `code/gen.py`
- `results/all_triangulations_n4_14.txt`
