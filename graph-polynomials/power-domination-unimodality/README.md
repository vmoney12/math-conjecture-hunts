# Power domination polynomial unimodality

**Source.** Brimkov, Patel, Suriyanarayana and Teich, arXiv:1805.10984, Question 1: "For any graph $G$, is $P(G;x)$ unimodal?" Here $p(G,i)$ counts the power dominating sets of size $i$:
1. observe $N[S]$;
2. then, repeatedly, an observed vertex with exactly one unobserved neighbour observes that neighbour.

The authors checked every graph on at most 9 vertices.

**Result: unimodal for every graph on at most 11 vertices.** This covers all 12,005,168 graphs on 10 vertices and all 1,018,997,864 graphs on 11, connected or not. The piece counts add up exactly to OEIS A000088.

**Side result.** The polynomial is *not* always log-concave.
- The smallest failures are two 10-vertex graphs. One has
  $$P=x+9x^2+89x^3+193x^4+246x^5+209x^6+120x^7+45x^8+10x^9+x^{10},$$
  where $9^2<1\cdot 89$. See `nonlc10.txt`.
- On 11 vertices there are 230 such graphs. They are listed in `nonlc11_sample.txt`, which keeps at most 20 per piece.
- Every failure is at the second or third coefficient, where the sequence is still rising, so none breaks unimodality.

**Method.**
- `pd.c` decides power domination for all $2^n$ subsets with bitmask propagation.
- A superset of a power dominating set is power dominating, so each set inherits the answer from any subset with one fewer vertex.
- Graphs come from nauty `geng`. The 11-vertex run used 12 res/mod pieces with the same modulus.

**Check.** On all 208 graphs with 1 to 6 vertices, `pd.c` agrees with a separate brute-force Python implementation of the definition.
