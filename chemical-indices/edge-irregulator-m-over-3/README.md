# Deleting edges to reach a locally irregular graph (Bensmail–Catherinot–Fioravantes–Marcille–Oijid, Conjecture 1): holds in every graph checked, with constant 4/3

Nov 26 2026, about 2:43 PM ET. Not posted anywhere.

## The conjecture

Bensmail, Catherinot, Fioravantes, Marcille and Oijid, arXiv 2511.14514.

A graph is *locally irregular* when adjacent vertices have different degrees. $I_e(G)$ is the least number of edges whose deletion leaves a locally irregular spanning subgraph (isolated vertices are allowed).

**Conjecture 1.** There is a constant $c$ such that every connected graph with $m$ edges has $I_e(G)\le m/3+c$.

The paper settles paths and cycles exactly ($I_e(C_n)=I_e(P_n)+1$), complete bipartite graphs ($I_e(K_{n,n})=n$, and $0$ when the two sides differ), trees, and complete graphs of triangular order. Cubic graphs are left open.

## Result: the conjecture holds with $c=4/3$ in every graph checked

The excess is $I_e(G)-m/3=(3I_e-m)/3$.

| graphs | count | largest $3I_e-m$ | attained by |
|---|---|---|---|
| all connected, $n=2..10$ | 12.0 million (11,716,571 at $n=10$) | 4, at $n=5$ and $n=8$ only | $C_5$ and $C_8$ alone |
| connected cubic, $n=4..18$ | 45,982 | 3 at $n=4$, 0 for every $n\ge6$ | $K_4$; then $I_e\le n/2$ exactly, with equality for 2 to 28 graphs per order |
| connected subcubic, $n=11..14$ | 356,320 | 4 at $n=11$ and $n=14$, 2 at $n=12,13$ | $C_{11}$ and $C_{14}$ alone |

- **Largest excess $4/3$, only by cycles.** In all of this data the largest $I_e-m/3$ is $4/3$, reached only by the cycles $C_{3k+2}$, where $I_e(C_{3k+2})=k+2$. Cycles show no smaller constant can work, so the data is consistent with $c=4/3$ being best possible.
- **Cubic graphs (open in the paper).** Every connected cubic graph with $6\le n\le18$ has $I_e\le m/3=n/2$; only $K_4$ goes over, by 1. Prisms $C_k\square K_2$ meet $n/2$ exactly for every $k\le9$ tested.
- **Families** (`results/families.txt`): chains of $K_4$ joined by bridges or by shared vertices, rings of diamonds, triangle strips, wheels, prisms, ladders, grids, $C_n^2$; none exceeds $3I_e-m=3$ (only $K_4$ itself reaches 3; $C_5^2=K_5$ gives 2).

## Checks

- `code/ie.c` is an exact solver: iterative deepening on the number of deleted edges, with each degree condition checked as soon as both ends of a kept edge are final.
- `code/brute.py` enumerates deletion sets of increasing size with itertools and tests local irregularity directly. On all connected graphs with $n\le7$ and those with $n=8$ and at most 16 edges (9,650 graphs) the two agree on every graph (`results/second_code_path.txt`).
- Against the paper: paths and cycles satisfy $I_e(C_n)=I_e(P_n)+1$ for $3\le n\le15$, and $I_e(K_{n,n})=n$, $I_e(K_{p,q})=0$ for $p\ne q$ (`results/paths_cycles_complete_bipartite_check.txt`).
- Graph counts come from nauty `geng` (`-c`, with `-d3 -D3` for cubic and `-D3` for subcubic).

## Files

- `code/ie.c`, `code/brute.py`, `code/fams.py`, `code/run.sh`
- `results/all_connected_n2_10.txt`, `results/cubic_n4_18_subcubic_n11_14.txt`, `results/families.txt`, `results/paths_cycles_complete_bipartite_check.txt`, `results/second_code_path.txt`
