# Cubic girth-7 graph on 42 vertices with every vertex on exactly three 7-cycles

vgr42_3_7_3.edges (and .g6): a connected cubic graph on 42 vertices, 63 edges, girth 7,
exactly 18 seven-cycles, every vertex on exactly 3 of them (a vgr(42,3,7,3)-graph).
Automorphism group of order 6 (nauty), so not vertex-transitive. Diameter 5, not bipartite.

Construction: a Z3 voltage cover of the 14-vertex cubic graph in base14_63.txt
(line 64 of nauty-geng -c -d3 -D3 14 output, as converted by networkx). Vertex (v,i) -> 3v+i,
edge u-v with voltage a gives (u,i)-(v,i+a mod 3). Voltages, in the edge order of base14_63.txt:
0 0 0 0 0 0 0 0 0 0 0 1 0 2 2 0 2 1 2 1 1

Why it matters: Jajcay, Jooken, Porupsánszki (arXiv 2408.14557; EJC 32(4) P4.51, 2025) give
42 <= n(3,7,3) <= 56 and write "While we do not know whether a smaller vgr(n,3,7,3)-graph exists".
Exoo, Goedgebeur, Jooken, Stubbe, Van den Eede (EJC 33(3) P3.48, Aug 2026) closed lambda = 1, 2, 4
at 42 but list nothing for lambda = 3. With the 2025 lower bound this gives n(3,7,3) = 42.
(42 is the only candidate below 56: n*3 must be divisible by 7 and n even.)

Checks: cover.c (cycles through each fiber representative), checkvgr.py (independent DFS over
all cycles up to length 8) and networkx simple_cycles all agree: girth 7, per-vertex 7-cycle count 3.
Computer-checked, not Lean. Nothing posted.

Search: all Z_m covers giving 42 vertices for m = 3 (509 cubic bases on 14 vertices), 6, 7, 14, 21.
Constant per-vertex counts found: lambda in {0,1,2,3,4,6}. No lambda = 5.

## New (Nov 26, ~6:30 PM ET): vgr(56,4,6,3), so n_v(4,6,3) <= 56
- Exoo et al. EJC 33(3) P3.48 (Aug 2026), Table 5, row "4 6 3 50 1152 60 1" (lower 50, old upper 1152, their new upper 60).
- vgr56_k4_g6_lv3.edges and .g6: 4-regular, girth 6, 56 vertices, every vertex on exactly 3 six-cycles (28 six-cycles). Z_8 lift of base #3877 of q7s.txt (7 vertices, one loop, two semi-edges), voltages 0 0 0 1 0 2 0 5 0 7 5 6 1 4 4.
- Checks: the search's own count, networkx simple_cycles, and a separate DFS count per vertex (each 3). Gap now 50 to 56.
