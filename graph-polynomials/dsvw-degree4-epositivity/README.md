# Trees with a degree-4 vertex are not e-positive (Dahlberg–She–van Willigenburg)

**Conjecture.** Dahlberg, She and van Willigenburg, "Schur and e-positivity of trees and cut vertices", Electron. J. Combin. 27 (2020), Conjecture 6.1: if a tree $T$ has a vertex of degree $\ge 4$, then its chromatic symmetric function $X_T$ is not $e$-positive.

**Status before this run.**
- Degree $\ge 6$ is proved (Zheng).
- Degree $\ge 5$, and a degree-4 vertex with no leaf neighbour, are proved by Tom, arXiv:2409.12934 (Adv. Appl. Math. 175 (2026)).
- The only open case is maximum degree 4 with every degree-4 vertex adjacent to a leaf.
- DSvW checked all trees up to 12 vertices.

**Result: HELD.**
- Every tree in the open class on up to **20** vertices fails $e$-positivity. That is 408,169 trees, with per-order counts in `counts.txt`.
- The whole conjecture (any tree with a vertex of degree $\ge 4$) was re-run up to 17 vertices. Again, no tree is $e$-positive, which agrees with the proved cases.

**Method.**
- `et.c` enumerates all $2^{n-1}$ edge subsets of each tree, using an $O(1)$ incremental hash of the component-size multiset.
- It forms $X_T=\sum_S (-1)^{|S|}p_{\lambda(S)}$.
- It converts to the $e$-basis with an exact table of $p_\lambda$ in $e$-coordinates (`gen_pe.py`, Newton's identities in exact integers; 128-bit accumulation).
- A tree is $e$-positive only if every $e_\mu$ coefficient is $\ge 0$.
- The trees come from `nauty-gentreeg -p -D4`. The class filter is: maximum degree exactly 4, and every degree-4 vertex has a leaf neighbour.

**Checks.**
- The full $e$-expansions match an independent Python brute force (`ebrute.py`, union-find plus dictionary products) on all trees with 9 and 10 vertices, with 0 mismatches (`cmpdump.py`).
- The class counts for $n \le 11$ agree between the two programs.
- The path $P_9$ comes out $e$-positive, as it should.

The coefficient most often negative is $e_{(n/2,n/2)}$ for even $n$ (for example, $(10,10)$ is negative in 62% of the 20-vertex class trees).
