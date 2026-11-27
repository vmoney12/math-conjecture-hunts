# Orders of k-regular graphs of girth g

Source of the open cases: Eze, Jajcay, Jajcayová, Závacká, "Theoretical and Computational Approaches to Determining Sets of Orders for (k,g)-Graphs", arXiv 2503.06466 (v1, 9 Mar 2025).

Files (edge lists, one "u-v" per edge, vertices numbered from 0):
- k5g5_n34_a.edges, k5g5_n34_b.edges: two non-isomorphic connected 5-regular graphs of girth 5 on 34 vertices. The paper lists 34 as the only undecided order for (5,5) (read from a summary of the paper, not verbatim). OEIS A205295 stops at 32 vertices (90 graphs). With these, the (5,5) orders are all even n from 30.
- k4g6_n37.edges: a connected 4-regular graph of girth 6 on 37 vertices. The paper says order 37 is undecided, but OEIS A058348 already lists 13,504 such graphs (GENREG, 2011), so this case was already settled.
- anneal2.c: the search (simulated annealing over double edge swaps, cost = weighted count of cycles shorter than g, updated incrementally).

Checks: girth, degrees and connectivity checked by the search's own full cycle count and again with networkx. Computer-checked, not Lean. Nothing posted.

Also: k4g7_n83.edges, a connected 4-regular graph of girth 7 on 83 vertices; the paper says verbatim "The existence of (4,7)-graphs of orders 69, 71, and 81 to 83 is still undecided."

Also: k4g7_n82.edges (and .g6), a connected 4-regular graph of girth 7 on 82 vertices with 278 seven-cycles. Built from an 84-vertex Z_m lift by deleting two vertices at distance 4 and adding a perfect matching on the 8 vertices that lost an edge (4 new edges), chosen so no cycle shorter than 7 appears. Checked by the builder's BFS, by networkx, and by an independent girth count. With 81 (Exoo et al. 2026) and our 83, the (4,7) orders 81 to 83 are settled; 69 and 71 remain open.

Tried without success so far: 4-regular girth 7 on 69 and 71 (one-vertex excision from the 70- and 72-vertex lifts found nothing), cubic girth 10 on 74 (best 4), 4-regular girth 8 on 129 (best 10), 5-regular girth 7 on 258 (best 8).

Prior work (checked Nov 26): Exoo, Goedgebeur, Jooken, Stubbe, Van den Eede, EJC 33(3) P3.48 (Aug 2026), Table 6, already found (4,7)-graphs of order 81 and (4,8)-graphs of order 129. It lists no (4,7) graph of order 82 or 83 and no (5,5) graph of order 34.

## New (Nov 26, ~6:20 PM ET): cubic girth 10 on 78 vertices
- k3g10_n78.edges and .g6: a connected cubic graph of girth 10 on 78 vertices, automorphism group of order 12 (so not vertex-transitive).
- Eze et al. (arXiv 2503.06466 v1, DAM 380, 2026): "(3,10): orders 74, 76, 78 undecided" (read from a summary of the paper). Exoo et al. EJC 33(3) P3.48 (Aug 2026), Table 6, has no (3,10) rows.
- Construction: Z_6 voltage lift of a 13-vertex base with edges 0-5, 0-6, 0-11, 1-6, 1-7, 1-9, 2-7, 2-11, 3-8, 3-9, 3-10, 4-8, 4-10, 4-12, 5-9, 5-11, 6-10, 7-12, 8-12 and a semi-edge at 2; voltages 0 0 0 0 0 0 0 2 0 0 0 0 2 0 3 1 1 3 1 3 in that order (semi-edge voltage 3). Found by exhaustive backtracking over all 255,424 such bases; it was the only lift of girth 10.
- Checks: the search's own closed-walk test, networkx girth, and a separate BFS girth count; degrees 3; connected. Computer-checked, not Lean. Nothing posted.
- 74 and 76 still open: Z_m lifts at 76 (N = 1, 2, 4) give nothing, and cutting 2 or 4 vertices out of the 78- and 80-vertex lifts finds nothing.

## New (Nov 26, ~6:30 PM ET): more spectrum orders from an exhaustive Z_m lift search over the open orders
Open lists from Eze et al. (2025), minus the orders Exoo et al. (EJC Aug 2026, Table 6) already found. Each search tries every base multigraph on N vertices (N up to 14 for cubic, 10 for quartic) for each factorization n = N*m and backtracks over voltages.
- k3g12_n196.edges (one graph) and k3g12_n196_all40.g6 (40 non-isomorphic graphs): cubic girth 12 on 196 vertices. Eze et al. list 194 to 202 among (3,12) orders to investigate; Table 6 has 198 and 200 but not 196. Z_14 lifts of 14-vertex bases (example: base #4701 of c14.txt, voltages in the GIRTH line of the search output).
- k4g8_n102, k4g8_n114, k4g8_n119 (.edges and .g6): 4-regular girth 8 on 102, 114 and 119 vertices (Z_17, Z_19, Z_17 lifts of 6-, 6- and 7-vertex bases). Eze et al. list 101-107 and 111-119 as open for (4,8); Table 6 has 112 and 117 only.
- No lift found at the other open orders: (3,11) at 128-138 and 142; (3,12) at 128-150, 154-160, 164-174, 178, 184, 188, 194, 202; (4,8) at 83-89, 91-95, 97-99, 101, 103-107, 109, 111, 113, 115, 116, 118, 121, 122, 125, 127.
- Checks for every graph: the search's own closed-walk test, networkx girth, and a separate BFS girth count; degrees; connected. Computer-checked, not Lean. Nothing posted. Literature check not exhaustive.

## New (Nov 26, ~6:55 PM ET): 5-regular girth 7 on 196, 222, 246 and 258 vertices
Eze et al. (arXiv 2503.06466; read from a summary of the paper) give the known (5,7) orders as 152-168 and 260 up, with 170-258 "to be investigated". Exoo et al. (EJC 33(3) P3.48, Aug 2026, Table 6, read verbatim) found 24 of those orders: 184, 188, 190, 192, 198, 200, 204, 208, 210, 212, 216, 220, 224, 228, 230, 232, 234, 236, 240, 244, 248, 250, 252, 256. None of 196, 222, 246, 258 is there.
- k5g7_n196.edges and .g6: Z_49 lift of K_4 with a loop at every vertex. Edge voltages 01:0, 02:0, 03:0, 12:1, 13:2, 23:11; loop voltages at 0, 1, 2, 3: 18, 3, 8, 14. The search found 1,452 such lifts (not reduced up to isomorphism).
- k5g7_n222, k5g7_n246, k5g7_n258 (.edges and .g6): Z_37, Z_41, Z_43 lifts of K_{3,3} with a loop at every vertex (parts {0,1,2} and {3,4,5}). Edges 03, 04, 05, 13, 14, 15, 23, 24, 25 with voltages 0 0 0 0 1 2 0 3 a, loops at 0-5 with voltages b:
  - 222 (m=37): a=13; loops 14, 10, 15, 6, 16, 3.
  - 246 (m=41): a=6; loops 4, 10, 5, 13, 6, 16. (Over a million lifts printed before the run was stopped.)
  - 258 (m=43): a=6; loops 4, 10, 5, 17, 6, 18. (Over 1.5 million lifts printed before the run was stopped.)
- Lift rule: vertex (u, i) is u*m + i; an edge u-v with voltage x joins (u, i) to (v, i+x mod m); a loop at u with voltage x joins (u, i) to (u, i+x mod m).
- Checks: the search's own closed-walk test, then each graph rebuilt from the formula above in a separate script and checked with networkx girth and a separate BFS girth count; all 5-regular, connected, girth exactly 7. Computer-checked, not Lean. Nothing posted. Literature check not exhaustive.
- Same base at 174 and 186 (m=29, 31): no lift. Orders 2p (194, 202, 206, 214, 218, 226, 254) have no lift from small bases with Z_p (a 2-vertex base always has a 6-cycle or shorter), and cutting 2 vertices out of 184, 188, 198-vertex lifts finds nothing (diameter 5, so no 5 stub pairs at distance 6).

## New (Nov 26, ~7:05 PM ET): 5-regular girth 7 on 182 and 238 vertices
Same sources as the section above: both orders lie in Eze et al.'s 170-258 range, and neither is in Exoo et al. (Aug 2026) Table 6.
- k5g7_n182.edges and .g6: Z_26 lift of a 7-vertex base (all 66,289 7-vertex 5-regular base multigraphs with one semi-edge were searched). Base edges 0-3, 0-4, 0-4, 0-5, 0-5, 1-4, 1-5, 1-6, 2-4, 2-5, 2-6, 3-5, 3-6, 4-6, loops at 1, 2, 3, semi-edge at 6; voltages in that order 0 0 1 0 7 0 11 0 0 20 7 9 23 18 10 4 6 13.
- k5g7_n238.edges and .g6: Z_34 lift of a 7-vertex base. Base edges 0-4, 0-4, 0-5, 0-5, 0-6, 1-4, 1-5, 1-6, 2-4, 2-5, 2-6, 3-4, 3-5, 3-6, loops at 1, 2, 3, semi-edge at 6; voltages 0 1 0 3 0 0 7 9 0 11 22 0 28 12 6 16 2 17.
- Lift rule as above; a semi-edge at u with voltage m/2 joins (u, i) to (u, i+m/2).
- Checks: the search's own closed-walk test (20 lifts each, all also passing the next two checks), then the saved graph rebuilt from the formula in a separate script and checked with networkx girth and a separate BFS girth count; 5-regular, connected, girth exactly 7. Computer-checked, not Lean. Nothing posted. Literature check not exhaustive.
- Lifts over non-abelian groups (A_5, dihedral groups, Z_31 x| Z_3 and others of order 30-93) with 2- to 5-vertex bases found nothing at 170, 172, 174, 176, 180, 186.

## New (Nov 26, ~7:10 PM ET): 5-regular girth 7 on 180 vertices
- k5g7_n180.edges and .g6: Z_36 lift of a 5-vertex base with edges 0-2, 0-2, 0-3, 0-3, 0-4, 1-2, 1-3, 1-4, 2-3, 2-4, 3-4, a loop at 1 and a semi-edge at 4; voltages in that order 0 1 0 5 0 0 8 20 19 33 4 7 18 (semi-edge voltage 18). The exhaustive search over all 602 such 5-vertex bases found 8 lifts, all from this base.
- 180 is in Eze et al.'s 170-258 range and not in Exoo et al. (Aug 2026) Table 6.
- Checks: the search's own closed-walk test, then all 8 lifts and the saved graph (rebuilt from the formula in a separate script) checked with networkx girth and a separate BFS girth count; 5-regular, connected, girth exactly 7. Computer-checked, not Lean. Nothing posted. Literature check not exhaustive.

## New (Nov 26, ~7:25 PM ET): 5-regular girth 7 on 174, 226, 242 and 254 vertices
All four orders are in Eze et al.'s 170-258 range and none is in Exoo et al. (Aug 2026) Table 6.
- k5g7_n174.edges and .g6: Z_29 lift of a 6-vertex base with edges 0-2, 0-3, 0-5, 1-3, 1-4, 1-5, 2-4, 2-5, 3-5, 4-5 and a loop at each of 0-4; voltages in that order 0 0 0 0 0 1 5 3 2 21 4 11 10 13 12. The search over all 6-vertex bases (no semi-edges, since 29 is odd) found 42 lifts, all from this base. Lift rule as above.
- k5g7_n226, k5g7_n242, k5g7_n254 (.edges and .g6): built by pair insertion, not as lifts. Step: in a 5-regular girth-7 graph of diameter 5, pick 4 edges a_i-b_i with the a's pairwise at distance 5 and the b's pairwise at distance 5; delete those 4 edges, add two new adjacent vertices u, v, join u to every a_i and v to every b_i. Every new cycle through u or v then has length at least 7, so the result is 5-regular with girth 7 on 2 more vertices.
  - 226: Z_37 lift on 222 (K_{3,3} plus loops, as above), then two insertions (224, 226).
  - 242: Z_34 lift on 238 (7-vertex base, as above), then two insertions (240, 242).
  - 254: Z_41 lift on 246 (K_{3,3} plus loops), then four insertions (248, 250, 252, 254).
  The .g6 files are the record; the insertion choices aren't reproduced here.
- Checks for each graph: networkx girth, a separate BFS girth count, and a third check that every vertex has exactly 5, 20 and 80 vertices at distances 1, 2 and 3 with no edges inside distance 1 or 2; all 5-regular, connected, girth exactly 7 (174 also rebuilt from the formula). Computer-checked, not Lean. Nothing posted. Literature check not exhaustive.
- Pair insertion needs enough vertex pairs at distance 5; it fails on our 182 and 196 graphs and on Z_53 lifts at 212 (too few far pairs).

## New (Nov 26, ~7:30 PM ET): 5-regular girth 7 on 186, 194, 202, 206, 214 and 218 vertices
All six orders are in Eze et al.'s 170-258 range and none is in Exoo et al. (Aug 2026) Table 6.
- k5g7_n186.edges and .g6: Z_31 lift of the same 6-vertex base as k5g7_n174; voltages 0 0 0 0 0 1 1 11 14 6 9 7 8 2 3 (60 lifts from this base).
- The other four come from one pair insertion (two for 214) on a cyclic lift, same step as for 226, 242, 254:
  - 194: Z_32 lift of the 6-vertex base with edges 0-3, 0-4, 0-5, 1-3, 1-4, 1-5, 2-3, 2-4, 2-5, 3-5, 3-5 and loops at 0, 1, 2, 4; voltages 0 0 0 0 1 2 0 5 10 13 30 6 10 9 15 (192 vertices), then one insertion.
  - 202: Z_40 lift of the 5-vertex base with edges 0-2, 0-3, 0-4, 1-2, 1-3, 1-4, 2-4, 3-4, loops at 0-3 and a semi-edge at 4; voltages 0 0 0 0 4 1 2 31 13 11 3 19 20 (200 vertices), then one insertion.
  - 206: Z_34 lift of the 174 base, voltages 0 0 0 0 0 1 1 4 16 24 5 7 8 2 12 (204 vertices), then one insertion.
  - 214: Z_35 lift of the 174 base, voltages 0 0 0 0 0 1 2 27 4 3 16 5 10 11 9 (210 vertices), then two insertions.
  - 218: Z_36 lift of the 174 base, voltages 0 0 0 0 0 1 1 6 20 2 13 10 8 4 7 (216 vertices), then one insertion.
- Checks for each graph: networkx girth, a separate BFS girth count, and the distance-ball check (5, 20, 80 vertices at distances 1, 2, 3, no edges inside distance 1 or 2); all 5-regular, connected, girth exactly 7 (186 also rebuilt from the formula). Computer-checked, not Lean. Nothing posted. Literature check not exhaustive.
- Still open after this: 170, 172, 176, 178.

## New (Nov 26, ~7:35 PM ET): 4-regular girth 8 on 127 vertices
- k4g8_n127.edges and .g6. Eze et al. list 127 among the open (4,8) orders, and it isn't in Exoo et al. (Aug 2026) Table 6.
- Built from a Z_18 lift on 126 vertices of the 7-vertex base with edges 0-3, 0-3, 0-4, 0-5, 1-4, 1-4, 1-5, 1-6, 2-5, 2-6, 3-4, 3-6, 5-6 and a loop at 2 (voltages 0 2 0 0 0 4 10 0 0 2 15 3 9 5), by inserting one vertex: pick 2 edges whose 4 endpoints are pairwise at distance at least 6, delete them, and join a new vertex to all 4 endpoints. Every new cycle then has length at least 8.
- Checks: networkx girth, a separate BFS girth count, and the distance-ball check (4, 12, 36 vertices at distances 1, 2, 3, no edges inside those layers); 4-regular, connected, girth exactly 8. Computer-checked, not Lean. Nothing posted. Literature check not exhaustive.

## New (Nov 26, ~7:40 PM ET): 4-regular girth 8 on 122 vertices
- k4g8_n122.edges and .g6. Eze et al. list 122 among the open (4,8) orders, and it isn't in Exoo et al. (Aug 2026) Table 6.
- Built from a Z_20 lift on 120 vertices of the 6-vertex base with edges 0-3, 0-3, 0-4, 0-5, 1-3, 1-3, 1-4, 1-5, 2-4, 2-4, 2-5, 2-5 (voltages 0 1 0 0 0 9 3 13 0 7 15 18), by one pair insertion: pick 3 edges a_i-b_i with the a's pairwise at distance at least 6 and the b's pairwise at distance at least 6, delete them, add two adjacent new vertices u, v, and join u to the a's and v to the b's.
- Checks: networkx girth, a separate BFS girth count, and the distance-ball check (4, 12, 36 vertices at distances 1, 2, 3, no edges inside those layers); 4-regular, connected, girth exactly 8. Computer-checked, not Lean. Nothing posted. Literature check not exhaustive.

## New (Nov 26, ~7:45 PM ET): cubic girth 12 on 202 vertices
- k3g12_n202.edges and .g6. Eze et al. list 202 among the (3,12) orders to investigate, and it isn't in Exoo et al. (Aug 2026) Table 6.
- Built from graph #39 of k3g12_n196_all40.g6 (a Z_14 lift on 196 vertices) by three pair insertions (198, 200, 202). For cubic girth 12 the step removes 2 edges a_1-b_1, a_2-b_2 with d(a_1,a_2) >= 10 and d(b_1,b_2) >= 10, adds two adjacent new vertices u, v, and joins u to a_1, a_2 and v to b_1, b_2. Graph #39 has diameter 10 and about one vertex per vertex at distance 10, enough for three steps. Most of the other 39 graphs at 196 have diameter 8 or 9 and allow none.
- Checks: networkx girth, a separate BFS girth count, and the distance-ball check (3, 6, 12, 24, 48 vertices at distances 1 to 5, no edges inside those layers); cubic, connected, girth exactly 12, diameter 10. Computer-checked, not Lean. Nothing posted. Literature check not exhaustive.

## New (Nov 26, ~7:50 PM ET): cubic girth 12 on 194 vertices
- k3g12_n194.edges and .g6. Eze et al. list 194 among the (3,12) orders to investigate, and it isn't in Exoo et al. (Aug 2026) Table 6.
- Built from a Z_12 lift on 192 vertices of the 16-vertex cubic multigraph with edges 0-8, 0-8, 0-11, 1-8, 1-14, 1-15, 2-9, 2-9, 2-12, 3-9, 3-14, 3-15, 4-10, 4-10, 4-13, 5-10, 5-14, 5-15, 6-11, 6-12, 6-13, 7-11, 7-12, 7-13 (voltages in that order 0 1 0 0 0 0 0 1 0 0 0 3 0 1 0 0 0 7 0 2 8 0 5 3), then one pair insertion as for 202.
- Checks: networkx girth, a separate BFS girth count, and the distance-ball check; cubic, connected, girth exactly 12, diameter 10. Computer-checked, not Lean. Nothing posted. Literature check not exhaustive.

## New (Nov 26, ~7:45 PM ET): 4-regular girth 8 on 125 vertices
- k4g8_n125.edges and .g6. Eze et al. list 125 among the open (4,8) orders, and it isn't in Exoo et al. (Aug 2026) Table 6.
- Built from a Z_15 lift on 120 vertices of the 8-vertex base with edges 0-4, 0-4, 0-6, 0-7, 1-4, 1-4, 1-6, 1-7, 2-5, 2-5, 2-6, 2-7, 3-5, 3-5, 3-6, 3-7 (voltages in that order 0 1 0 0 0 4 6 9 0 2 0 11 0 7 4 6), then a pair insertion (122), a one-vertex insertion (123) and another pair insertion (125), each step as described above for 122 and 127.
- Checks: networkx girth, a separate BFS girth count, and the distance-ball check; 4-regular, connected, girth exactly 8, diameter 7. Computer-checked, not Lean. Nothing posted. Literature check not exhaustive.

## New (Nov 26, ~8:55 PM ET): 5-regular girth 7 on 176 vertices
- k5g7_n176.edges and .g6. Eze et al. list 176 among the open (5,7) orders (170 to 258), and it isn't in Exoo et al. (Aug 2026) Table 6.
- A Z_22 lift of the 8-vertex base with edges 0-3, 0-3, 0-5, 0-5, 0-6, 1-4, 1-5, 1-5, 1-7, 1-7, 2-5, 2-6, 2-7, 3-6, 3-6, 3-7, 4-6, 4-7 and loops at 2 and 4 (voltages in that order 0 1 0 9 0 0 0 3 0 5 0 5 12 2 17 15 10 20 1 9). Vertex (u,i) is u*22+i, and an edge u-v with voltage x joins (u,i) to (v,i+x mod 22). The exhaustive voltage search over 54,970 pruned 8-vertex bases found 20 such lifts.
- Checks: networkx girth, a separate BFS girth count, and the distance-ball check (5, 20, 80 vertices at distances 1, 2, 3, no edges inside those layers); 5-regular, connected, girth exactly 7, diameter 5. Computer-checked, not Lean. Nothing posted. Literature check not exhaustive.
