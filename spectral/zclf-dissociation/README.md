# Counterexamples to Zhou–Chen–Li–Fan Conjecture 1 (least spectral radius of unicyclic graphs with given dissociation number)

Found Nov 26 2026. Computer-checked:
- exact characteristic polynomials with root isolation (sympy), plus 50-digit eigenvalues (mpmath);
- dissociation numbers by brute force and by an independent tree DP;
- an exhaustive nauty search of all connected unicyclic graphs up to 18 vertices.

Not formalised in Lean. Not posted anywhere.

## The paper

Y. Zhou, Y. Chen, D. Li, D. Fan, "Minimizing the spectral radius of unicyclic graphs with fixed order and dissociation number", arXiv 2610.38539. I read the arXiv HTML page on Nov 26 2026. It shows no version line, erratum or journal reference.

### Notation

- U_{n,φ}: the connected unicyclic graphs of order n with dissociation number φ.
- Dissociation number φ: the size of a largest vertex set S such that G[S] has maximum degree at most 1.
- S_2(C_k): the 2-subdivision of C_k, which is C_{3k}. Its original vertices w_1, ..., w_k sit at every third position.
- G • p_2(...): attaches pendant P_3-paths at the w_i.
- (x)^{[m]}: m entries equal to x.
- (x)_1: one extra pendant vertex at that w_i.
- 𝔟p_2: the "balanced" placement. The heavier w_i are spread evenly around the cycle (the paper's unnumbered claim after Theorem 4).

### Conjecture 1

Let ⌊2n/3⌋ ≤ φ ≤ n−5, k = n−φ, and ⌊(n−3k)/2⌋ ≡ r (mod k).

If n−k is even:

  G* = S_2(C_k) • 𝔟p_2( ((n−2r−k)/(2k) − 1)^{[k−r]}, ((n−2r−k)/(2k))^{[r]} ),

and the odd case is analogous with one pendant vertex added.

Take r = 1 and write (n−3k)/2 = kq + 1. Then G* is C_{3k} with q+1 pendant P_3-paths at one original vertex and q at each of the others. There is only one heavier vertex, so 𝔟 makes no difference and G* is a single graph.

The paper's final remarks say: "By Theorem 3, if φ is even, we obtain that the extremal graph is uniquely determined when r=0,1,4."

## Smallest counterexample: n = 17, φ = 12

Here k = 5, r = 1 and q = 0.

- **Conjectured G\*:** C_15 with one pendant P_3-path. ρ = 2.0966853077.
- **Competitor A:** C_15 with two pendant vertices, at original vertices w_1 and w_3 (cycle positions 0 and 6). φ(A) = 12, ρ(A) = 2.0892644258.

A is also in U_{17,12}, and ρ(A) < ρ(G*). So G* is not the minimiser.

The exhaustive search of all connected unicyclic graphs on 17 vertices (geng -c 17 17:17, no degree limit) finds A as the unique minimiser for φ = 12. Its graph6 is `P??????_B?I?a?B??o@E?CK?`.

## A whole family (φ even, r = 1)

The competitor keeps q P_3-paths at every original vertex and adds two single pendant vertices.

| k | q | n | φ | ρ(G*) conjectured | ρ(competitor) | gap |
|---|---|---|---|---|---|---|
| 5 | 0 | 17 | 12 | 2.096685308 | 2.089264426 | 0.0074 |
| 6 | 0 | 20 | 14 | 2.094847779 | 2.078515949 | 0.0163 |
| 7 | 0 | 23 | 16 | 2.094082121 | 2.073462229 | 0.0206 |
| 5 | 1 | 27 | 22 | 2.309397776 | 2.304933507 | 0.0045 |
| 6 | 1 | 32 | 26 | 2.308070876 | 2.294986161 | 0.0131 |
| 7 | 1 | 37 | 30 | 2.307560156 | 2.290638611 | 0.0169 |
| 5 | 2 | 37 | 32 | 2.507408156 | 2.504663025 | 0.0027 |
| 6 | 2 | 44 | 38 | 2.506427831 | 2.495544004 | 0.0109 |
| 7 | 2 | 51 | 44 | 2.506075831 | 2.491815455 | 0.0143 |

All nine cases are inside the conjecture's range ⌊2n/3⌋ ≤ φ ≤ n−5, and all are checked exactly.

At n = 20 the competitor is again the unique minimiser. That comes from a search of unicyclic graphs with maximum degree ≤ 4. The search is complete here because its minimum is below √5, and any graph with a vertex of degree ≥ 5 has ρ ≥ √5.

The gap shrinks slowly as q grows for k = 5. For k = 6 and k = 7 it stays above 0.01 throughout the range tested. So this is not a small-n accident.

## The paper's proved theorems also fail at small n

### Theorem 3

Theorem 3 says: for φ ≤ n−3, G* ∈ G_1^* when φ is even and G* ∈ G_2^* when φ is odd. The family above contradicts it (n = 17, 20, ...).

### Theorems 4 and 2(ii): exhaustive search, all unicyclic graphs, n = 12..18

For each (n, φ) I took the minimum over every graph of the theorem's shape with the right order and φ, so the 𝔟 reading does not matter.

| claim | n | φ | best graph of the theorem's shape | true minimum | true minimiser |
|---|---|---|---|---|---|
| Thm 4 (φ = n−3) | 16 | 13 | 2.2949861606 | 2.2749936451 | triangle with a 13-vertex tree on one corner |
| Thm 4 | 17 | 14 | 2.3211773026 | 2.2919389153 | triangle with a 14-vertex tree |
| Thm 4 | 18 | 15 | 2.3601002113 | 2.3410551231 | C_6 with a 9-vertex tree, plus a pendant vertex and a P_3 at the opposite vertex |
| Thm 4 | 19 | 16 | 2.3743979743 | ≤ 2.3593992046 (degree ≤ 4 search) | triangle with a 16-vertex tree |
| Thm 2(ii) (φ = n−2), φ even | 12 | 10 | 2.3429230828 | 2.3170168467 | triangle with a 9-vertex tree |
| Thm 2(ii), φ even | 16 | 14 | 2.5364669581 | 2.5117870178 | triangle with a pendant P_3 and an 11-vertex tree |

Every row except n = 19 is checked exactly in `verify.py`. The n = 19 row is in the search log only.

Theorem 2(ii) for odd φ also fails at n = 15, but only under my reading of its odd-case formula. The extracted text gives an order that does not add up, so I leave that case out of the claims.

Everything else from n = 12 to 18 matches the paper. That includes the three Table 1 values I can reach (n = 18, 19, 20: 2.11040, 2.12322, 2.14707), which supports my reading of the notation. See `search/compare_with_paper.log`.

### Where the proof goes wrong (my reading, not checked line by line)

The proof's Claim 1 puts G* in the form C_q • p_{≤2}(...): a cycle with pendant paths of length at most 2. Claim 2 then gives q = 3k.

- The Theorem 2 and 4 failures have deeper trees, and most have a triangle, so they break Claim 1 or Claim 2.
- The n = 17 competitor does have Claim 1's form, with two pendant P_2's. So for Conjecture 1 the gap is in the later step that rules out two single pendant vertices when φ is even.

### Two smaller formula slips

- At φ = ⌊2n/3⌋ with n < 3k (for example n = 13, φ = 8 and n = 14, φ = 9), the formulas in Theorem 3 and Conjecture 1 ask for a negative number of paths. The true minimiser there is the cycle C_n.
- The odd-case second exponent is (n−2r−k)/(2k) in Conjecture 1 but (n−2r−k−1)/(2k) in G_2^*.

## Status, as far as I can find

- 2610.38539 appeared in Oct 2026. The page shows no newer version or erratum.
- Huang–Liu–Yang (arXiv 2603.14791) and Huang–Yang (arXiv 2607.04324) work on connected graphs, not unicyclic ones. Neither mentions this conjecture.
- Web searches found no follow-up or refutation.

## How it was checked

- `verify.py` (prints ALL CONFIRMED). For each claimed-minimiser and competitor pair:
  - both are connected unicyclic graphs of the same order, and they are not isomorphic;
  - φ agrees by brute force over all subsets (n ≤ 20) and by a tree DP after cutting a cycle edge. The DP is tested against brute force on 300 random unicyclic graphs.
  - the largest roots of the integer characteristic polynomials sit in disjoint rational intervals (sympy, width 1e-14);
  - the same holds again with 50-digit mpmath eigenvalues.
- `search/diss.cpp`: reads graph6, computes φ by branch and bound and ρ by Eigen, and keeps the minimum ρ per φ with all ties. `search/chk.cpp` checked the branch and bound against brute force with no mismatches (12,346 graphs at n = 8 and 20,000 at n = 11).
- `search/minimisers_n12.txt` … `n18.txt`: all connected unicyclic graphs (`nauty-geng -c n n:n`). `..._n19_maxdeg4.txt` and `..._n20_maxdeg4.txt` use `-D4`.
- `search/compare_with_paper.py` compares each theorem's predicted graph, minimised over placements and filtered to the right order and φ, with the search.
- `search/minimiser_shapes.txt` describes each minimiser.

## Caveats

- I read the paper through the arXiv HTML page, using a fetch tool. The symbols 𝔟 and the subscript 1 are not defined in the paper, so my reading is set out above. The r = 1 counterexample does not depend on 𝔟.
- The theorem failures rest on reading Theorems 2, 3 and 4 as stated (minimiser over all of U_{n,φ}, with no lower bound on n). The paper states no such bound.
