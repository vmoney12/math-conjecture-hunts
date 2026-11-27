# Most edges with no cycle of length 3 or 4 mod 6

Nov 25, 2026 (evening, US Eastern). Computer-checked, not checked in Lean. Nothing has been posted or submitted anywhere.

## The problem

$\mathrm{ex}(n, \mathcal{C}_{3,4 \bmod 6})$ is the most edges an $n$-vertex graph can have when no cycle has length $\equiv 3$ or $4 \pmod 6$. $\mathrm{ex}(n, \mathcal{C}_{0,4 \bmod 6})$ is the same with residues 0 and 4.

Takahiro Ueoro, arXiv 2608.06698 (Oct 27, 2026), says the exact values of both are not known. It gives these lower bounds and no upper bounds:

- $\mathrm{ex}(n, \mathcal{C}_{0,4 \bmod 6}) \ge 3\lfloor (n-1)/2 \rfloor$, from a cactus of triangles.
- $\mathrm{ex}(n, \mathcal{C}_{3,4 \bmod 6}) \ge 3\lfloor (n-2)/2 \rfloor$, from $\lfloor (n-2)/2 \rfloor$ internally disjoint paths of length 3 between two vertices (every cycle has length 6).

## Results

**1. A denser construction for residues 3 and 4.** Let $B$ be the wheel $W_5$ with every spoke subdivided once (graph6 `J?AADBOQP{?`). It has 11 vertices and 15 edges, and its cycles have lengths 5, 6, 7 and 8 only. Glue $k$ copies of $B$ in a chain, each sharing one vertex with the next. Every cycle stays inside one copy, so

$$\mathrm{ex}(n, \mathcal{C}_{3,4 \bmod 6}) \ge \tfrac32 (n-1) \qquad \text{for } n \equiv 1 \pmod{10}.$$

This beats $3\lfloor (n-2)/2 \rfloor = \tfrac32 n - \tfrac92$ by 3. Filling the remainder with the best small blocks gives, for every $n$,

$$\mathrm{ex}(n, \mathcal{C}_{3,4 \bmod 6}) \ge \tfrac32 (n-1) - \delta(n \bmod 10),$$

with $\delta = 0, 0.5, 1, 1.5, 1, 1.5, 1, 0.5, 1, 0.5$ for $n \bmod 10 = 1, 2, \dots, 9, 0$. That beats the stated bound by 3 when $n \equiv 1$, by 2 for other odd $n$, by 1 when $n \equiv 0, 2, 8 \pmod{10}$, and ties it when $n \equiv 4, 6$.

**2. Exact values for $n \le 18$.** Every cycle lies inside one block (2-connected piece), so $\mathrm{ex}(n)$ is the best way to fill a tree of blocks: maximize $\sum_i b(a_i)$ subject to $\sum_i (a_i - 1) = n - 1$, where $b(a)$ is the most edges of a 2-connected $a$-vertex graph in the class (a single edge counts as a block with $a = 2$, $b = 1$). I computed $b(a)$ exactly for $a \le 16$ (and $b(17) = 23$ and $b(18) \le 25$ for residues 3, 4) by listing every 2-connected graph at each edge count, from the top down, with nauty's `geng`.

| $n$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| block max $b(n)$, residues 3, 4 | – | 5 | 6 | 8 | 10 | 11 | 13 | 15 | 15 | 17 | 18 | 20 | 21 | 23 | $\le 25$ |
| $\mathrm{ex}(n, \mathcal{C}_{3,4 \bmod 6})$ | 3 | 5 | 6 | 8 | 10 | 11 | 13 | 15 | 16 | 17 | 18 | 20 | 21 | 23 | 25 |
| stated bound $3\lfloor (n-2)/2\rfloor$ | 3 | 3 | 6 | 6 | 9 | 9 | 12 | 12 | 15 | 15 | 18 | 18 | 21 | 21 | 24 |
| $\mathrm{ex}(n, \mathcal{C}_{0,4 \bmod 6})$ | 4 | 6 | 7 | 9 | 10 | 12 | 13 | 15 | 16 | 18 | 19 | 21 | 22 | | |
| stated bound $3\lfloor (n-1)/2\rfloor$ | 3 | 6 | 6 | 9 | 9 | 12 | 12 | 15 | 15 | 18 | 18 | 21 | 21 | | |

The 11-vertex block $B$ is the unique 2-connected extremal graph at $n = 11$. Other extremal blocks: $n = 7$ `FCR`o`, $n = 8$ `G?q`qg`, $n = 10$ `I?ABCfGN?`, $n = 15$ `N????A?O@?B?@`|O@^?`.

**3. Residues 0 and 4.** For every $a \le 16$, $b(a) \le \tfrac32(a-1)$, with equality only for the triangle. So for $n \le 16$, $\mathrm{ex}(n, \mathcal{C}_{0,4 \bmod 6}) = \lfloor \tfrac32 (n-1) \rfloor$: the triangle cactus is optimal, plus one pendant edge when $n$ is even (a trivial +1 over the stated bound).

## What this does not settle

Both constructions have slope $\tfrac32$. Whether $\mathrm{ex}(n, \mathcal{C}_{3,4 \bmod 6}) \le \tfrac32 (n-1)$ for all $n$ is open: it would follow if no 2-connected graph in the class has more than $\tfrac32(a-1)$ edges, and that holds for $a \le 18$ (the best ratio is $B$'s exactly $\tfrac32$). A larger block beating that ratio would raise the slope.

## Checks

- `cl.c`: lists graphs (graph6 on stdin) with no cycle in the given residues mod 6, by depth-first search over simple cycles.
- `exact.sh`: block maxima $b(a)$ (logs `exact34.log`, `exact04.log`).
- `dp.py`: combines blocks into $\mathrm{ex}(n)$ (`dp-output.txt`).
- `brute.sh`: an independent check of the combining step over all graphs, not just 2-connected ones. It matches `dp.py` for residues 3, 4 at $n \le 14$ and residues 0, 4 at $n \le 11$ (`brute34.log`, `brute2.log`).
- `verify.py`: uses networkx, sharing no code with `cl.c`. It confirms $B$'s cycle lengths, checks the glued graphs on 21, 31 and 51 vertices (30, 45 and 75 edges, no bad cycle), and finds no disagreement with `cl.c` on 600 random graphs (`verify-output.txt`).
- Sanity check against a proved result: the same pipeline, run for residues 0, 3 and 4, reproduces the paper's Corollary 1.4, $\mathrm{ex}(n, \mathcal{C}_{0,3,4 \bmod 6}) = \lfloor \tfrac{11}{8} n - \tfrac74 \rfloor$, at every $n \le 14$ (`exact034.log`).
- 18 vertices: no 2-connected graph with 26 to 34 edges is in the class (`b34_18_*.txt` are empty, finished Nov 26, 2:20 AM ET), and no 18-vertex graph without 3- and 4-cycles has 35 or more edges. So $b(18) \le 25$; $B$ glued to the 8-vertex block gives 25, so $\mathrm{ex}(18) = 25$.
- `cl2.c`: a faster checker (tries forbidden lengths shortest first) used from 17 vertices on; it agrees with `cl.c` on all 2-connected graphs tested at 11, 13 and 15 vertices.

Rerun: `gcc -O2 -o cl cl.c && ./exact.sh tf "3 4" C34 5 6 7 8 9 10 11 12 13 14 15 16 && python3 dp.py && python3 verify.py`.
