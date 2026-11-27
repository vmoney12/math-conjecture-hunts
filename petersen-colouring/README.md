# Smallest counterexample to the Petersen colouring conjecture

Nov 25 to 26, 2026 (US Eastern). Computer-checked, not checked in Lean. Nothing has been posted or submitted anywhere. **No new counterexample found.**

## The question

Goedgebeur et al., arXiv 2608.10028, Problem 9: the smallest bridgeless cubic graph with no Petersen colouring is known to have 52 vertices; is there one with 40 to 50? A Petersen colouring maps the edges of $G$ to the edges of the Petersen graph $P$ so that adjacent edges go to adjacent distinct edges.

## What was searched

The 52-vertex counterexample is 6 copies of the 4-pole $W = P$ minus two adjacent vertices (8 vertices, ports $a_1, a_2, c_1, c_2$) glued along a 10-vertex skeleton with 4 ordinary vertices. The search keeps that shape:

- **Skeleton:** a connected graph whose degree-4 nodes are blocks and whose degree-3 nodes are ordinary vertices. Each skeleton edge becomes one edge of the glued cubic graph, so $n = 8m + t$ for $m$ copies of $W$ and $t$ ordinary vertices.
- **Choices:** at each block, which two skeleton edges go to the $a$-ports (3 choices).
- **Test:** one SAT instance per skeleton, with the 315 allowed port-colour tuples of $W$ (`RW.pkl`) and one assumption per choice (`skel.py`).

Checks on the encoding: it reproduces the 52-vertex counterexample (2 bad choices on skeleton `` Ix`G{PDCW ``, `try52.py`), and every verdict tested by building the full graph and testing it directly agreed (`build.py`; for example all 729 choices on one doubled-edge 48-vertex skeleton).

## Results (all: Petersen-colourable for every choice)

| Blocks | Vertices | Skeletons | Notes |
|---|---|---|---|
| 5 copies of $W$ | 40, 42, 44, 46 | 1 + 7 + 285 + 12,397 | simple skeletons, bridgeless |
| 6 copies of $W$ | 48, 50 | 1 + 28 | simple skeletons |
| 4 copies of $W$ | 40 | 38,740 | simple skeletons |
| $W$ mixed with Petersen minus two edges (adjacent, at distance 1, at distance 2) | 40 to 50 | see `logs/mix_*.out` | `skel2.py` |
| Two blocks joined by two parallel edges | 40 to 46 (5 copies), 48 and 50 (6 copies), 40 (4 copies) | 3 + 37 + 730 + 15,802 + 10 + 216 + 15,734 | `skelm.py` |

**Not covered:** 5 copies on 48 vertices (about 320,000 skeletons; 6,000 checked, `logs/m5t8_0.out`), 4 copies on 42 to 50 (about 490,000 skeletons at 42 alone), and every graph not of this glued form.

## Why some skeletons can be skipped

A smallest counterexample has no 2-edge-cut and no 3-edge-cut with at least two vertices on each side. For a 2-cut, colour each side with the cut replaced by one edge; for a 3-cut, contract the other side to a vertex. The automorphisms of $P$ are transitive on edges and on ordered triples of edges at a vertex, so the two colourings can be matched along the cut. Every edge cut of a skeleton is an edge cut of the glued graph, so `cut3.c` and `cut3.py` keep only skeletons with no cut of size at most 2 and whose 3-cuts each split off one ordinary vertex. This is also why parallel skeleton edges only matter between two blocks.
