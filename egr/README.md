# Edge-girth-regular graphs: bounds that follow from the vertex version

An egr(n,k,g,λe)-graph is k-regular of girth g with every edge on exactly λe cycles of length g.
A vgr(n,k,g,λv)-graph has every vertex on exactly λv such cycles.

Observation (standard double count). Count pairs (C, e) with C a g-cycle through a vertex v and e an edge of C at v.
Each such C has exactly two edges at v, so $2\lambda_v(v) = \sum_{e \ni v} \lambda_e(e)$.
Hence every egr(n,k,g,λe)-graph is a vgr(n,k,g,kλe/2)-graph, and
$$n(k,g,\lambda_e) \ \ge\ n_{v}(k,g,k\lambda_e/2).$$
(The vgr paper itself says non-existence of vgr graphs gives non-existence of egr graphs; the tables below were not updated with it.)

Sources (tables read verbatim):
- vgr lower bounds: Jajcay, Jooken, Porupsánszki, EJC 32(4) (2025) #P4.51, Table 2 (k = 4, g = 6), from exhaustive generation.
- egr bounds: Goedgebeur, Jooken, Exp. Math. (2025), arXiv 2401.08271v2, Table 2; improved upper bounds in Exoo et al., EJC 33(3) (2026) #P3.48, Table 4 (lower bounds there still cite the 2025 egr paper).

| k g λe | egr bounds as published | vgr row used (λv = 2λe) | consequence |
|---|---|---|---|
| 4 6 15 | 33 to 35 (2026 Table 4) | n_v(4,6,30) = 35 (35/35) | n(4,6,15) = 35, closed |
| 4 6 16 | 33 to 36 | n_v(4,6,32) = 36 (36/36) | n(4,6,16) = 36, closed |
| 4 6 17 | 33 to ∞ | n_v(4,6,34) = 36 | n(4,6,17) ≥ 36 |
| 4 6 12 | 35 to 40 | n_v(4,6,24) ≥ 36 | n(4,6,12) ≥ 36 |
| 4 6 3 | 45 to 57 | n_v(4,6,6) ≥ 46 | n(4,6,3) ≥ 46 |

No other row of the egr tables for k = 3 (g ≤ 8) or k = 4 (g ≤ 6) moves this way, and no egr upper bound improves a vgr upper bound.
This is a corollary of published tables, not a new construction. Nothing posted.

## New: egr(66,4,6,2), so n(4,6,2) <= 66 (Nov 26, 6:10 PM ET)
- Exoo, Goedgebeur, Jooken, Stubbe, Van den Eede, EJC 33(3) P3.48 (Aug 2026), Table 4, row "4 6 2 51 [29] 96 [29] 69 1": lower bound 51, earlier upper bound 96, their new upper bound 69.
- Here: a 4-regular graph of girth 6 on 66 vertices in which every edge lies on exactly 2 six-cycles (44 six-cycles in all, every vertex on 4). Files egr66_k4_g6_le2.edges and .g6.
- Construction: Z_11 voltage lift of a 6-vertex base multigraph with edges 0-2, 0-3, 0-4, 0-5, 1-3, 1-3, 1-4, 1-5, 2-4, 3-5, 4-5 and a loop at 2, voltages 0 0 0 0 0 1 2 5 9 8 1 5 in that order (lift edge (u,a)-(v,a+x mod 11)).
- Checks: the search's own per-edge cycle count; networkx simple_cycles with length bound 6 (132 edges, each count 2); and a separate path count from each edge (each 2). Degrees 4, connected, girth 6. Computer-checked, not Lean. Nothing posted.
- Gap is now 51 to 66.

## New (Nov 26, ~6:30 PM ET): egr(56,4,6,3), so n(4,6,3) <= 56
- Exoo et al. (Aug 2026), Table 4, row "4 6 3 45 [29] 60 [29] 57 1" (lower 45, old upper 60, their new upper 57).
- egr56_k4_g6_le3.edges and .g6: 4-regular, girth 6, 56 vertices, every edge on exactly 3 six-cycles (56 six-cycles). Z_8 lift of base #345 of q7.txt, voltages 0 0 0 0 0 0 2 3 3 4 2 5 6 1.
- Checks: the search's own count, networkx simple_cycles, and a separate path count per edge (each 3). Gap now 45 to 56.
