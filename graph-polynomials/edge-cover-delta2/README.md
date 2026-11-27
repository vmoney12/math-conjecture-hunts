# Csikvári–Oboudi Conjecture 5.2 on edge cover polynomials is false

## The conjecture
P. Csikvári and M. R. Oboudi, "On the roots of edge cover polynomials of graphs",
European Journal of Combinatorics 32 (2011) 1407–1416, Conjecture 5.2:

> Let G be a graph with δ(G) = 2. If E(G,x) has only real roots, then all connected components of G are cycles.

E(G,x) = Σ_k e(G,k) x^k, where e(G,k) is the number of k-edge subsets that touch every vertex (simple graphs).

Status before this note: listed as open (Conjecture 6) in S. Alikhani's survey "Graphs whose certain
polynomials have few distinct roots" (arXiv 1112.0838; ISRN 2013). The companion Conjecture 5.1 (roots in |z| < 4)
was proved by Bencs, Csikvári and Regts (Electron. J. Combin. 28(4) 2021, P4.14), which does not mention 5.2.
Akbari and Oboudi (European J. Combin. 34 (2013)) proved that δ(G) ≥ 3 forces a non-real root.
No source found says 5.2 is false (web search, citing papers read, google-deepmind/formal-conjectures).
**Caveat:** Oboudi's own paper (Filomat 33:1 (2019) 111–120, Lemma 3) prints E(F_2,x) = x^3(x+1)(x+2)(x+3)
for the friendship graph F_2, which is counterexample 1 below, without connecting it to Conjecture 5.2.
So the polynomial is in print; the refutation does not appear to be.

## Counterexample 1 (smallest, 5 vertices): the bowtie F_2
Two triangles sharing one vertex. graph6 `DQ{`. Edges 01 02 12 03 04 34. Degrees 4,2,2,2,2, so δ = 2; connected; not a cycle.

E(F_2,x) = 6x^3 + 11x^4 + 6x^5 + x^6 = x^3 (x+1)(x+2)(x+3). All roots (0,0,0,−1,−2,−3) are real.

Hand check: covers of one triangle {c,a,b} that cover a and b: {ab} (misses c), and 3x^2 + x^3 covering c. So
E = (x + 3x^2 + x^3)^2 − x^2 = x^2 [(1+3x+x^2)^2 − 1] = x^3 (x+3)(x+1)(x+2).

## Counterexample 2 (2-connected, 9 vertices): theta(1,4,5)
A 9-cycle 0-1-…-8-0 with the chord {0,4}. graph6 ``H?bB@`W`` (an isomorphic copy). δ = 2, 2-connected.

E = 12x^5 + 52x^6 + 67x^7 + 38x^8 + 10x^9 + x^10 = x^5 (x+2)^2 (x+3)(x^2+3x+1). All 10 roots real.

So the conjecture also fails with "2-connected" added. Among 2-connected graphs with δ = 2, the search found
no non-cycle with real-rooted E up to 8 vertices, 3 on 9 vertices and 1 on 10 (`hits_2connected_n9_n10.txt`).

## Infinite families (exact computation, not proved)
- Figure-eight C_a·C_b (cycles of lengths a and b sharing one vertex): E real-rooted for every 3 ≤ a ≤ b ≤ 30.
  E = E(C_a)E(C_b) + E(C_a)E(P_{b−1}) + E(P_{a−1})E(C_b).
- Generalized theta θ(t, t+2, t+2, t+4) (two vertices joined by 4 paths of those lengths): E real-rooted for every t = 1..40.
  t = 1: x^5 (x+1)^2 (x+2)^2 (x^3+6x^2+9x+1).
- Among θ(a,b,c) with all lengths ≤ 20 and 4- or 5-path thetas with lengths ≤ 12, the only real-rooted ones are
  θ(1,4,5) and θ(t,t+2,t+2,t+4) for t ≤ 8 (`theta_hits.txt`).

## How it was checked
1. `verify_bowtie.py`, `verify_theta145.py` (pure Python, exact integers): enumerate every edge subset and count covers;
   separately apply inclusion–exclusion E = Σ_{U⊆V} (−1)^{|U|} (1+x)^{e(G−U)}; both agree; then multiply out the
   stated factorisation and compare coefficient by coefficient.
2. `edgecover.c`: inclusion–exclusion in C with 64-bit integers, checked against brute-force enumeration on 80 random graphs (0 mismatches).
3. Real-rootedness of every hit: exact Sturm root counts on the square-free factors (`realroot.py`, sympy).
4. Families: `figure8.py` and `theta.py` use transfer-matrix formulas, cross-checked against `edgecover.c` (0 mismatches on 21 and 83 graphs).
Not checked in Lean (no Lean toolchain on this machine); the bowtie case is a 64-subset hand computation.

Nothing has been posted anywhere.
