# Woodall's 1977 interval $(2.6778\ldots,3)$: false, smallest counterexamples have 12 vertices (already known false)

## The conjecture

Dong's survey (arXiv 2007.05195), Conjecture 5.1, attributed to Woodall:

> $(2.677814\ldots,3)$ is a zero-free interval for the flow polynomials of bridgeless cubic planar graphs.

Here $t=2.677814645\ldots$ is the real root of $q^3-9q^2+30q-35$, a factor of the chromatic polynomial of the pentagonal bipyramid $C_5+\overline{K_2}$. Equivalently, $t$ is a flow root of the pentagonal prism. By planar duality, the conjecture says that plane triangulations have no chromatic root in $(t,3)$.

## Status: already known to be false

Woodall's own lecture handout ("Chromatic polynomials of plane triangulations", Nottingham, 2005/06, p. 5) says of this 1977 conjecture: "It now seems that this is false". It adds that the zeros are very probably dense in the interval, and that all known 4-connected counterexamples have vertices of degree less than 5. On p. 6 it replaces the conjecture with a 2001 version for 4-connected plane triangulations of minimum degree 5. That version excludes $(2,2.6180317\ldots)$ and $(2.6181972\ldots,3)$.

Dong's 2020 survey still lists the 1977 form as open. So the counterexamples below are new only in their exact smallest size.

## What we add (exact)

We checked every planar connected cubic graph up to 22 vertices: 169,206 at 22 vertices and 24,809 at 20.

- **Up to 18 vertices:** no flow root lies in $(t,3)$. The largest root below 3 is exactly $t$, coming from the pentagonal prism and from graphs that contain it across a small edge cut.
- **20 vertices:** there are exactly 3 counterexamples. Each is 3-connected and cyclically 4-edge-connected. Their duals are 4-connected plane triangulations on 12 vertices with minimum degree 4. The largest root is $2.8188971604$, a root of
  $$q^8-24q^7+260q^6-1658q^5+6800q^4-18337q^3+31668q^2-31915q+14314,$$
  for the graph `S??????_E?M?Y?@E?q@a?D_AG_?F??R??`. The others are at $2.7772085658$ and $2.7329037624$.
- **22 vertices:** there are 37 counterexamples, so the duals have 13 vertices. Of these, 13 are cyclically 4-edge-connected with dual minimum degree 4, and 24 have a nontrivial 3-edge cut. The largest root is $2.8908343483$.

So the smallest plane triangulations with a chromatic root in $(2.6778\ldots,3)$ have 12 vertices, and there are exactly three of them. All of them have minimum degree 4, which matches Woodall's remark.

## How it was checked

- The graphs came from `nauty-geng -c -d3 -D3 n | nauty-planarg`. At 22 vertices we reused the saved geng slices.
- `flowwood.c` is the exact flow polynomial code from the Jackson check. Here the exact Descartes bound is taken on $(8/3,3)$, after dividing out the integer roots 1 to 4.
- `verify_woodall.py` uses sympy to factor every graph with a root near the interval. It compares each real root with $t$ exactly. A factor equal to $q^3-9q^2+30q-35$ counts as $t$ itself.
- `dualcheck.py` gives an independent check. It builds the planar dual triangulation and computes its chromatic polynomial from independent-set partitions (`chrompart14`). It then confirms $P(T,q)=q\,F(G,q)$ for the counterexamples and for the pentagonal prism.

## Not done

Woodall's 2001 replacement conjecture is about 4-connected triangulations of minimum degree 5, whose duals are planar cubic graphs with every face of size at least 5. Testing it beyond the few smallest cases needs a planar graph generator, plantri, which is not installed here. The install was not allowed.
