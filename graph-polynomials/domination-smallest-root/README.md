# Smallest real domination root: the star wins for every graph up to 11 vertices

Beaton and Brown (arXiv 2012.15193, Sec. 3) ask, for each order $n$, which graph has the smallest real domination root. Their Table 1 shows the star $K_{1,n-1}$ for $n\le9$, which also has the root of largest modulus. They give no proof.

**Result.** For $n=10$ and $n=11$, the star is again the unique extremal graph for both quantities, across every graph of that order: 12,005,168 graphs at 10 and 1,018,997,864 at 11.

- $n=10$: the root is $-5.691537881$.
- $n=11$: the root is $-6.063510766$. The next largest modulus among all other graphs is $5.6915$, which belongs to $K_{1,9}\cup K_1$.

**Method.**
- `dompolyu.c` computes every domination polynomial by a subset sweep and keeps the distinct ones. There were 1,664,447 distinct polynomials at 11.
- `minroot.py` finds the roots in floating point.
- The gap between the star and every other polynomial is large (about 0.37 in modulus at 11). Any real root below the star's would have to show up as a larger modulus, so rounding cannot change the answer.
