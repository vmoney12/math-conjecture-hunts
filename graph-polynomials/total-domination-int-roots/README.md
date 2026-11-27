# Total domination polynomials can have the integer root −4 (Alikhani–Jafari Conjecture 3.10 is false)

## The conjecture
S. Alikhani and N. Jafari, "On the roots of total domination polynomial of graphs", arXiv 1605.02222 (2016);
J. Discrete Math. Sci. Cryptogr. 23(4) (2020) 795–807. Conjecture 3.10:

> Let G be a graph. If r is an integer root of D_t(G,x), then r ∈ {−3, −2, −1, 0}.

D_t(G,x) = Σ_S x^{|S|} over total dominating sets S (every vertex, including those in S, has a neighbour in S).
The authors prove it when δ(G) ≥ 2n/3 (their Corollary 3.3). Their follow-up papers (arXiv 1910.05776, 2019;
arXiv 2106.06702, 2021) and Shao–Zhao (arXiv 2609.06569, 2026) do not settle it. No source found says it is false
(web search and the citing papers above; zbMATH and MathSciNet were not checked).
(A graph with an isolated vertex has D_t ≡ 0, a degenerate case nobody intends; all examples below have no isolated vertex.)

## Counterexample 1: a 9-vertex unicyclic graph
A 5-cycle with two pendant paths of length 2 attached at the same cycle vertex c. graph6 ``H?`@C`w``.

D_t = 4x^5 + 13x^6 + 15x^7 + 7x^8 + x^9 = x^5 (x+1)^3 (x+4), so D_t(−4) = 0.

Hand check. The leaves force their neighbours u₁, u₂ (on the pendant paths) into S.
- c ∈ S: the two leaves are optional, factor (1+x)^2. On the cycle c–a–b–b'–a'–c, a and a' are dominated by c;
  b needs a or b', b' needs b or a', giving (2x+x^2)^2. Total x^3(1+x)^2 x^2(2+x)^2.
- c ∉ S: u₁, u₂ need the leaves, so both leaves are in S; a needs b, a' needs b'; then a, a' are optional.
  Total x^6 (1+x)^2.
- Sum: x^5(1+x)^2[(2+x)^2 + x] = x^5(1+x)^2(x+1)(x+4).

No graph on 8 or fewer vertices has an integer total domination root outside {−3,…,0} (all graphs checked).
On 9 vertices there are 4 such graphs and on 10 there are 42 (`hits_all_graphs_n9.txt`, `hits_all_graphs_n10.txt`);
every one has root −4, and no integer root below −4 appears up to 10 vertices.

## Counterexample 2: trees, and an infinite family
The spider S(2,2,4,4) (centre with legs of lengths 2, 2, 4, 4; 13 vertices) has D_t = x^7 (x+1)^5 (x+4).
No tree on 12 or fewer vertices has such a root; on 13 to 18 vertices there are 1, 0, 1, 4, 10 and 26 trees
(`hits_trees_n13_to_18.txt`).

**Theorem (proved here).** For every j ≥ 0 the spider S(2,2,4,4,3,…,3) with j legs of length 3 has D_t(−4) = 0.

Proof. Root the tree at the centre. For a leg, let A, B be its total-domination generating functions with the top
vertex in / not in S (top vertex dominated or not), and A', B' the same with the top vertex dominated inside the leg.
Then D_t = x[∏(A_i+B_i) − ∏B_i] + [∏(A'_i+B'_i) − ∏B'_i]. At x = −4:
leg 2: A+B = 12, B = 0, A'+B' = 16, B' = 0; leg 4: A+B = 96, B = −32, A'+B' = 144, B' = −48;
leg 3: A+B = A'+B' = −32, B = B' = 16. For legs 2,2,4,4, ∏B = ∏B' = 0 and ∏(A'+B') = 16²·144² = 4·12²·96² = 4∏(A+B),
so D_t(−4) = −4∏(A+B) + ∏(A'+B') = 0. A leg of length 3 multiplies ∏(A+B) and ∏(A'+B') by the same −32
and leaves ∏B = ∏B' = 0, so the identity persists. ∎ (Also checked exactly for j ≤ 30; S(4,6,8,3^j) likewise for j ≤ 20.)

## How it was checked
1. `verify.py` (pure Python): brute-force enumeration of all vertex subsets for both graphs, then the stated factorisation
   multiplied out and compared coefficient by coefficient, and D_t(−4) evaluated exactly.
2. `totdom.c`: subset DP over open neighbourhoods in C, checked against brute force on 99 random graphs (0 mismatches);
   integer roots found by exact evaluation at the divisors of the lowest coefficient (rational root theorem, Cauchy bound).
3. `tdtree.py`: independent tree DP, checked against brute force on 60 random trees; it reproduces S(2,2,4,4) exactly.
Not checked in Lean (no Lean toolchain on this machine).

## Side result
The companion Conjecture 2.9 ("the total domination polynomial of a graph is unimodal") holds for every graph on
at most 10 vertices and every tree on at most 18 vertices (no counterexample).

Nothing has been posted anywhere.
