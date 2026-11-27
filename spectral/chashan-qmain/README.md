# Cha–Shan open problem (1): which triples (t²+t+q+2, t+2q, t) are realisable

Worked on Nov 26 2026. Not formalised in Lean. Not posted anywhere.

## The problem

H. Cha, H. Shan, "Graphs with zero as a main eigenvalue of the signless Laplacian", arXiv 2607.17805 (v1, Jul 20 2026, the only version; no journal reference). Read through the arXiv HTML text with a fetch tool.

Q = D + A. An eigenvalue is Q-main if its eigenspace is not orthogonal to the all-ones vector 1. Graphs are connected. For a bipartite graph with classes V+ and V− (|V+| > |V−|), σ is +1 on V+ and −1 on V−, so Qσ = 0.

Theorem 3.2 of the paper: a bipartite G with unequal classes has exactly three Q-main eigenvalues, one of them 0, iff there are positive integers a, b, t with a² > 4b such that G is not semiregular and

  Q²1 − aQ1 + b1 = tσ.

Vertexwise, with s(v) the sum of the degrees of the neighbours of v, this reads

- s(v) = −d(v)² + a·d(v) − (b − t)/2 on V+,
- s(v) = −d(v)² + a·d(v) − (b + t)/2 on V−.

The paper realises the triples (q+4, 2q+1, 1) for q ≥ 3, (5, 3, 1), and (r²+r+3, r+2, r) for r ≥ 2. All of them lie in the family (t²+t+q+2, t+2q, t): the first is t = 1 with q ≥ 3, the other two are q = 1. Section 5, problem (1), says:

> Determine whether the triples (t² + t + q + 2, t + 2q, t) with t ≥ 2 and q ≥ 2 are realizable. If so, can the cyclomatic number be prescribed? The exceptional boundary case (a, b, t) = (6, 5, 1) also remains to be understood.

## Results

1. **(6, 5, 1) is not realisable.** Every bipartite graph that satisfies the (6, 5, 1) equation is semiregular, with degree 2 on V+ and degree 3 on V−, so it has at most two Q-main eigenvalues.
2. **Every triple with t ≥ 1, q ≥ 1 and q ≠ t² + 1 is realisable**, by an explicit connected graph. There are infinitely many for each triple. This covers every case of problem (1) with t ≥ 2, q ≥ 2, except q = t² + 1.
3. **Every triple with q = t² + 1 and t ≥ 2 is realisable as well.** This is the line (2t² + t + 3, 2t² + t + 2, t), where x² − ax + b = (x − 1)(x − (a − 1)). Its t = 1 member is exactly the impossible (6, 5, 1), so this line really is special, but only at t = 1.
   - t = 2, triple (13, 12, 2): an explicit connected graph with 3,552 vertices, checked exactly (`example_t2_q5.g6`).
   - t = 3, triple (24, 23, 3): an explicit connected graph with 2,576 vertices, checked exactly (`example_t3_q10.g6`).
   - t = 4, triple (39, 38, 4): an explicit connected graph with 1,368 vertices, checked exactly (`example_t4_q17.g6`).
   - every t ≥ 4: one 14-class design whose class sizes are positive for every t ≥ 4, proved symbolically in `verify_qt2.py`.

**So the answer to the first question of problem (1) is yes:** every triple (t² + t + q + 2, t + 2q, t) with t ≥ 2 and q ≥ 2 is realisable. Together with the paper's cases, every member of the family with t, q ≥ 1 is realisable except (6, 5, 1).

I did not touch the cyclomatic-number part of the question. All my constructions have large cyclomatic number.

## 1. Proof that (6, 5, 1) is impossible

The equations are s(v) = −d² + 6d − 2 on V+ and s(v) = −d² + 6d − 3 on V−. Every neighbour has degree at least 1, so s(v) ≥ d(v), which forces d ≤ 4 in both classes. The possible multisets of neighbour degrees are:

| class | d | s | neighbour degrees |
|---|---|---|---|
| V+ | 1 | 3 | {3} |
| V+ | 2 | 6 | {2,4}, {3,3} |
| V+ | 3 | 7 | {1,2,4}, {1,3,3}, {2,2,3} |
| V+ | 4 | 6 | {1,1,1,3}, {1,1,2,2} |
| V− | 1 | 2 | {2} |
| V− | 2 | 5 | {1,4}, {2,3} |
| V− | 3 | 6 | {1,1,4}, {1,2,3}, {2,2,2} |
| V− | 4 | 5 | {1,1,1,2} |

Now eliminate types one step at a time.

1. A degree-4 vertex of V− has a degree-1 neighbour in V+. That neighbour's only neighbour must have degree 3, not 4. So V− has no vertex of degree 4. This removes the V+ types {2,4} and {1,2,4}.
2. A degree-1 vertex of V− needs a degree-2 neighbour in V+. The only remaining degree-2 type in V+ is {3,3}, which has no degree-1 neighbour. So V− has no leaves. This removes every V+ type with a 1: {1,3,3}, {1,1,1,3}, {1,1,2,2}. What remains in V+ is: d = 1 {3}, d = 2 {3,3}, d = 3 {2,2,3}.
3. The V− type {1,4} is already gone. The type {2,3} needs a degree-2 neighbour in V+, but a degree-2 vertex of V+ has only degree-3 neighbours. So V− has no vertex of degree 2. This removes the V+ type {2,2,3}, so V+ has degrees 1 and 2 only.
4. Of the degree-3 types in V−, {1,1,4} and {1,2,3} need neighbours of degree 4 or 3 in V+, and none are left. So every vertex of V− has type {2,2,2}.
5. A degree-1 vertex of V+ would make its neighbour have a degree-1 neighbour, which {2,2,2} does not allow. So every vertex of V+ has degree 2.

So G is semiregular, with degrees (2, 3): it is the subdivision of a cubic graph. Then d ∈ span{1, σ}, so Q1 = 2d also lies in span{1, σ}, and Qσ = 0. The Krylov space of 1 has dimension at most 2, so G has at most two Q-main eigenvalues. ∎

Independent checks:
- `verify.py` Part A runs the same pruning mechanically, over all 15 types.
- An exhaustive nauty `genbg` search with maximum degree 4 finds only semiregular solutions. It covers every connected bipartite graph with unequal classes up to 12 vertices, and at 15 vertices every split with |V+| ≥ 9. Those are the only splits the 3 : 2 ratio below allows.
- An integer program over all type counts finds only the semiregular solution.

Also note that taking the inner product of the equation with σ (and using σᵀQ = 0) gives t·n = b(|V+| − |V−|), so here |V+| : |V−| = 3 : 2 and n is a multiple of 5.

## 2. The construction for q ≠ t² + 1

The vertex classes are V+ = X ∪ Y and V− = W ∪ Z.

| class | side | degree | neighbours |
|---|---|---|---|
| X | V+ | q | all in W |
| Y | V+ | t² + 1 | t² in Z, 1 in W |
| W | V− | t² + t + 1 | t² + t in X, 1 in Y |
| Z | V− | q + t | all in Y |

Let L = lcm(q, q + t). The graph has three parts:
- X–W edges: L/q disjoint copies of K_{t²+t, q}. The t² + t side is in X.
- Y–Z edges: L/(q+t) disjoint copies of K_{q+t, t²}. The q + t side is in Y.
- W–Y edges: list W block by block, and Y block by block. Both lists have L vertices. Join the i-th vertex of W to the i-th vertex of Y.

Write a = t² + t + q + 2 and b = t + 2q, so (b − t)/2 = q and (b + t)/2 = t + q. The equation holds class by class:

- **X:** s = q(t²+t+1), and −q² + aq − q = q(t²+t+1).
- **Y:** s = t²(q+t) + (t²+t+1), and (t²+1)(a − t² − 1) − q = (t²+1)(t+q+1) − q = t³ + t²q + t² + t + 1.
- **Z:** s = (q+t)(t²+1), and (q+t)(a − q − t) − (t+q) = (q+t)(t²+1).
- **W:** s = (t²+t)q + (t²+1), and (t²+t+1)(a − t² − t − 1) − (t+q) = (t²+t+1)(q+1) − t − q = t²q + tq + t² + 1.

Each class's two expressions are equal, so the equation holds at every vertex.

The other conditions:
- **Connected.** Each copy is connected. For i < L, positions i and i + 1 lie in the same block of the W list or of the Y list, because both have a block boundary there only when L divides i. So the matching chains all the copies together.
- **Not semiregular.** V+ has the degrees q and t² + 1, and V− has t + q and t² + t + 1. These differ exactly when q ≠ t² + 1.
- **Unequal classes.** t·n = b(|V+| − |V−|) with t, b > 0.
- **a² > 4b.** This is clear, since a > b + 2.

So Theorem 3.2 gives exactly three Q-main eigenvalues: 0 and the two roots of x² − ax + b. `verify.py` checks this conclusion without using the theorem. It shows that the Krylov matrix [1, Q1, Q²1, Q³1] has exact rank 3, and the equation together with Qσ = 0 gives Q³1 = aQ²1 − bQ1. Using kL in place of L gives infinitely many graphs for each triple.

Some cases:
- t = q = 1 gives exactly the paper's 9-vertex tree for (5, 3, 1).
- The smallest new case, t = q = 2 with triple (10, 6, 2), has 24 vertices and 44 edges: two copies of K_{6,2} and one K_{4,4}, joined by a 4-edge matching. It is in `example_t2_q2.g6`, and its V+ vertices are listed in `example_t2_q2_Vplus.txt`.

## 3. The case q = t² + 1

Here a = 2t² + t + 3, b = 2t² + t + 2, (b − t)/2 = t² + 1 and (b + t)/2 = t² + t + 1. Put p = t² + 1, e = t² + t + 1, and measure each degree from these:

  ε(v) = d(v) − p on V+,  ε(v) = d(v) − e on V−.

Substituting into the vertex equations (s(v) = d(v)·e + Σ_{u~v} ε(u) on V+, and similarly on V−), they become

  Σ_{u~v} ε(u) = −ε(v)(t² + ε(v))   for v ∈ V+,
  Σ_{u~v} ε(u) = −ε(v)(t² + t + ε(v))   for v ∈ V−.

### Why the construction of section 2 cannot work here

**Lemma.** The only semiregular solution has degrees (p, e), that is ε ≡ 0.

Proof. Let the degrees be d+ and d−, and put c = a − d+ − d−. The V+ equation reads d+d− = −d+² + ad+ − p, so p = d+·c. Subtracting the V− equation gives (d− − d+)·c = t. Now a = d+ + d− + c = (2p + t)/c + c. Writing X = 2t² + t + 2 = 2p + t, this says X/c + c = X + 1, so (c − 1)(c − X) = 0. Since c divides p < X, c = 1, so d+ = p and d− = p + t = e. ∎

So any connected solution containing a vertex with ε ≠ 0 is automatically not semiregular. Section 2's graph needs two degrees in each class, q and t² + 1, which coincide here, so a different idea is needed.

### The design for t ≥ 4

Split V+ and V− into classes by the value of ε ∈ {−2, −1, 0, 1, 2}, and within a class by how many neighbours a vertex has in each class of the other side. Fourteen such vertex types suffice. Each row gives the number of neighbours with ε = −2, −1, 0, 1, 2 on the other side.

| side | ε | −2 | −1 | 0 | 1 | 2 |
|---|---|---|---|---|---|---|
| V+ | −2 | 0 | 0 | 0 | 2 | t² − 3 |
| V+ | −2 | 0 | 0 | 1 | 0 | t² − 2 |
| V+ | −1 | 0 | 1 | 0 | t² − 2 | 1 |
| V+ | 0 | 0 | 0 | t² + 1 | 0 | 0 |
| V+ | 1 | 1 | t² | 0 | 1 | 0 |
| V+ | 2 | t² + 1 | 2 | 0 | 0 | 0 |
| V+ | 2 | t² + 2 | 0 | 1 | 0 | 0 |
| V− | −2 | 0 | 0 | 0 | 2 | t² + t − 3 |
| V− | −1 | 0 | 1 | 0 | t² + t − 2 | 1 |
| V− | −1 | 0 | 2 | 0 | t² + t − 5 | 3 |
| V− | 0 | (t² + t)/2 | 0 | 1 | 0 | (t² + t)/2 |
| V− | 1 | 1 | t² + t | 0 | 1 | 0 |
| V− | 1 | 3 | t² + t − 3 | 0 | 2 | 0 |
| V− | 2 | t² + t + 1 | 2 | 0 | 0 | 0 |

For each row, the entries add up to the degree p + ε or e + ε, and the ε-weighted sum is the right-hand side above. For example, the V+ row with ε = 1 has degree 1 + t² + 1 = t² + 2 = p + 1, and ε-sum −2 − t² + 1 = −(t² + 1) = −1·(t² + 1).

The number of vertices of each type is given by explicit polynomials N_i(t) with integer coefficients, listed in `verify_qt2.py`. They make the edge count between every pair of classes agree from both sides (25 polynomial identities). Every N_i is a product of factors that are positive for t ≥ 4. The test used is that each factor P has P(4 + u) with non-negative coefficients. The factor that fails at t = 3 is 2t⁴ − 5t³ − 6t² − 20t − 12, in the size of the second V−, ε = −1 type.

**From the design to a graph.** Fix t ≥ 4 and take k·N_i(t) vertices of type i. Between a V+ class and a V− class, the required degrees are bounded by a constant (about t²), while the classes grow linearly in k. By the Gale–Ryser theorem, a simple bipartite graph with those degrees exists once k is large: for r below the largest degree on one side, the sum of the r largest degrees on the other side is bounded, while Σ min(degree, r) grows with k; for larger r both sides equal the edge count. Edges for different class pairs join different vertex pairs, so their union is a simple bipartite graph. Take any connected component that contains a vertex with ε ≠ 0. The equation is local, so it still holds there.

**Exactly three Q-main eigenvalues.** In that component, d ∉ span{1, σ} by the lemma, so 1, Q1 = 2d and Q²1 = aQ1 − b1 + tσ are linearly independent. Also Q³1 = aQ²1 − bQ1, because Qσ = 0. So the Krylov space of 1 has dimension exactly 3, and the Q-main eigenvalues are the roots of x³ − ax² + bx: 0, 1 and a − 1. Taking the inner product of the equation with σ also gives t·n = b(|V+| − |V−|), since σᵀQ = 0, so the classes are unequal. This does not rely on Theorem 3.2.

### Explicit graphs for small t

The design above needs t ≥ 4, and its smallest graphs are large (13,049,238 vertices before scaling at t = 4). For small t, a linear program over vertex types, with degrees restricted to p + {−2, …, 2} and e + {−2, …, 2} plus leaves, followed by an integer program for the fewest types (`restr.py`), finds much smaller designs. `realise3.py` builds them with a greedy bipartite matching and checks a component exactly with `check_sparse.py`.

- t = 2, (13, 12, 2): 3,552 vertices, 7,576 edges, V+ degrees {1, 3, 5, 6, 7, 8}, V− degrees {2, 3, 4, 5, 7, 9}. `example_t2_q5.g6`, V+ vertices in `example_t2_q5_Vplus.txt`. Q-main eigenvalues 0, 1, 12.
- t = 3, (24, 23, 3): 2,576 vertices, 12,910 edges, only 7 vertex types. V+ degrees {1, 10, 11, 12}, V− degrees {11, 13}. `example_t3_q10.g6` and `example_t3_q10_Vplus.txt`. Q-main eigenvalues 0, 1, 23.
- t = 4, (39, 38, 4): 1,368 vertices, 12,276 edges. V+ (756 vertices) degrees {1, 15, 16, 17, 19}, V− (612 vertices) degrees {1, 19, 21, 22, 23}. `example_t4_q17.g6` and `example_t4_q17_Vplus.txt`. Q-main eigenvalues 0, 1, 38.
- t = 5, (58, 57, 5): 798 vertices, 10,634 edges, 8 vertex types. V+ degrees {1, 26, 27, 28}, V− degrees {29, 31}. `example_t5_q26.g6` and `example_t5_q26_Vplus.txt`. Q-main eigenvalues 0, 1, 57.

Each of these was checked twice: by `check_sparse.py`, and by the original dense checker `check` in `verify.py` (exact Krylov rank 3 with sympy).

`check_sparse.py` checks, exactly in integers: bipartite with the stated classes, the equation Q²1 − aQ1 + b1 = tσ at every vertex, Q³1 = aQ²1 − bQ1, a nonzero 3 × 3 minor of [1, Q1, Q²1], connected, not semiregular, unequal classes. It also computes the Q-main eigenvalues numerically.

## Checks

`python3 verify.py 6 8` prints Part A CONFIRMED and Part B ALL CONFIRMED. For every t ≤ 6, q ≤ 8 with q ≠ t² + 1 (47 triples, graphs up to 980 vertices), it checks:
- bipartite with the stated classes, and connected;
- not semiregular;
- the equation, exactly in integers;
- the exact Krylov rank, which is 3;
- numerically, that the Q-main eigenvalues are 0 and the roots of x² − ax + b.

`python3 verify_qt2.py` prints ALL CONFIRMED. For the 14-type design it checks symbolically, as identities in t: each type's degree and ε-sum; that every neighbour count is a non-negative integer for t ≥ 4; the 25 edge-balance identities; and that every factor of every class size, and of the common denominator, is positive for t ≥ 4.

`realise3.py t` finds a small design for one t, builds the graph and checks it with `check_sparse.py`.

## Status as far as I can find

- arXiv shows only v1 (Jul 20 2026).
- The Pith page lists no citing papers or follow-ups, and only a machine-written review.
- Web searches (again on Nov 26, 04:45 UTC) found no later work on these triples.

## Caveat

I read the paper as a converted text rendering. The coordinate form of the equation and the statement of Theorem 3.2 match the formulas the paper prints. Part B does not depend on Theorem 3.2, because the main eigenvalues are checked directly. Part A uses only the equation and the definition of semiregular.
