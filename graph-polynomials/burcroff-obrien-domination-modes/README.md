# Burcroff–O'Brien Question 8.1: modes of the domination polynomials of $T$ and $T-v$

**Source.** Burcroff and O'Brien, arXiv:2110.00709, Question 8.1. As our literature search quoted it: "Does there exist a tree $T$ and a leaf $v\in V(T)$ such that $D(T)$ and $D(T\setminus v)$ are both unimodal", with no mode of one within distance 1 of a mode of the other. Several modes are allowed.

**Result: no such pair exists on 24 or fewer vertices.**
- Every tree with $n\le24$ has a unimodal domination polynomial.
- For every leaf $v$, $D(T-v)$ is unimodal too.
- Some mode of $D(T)$ is always within distance 1 of some mode of $D(T-v)$.
- The largest gap seen between the two mode sets is 1.

That is 39,299,897 trees and 444,240,627 (tree, leaf) pairs at $n=24$ alone, and 63,242,254 trees in total for $n\le24$.

**Method.**
- `bo.c` computes $D(T,x)$ exactly with a three-state tree DP:
  - in $S$;
  - out of $S$ and dominated by a child;
  - out of $S$ and not yet dominated.
- It recomputes $D(T-v)$ for every leaf $v$.
- Mode sets are compared as intervals; a plateau broken by a different value would be flagged, and none occurred.
- Trees come from nauty `gentreeg`.

**Check.** The DP agrees with brute-force enumeration of dominating sets, for $D(T)$ and every $D(T-v)$, on all 94 trees with 2 to 9 vertices.
