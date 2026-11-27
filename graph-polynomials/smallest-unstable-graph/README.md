# A non-stable graph on 14 vertices (Brown–Cameron's bound was 25)

## Background

J. I. Brown and B. Cameron, *On the stability of independence polynomials*, Electron. J. Combin. 25(1) (2018) #P1.46.

The independence polynomial is
$$i(G,x)=\sum_k i_k x^k,$$
where $i_k$ counts the independent $k$-sets. $G$ is **stable** when every root of $i(G,x)$ has real part at most 0.

- Section 3 of the paper reports that every graph on up to 10 vertices is stable.
- Section 5 says the smallest non-stable graph has more than 10 vertices, and that "our arguments show that it is at most 25". It adds that it "would be interesting to locate the extremal graph."
- This is stated in the text, not as a numbered problem or a conjecture.

## Result

**A non-stable graph on 14 vertices.** Let
$$G_{14}=\overline{K_6}\vee 2K_4,$$
which is 6 independent vertices, each joined to every vertex of two disjoint copies of $K_4$. It has 14 vertices and 60 edges.

Since $i(A\vee B)=i(A)+i(B)-1$,
$$i(G_{14},x)=(1+x)^6+(1+4x)^2-1=1+14x+31x^2+20x^3+15x^4+6x^5+x^6.$$
Exactly two of its roots have positive real part, numerically $\approx0.0134\pm1.553i$. The count is certified exactly, as described below.

So the smallest non-stable graph has between 12 and 14 vertices.

**Every graph on 11 vertices is stable.** `gstab.c` checked all 1,018,997,864 graphs on 11 vertices from nauty's `geng` (the total matches OEIS A000088). It computes $i(G,x)$ by the recursion $i(G)=i(G-v)+x\,i(G-N[v])$, skips graphs with independence number at most 3 (stable by the paper's Proposition 2.1), and runs a long-double Routh test that also flags tiny pivots. None of the 880,105,560 graphs with independence number at least 4 was flagged. As a check, the program flags $G_{14}$ and passes every graph on 10 vertices, as the paper reports. This is a floating-point test with a guard, not an exact proof for each graph.

**Nearby graphs.**
- $K_9\vee\overline{K_6}$ (15 vertices, $i=(1+x)^6+9x$) is also not stable.
- $K_8\vee\overline{K_6}$ (14 vertices, $i=(1+x)^6+8x$) has the roots $\pm i$ exactly on the imaginary axis, because $(1+i)^6=-8i$. So it is stable, but only just.
  - Splitting the $K_8$ into $2K_4$ adds $16x^2$, and that pushes this pair of roots across the axis.

**Among joins, 14 is the minimum.** We tested every join $G_1\vee G_2$ with both parts on at most 10 vertices, using one polynomial per distinct $(i(G_1),i(G_2))$ pair (`stab_joins_14.txt`):
- every such join of order 11, 12 or 13 is stable;
- at order 14 exactly 4 polynomial pairs are non-stable.

Joins of order 12 and 13 with a side of 11 or 12 vertices were not covered.

A random local search over general graphs on 11, 12 and 13 vertices (`hill.py`) found nothing non-stable. Neither of these settles orders 12 and 13 for non-join graphs. A full scan of 12 vertices (about 165 billion graphs) would take roughly 8 hours here and was not run.

## Complete bipartite graphs (Problem 1 of the same paper)

Brown and Cameron's Problem 1 asks whether all complete bipartite graphs are stable. G. Chen, B. Ning and J. Tu settled it in arXiv:2505.24381 (May 2025):
- $K_{2,n}$ and $K_{3,n}$ are stable;
- $K_{m,m+k}$ is stable for $k\le6$, and for any fixed $k$ once $m$ is large;
- $K_{m,\ell m}$ is not stable for every rational $\ell>1$ once $m$ is large.

They give no explicit smallest case. Using $i(K_{a,b},x)=(1+x)^a+(1+x)^b-1$, we found:
- every $K_{a,b}$ with $a+b\le30$ is stable;
- the smallest non-stable ones are $K_{9,22}$ and $K_{10,21}$, on 31 vertices.

Both facts are checked exactly in `kab_verify.py`. Above that size, the numerical scan found the root with the largest positive real part at $K_{21,42}$ ($\approx0.0118$) among $a\le b\le150$.

## How it was checked

1. **`verify.py`** is pure Python with exact rational arithmetic and no libraries. Run it with `python3 -I verify.py`; it ends with `ALL CHECKS PASSED`, and the saved output is in `verify_output.txt`. It:
   - builds the graphs from edge lists and counts independent sets over all $2^n$ subsets;
   - counts the roots with positive real part from the Routh array, using the sign changes in its first column, which has no zero entries;
   - checks independently that the Hurwitz determinants are not all positive;
   - confirms $i(K_8\vee\overline{K_6},i)=0$;
   - runs two stable controls.
2. **`kab_verify.py`** does the same Routh count for all 225 complete bipartite graphs with $a+b\le30$, and for $K_{9,22}$ and $K_{10,21}$.
3. **The search.**
   - `indeponly.c` computed the 8,732 distinct independence polynomials of all graphs on at most 10 vertices, using nauty `geng`.
   - `stabjoin.py` tests cliques joined to each of them.
   - `stabpairs.py` tests joins of two of them, with numpy roots.
   - The exact certificate above covers the graphs it reports.

Lean is not installed here, so there is no formal proof. The certificate is a short exact computation.

## Status before this work

- We found no later source that lowers the bound of 25.
- Chen, Ning and Tu (2025) don't mention it, and only ask how prevalent stable graphs are.
- "Open" means open as far as this search could see.

Nothing has been posted anywhere.
