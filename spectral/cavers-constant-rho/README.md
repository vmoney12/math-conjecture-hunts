# Cavers et al. problem: constant skew spectral radius implies odd-cycle graph? Held on small graphs

Worked out Nov 27 2026, about 00:38–00:41 UTC. Not posted anywhere. No counterexample; this is a "held" item.

## The problem

Posed by Cavers, Cioabă, Fallat, Gregory, Haemers, Kirkland, McDonald, Tsatsomeros ("Skew-adjacency matrices of graphs", Linear Algebra Appl. 436 (2012) 4512–4529), as restated by Wang–Zhou (arXiv 1310.7313, Problem 2; read through a fetch tool, the 2012 paper itself was not read): if $G$ is connected and the spectral radius $\rho(S)$ is the same for every skew-adjacency matrix $S$ of $G$, must $G$ be an odd-cycle graph (every cycle odd)? Known: the converse holds (odd-cycle graphs have one skew spectrum, Cavers et al.; all orientations share a skew characteristic polynomial iff $G$ has no even cycle); Wang–Zhou answered it for connected bipartite $G$ (then $G$ is a tree). The general case was left open there, and neither Chen–Li–Lian (arXiv 1412.5727) nor Attas–Boussaïri–Zaidi (Arab J. Math. Sci. 24 (2018)) addresses it.

## Checks (`cavers2.py`, `cavers2r.py`; output `cav_all.txt`)

For every connected graph with an even cycle, every orientation up to switching (a spanning tree's arcs fixed, all choices on the other edges), skew spectral radius from $S^TS$:
- **all connected graphs on 4 to 7 vertices** (3, 13, 95, 806 graphs with an even cycle): $\rho$ is never constant; smallest spread $\max\rho - \min\rho$ = 0.236, 0.201, 0.0726, 0.0547.
- **8 vertices**, all 10,975 graphs with an even cycle and at most 16 non-tree edges (this leaves out only the densest graphs): never constant; smallest spread 0.0217.
- **9 and 10 vertices with at most $n+4$ edges** (15,686 and 87,688 graphs): never constant; smallest spread 0.0146 and 0.0072.

The smallest spread falls with $n$ (at $n = 10$ the closest graph, `I?ABA_gf_`, is two 5-cycles sharing an edge plus a triangle, all through one vertex, so its only even cycle is the 8-cycle round the two pentagons), so near-constancy gets easier, but exact constancy never occurs in these ranges.

## Literature check

Read: Wang–Zhou 1310.7313, Chen–Li–Lian 1412.5727, Attas–Boussaïri–Zaidi (2018). Not read: Cavers et al. 2012, and later work citing it. Not exhaustive.
