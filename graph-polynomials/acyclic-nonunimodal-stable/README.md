# A non-unimodal acyclic polynomial with every root in the left half-plane (Barton–Brown–Pike, Question 3.4)

## The question

J. Barton, J. I. Brown and D. Pike, *Acyclic polynomials of graphs*, arXiv:2011.01735 (v3, Jan 2022); Australas. J. Combin. 82(2) (2022) 146–181.

The acyclic polynomial is
$$A(G,x)=\sum_k a_k x^k,$$
where $a_k$ counts the $k$-sets of vertices that induce a forest.

**Question 3.4** asks whether a graph with a non-unimodal acyclic polynomial must have acyclic roots in the right half-plane.

The paper's evidence comes from its non-unimodal family $K_m+\overline{K_6}$ (the join), which is non-unimodal for $m\ge20$, so the smallest of these has order 26. These graphs have right half-plane roots for $m\ge18$. The paper's other non-unimodal family is bigger, at order 32 and up.

This is posed as a question, not a conjecture.

## Answer: no

Let
$$G=K_{18}\vee\big(K_2\cup 4K_1\big).$$
This is a clique on 18 vertices with every clique vertex joined to all 6 vertices of $H$, where $H$ is one edge plus 4 isolated vertices. $G$ has 24 vertices, and
$$A(G,x)=1+24x+276x^2+272x^3+303x^4+168x^5+37x^6.$$

**Not unimodal:** $a_2=276>a_3=272<a_4=303$.

**Every root has negative real part.** Numerically the roots are:
- $-2.0979\pm1.0325i$
- $-0.1268\pm1.1101i$
- $-0.0456\pm0.0434i$

The exact proof is below.

The same holds for every
$$G_m=K_m\vee(K_2\cup4K_1),\qquad 18\le m\le 28,$$
which covers orders 24 to 34. From $m=29$ on, a right half-plane root appears.

### Why the polynomial is what it is

For any graph $H$,
$$A(K_m\vee H,x)=A(H,x)+m\,x\,I(H,x)+\binom m2x^2,$$
where $I(H,x)$ is the independence polynomial.

*Proof.* A forest uses at most two clique vertices, because three clique vertices form a triangle:
- **No clique vertex:** any forest of $H$ works, which gives $A(H)$.
- **One clique vertex $v$:** $v$ is adjacent to every chosen vertex of $H$. So the set is a forest exactly when the chosen part of $H$ is independent. That gives $m\,x\,I(H)$.
- **Two clique vertices:** they are adjacent, and both are adjacent to every vertex of $H$. Any vertex of $H$ would close a triangle, which leaves $\binom m2x^2$. $\square$

For $H=K_2\cup4K_1$:
- $A(H)=(1+x)^6$, since $H$ is a forest;
- $I(H)=(1+2x)(1+x)^4=1+6x+14x^2+16x^3+9x^4+2x^5$.

So
$$a_3=20+18\cdot14=272,\qquad a_4=15+18\cdot16=303,$$
while $a_2=\binom{24}{2}=276$, since every pair is a forest.

Compared with the paper's $K_m\vee\overline{K_6}$, the one edge inside $H$ removes $m$ forests of size 3 (each clique vertex plus that edge). That is enough to create the dip two steps earlier in $m$, before the roots cross the imaginary axis.

## How it was checked

1. **`verify.py`** uses pure Python with exact integers and rationals, and no libraries. Run it with `python3 -I verify.py`; it ends with `ALL CHECKS PASSED`, and the saved output is in `verify_output.txt`. It:
   - checks the join formula against a brute-force count of induced forests, for $H=K_2\cup4K_1$ and six random graphs $H$, with every $m$ such that $m+|H|\le12$;
   - builds $A(G_m)$ for $m=18,\dots,28$ and checks the dip;
   - proves that every root has negative real part in two independent ways:
     - the Routh array's first column is all positive;
     - every leading minor of the Hurwitz matrix is positive.
   - As a control, it confirms that both tests detect the right half-plane root at $m=29$.
   - Both tests also agreed with numpy on 2,996 random polynomials, a one-off check not saved in the script.
2. **Direct count for $m=18$.** `acyclic.c` (C, all $2^{24}$ subsets) on the graph6 string in `g24.g6` gives the same coefficients. See `brute24.txt`.
3. **The search.**
   - All 12,005,168 graphs on at most 10 vertices have unimodal acyclic polynomials. That run used `acyclic.c` over nauty `geng`, and the summary is in `all_graphs_to_10_unimodality.txt`.
   - `acycind.c` computed $(A(H),I(H))$ for every graph $H$ on at most 9 vertices, giving 146,659 distinct pairs.
   - `joinscan.py` and `joinscan2.py` tested $K_m\vee H$ for $m\le200$. The smallest non-unimodal order in that family is 24, and its one polynomial at order 24 is the stable one above.
   - `joinscan_orders.txt` lists the least right-half-plane-free case for each order from 24 to 35.

Lean is not installed here, so there is no formal proof. The argument above is short, and the stability certificate is an exact finite computation.

## Status before this work

We found no later paper that answers Question 3.4. The two recent papers on related polynomials that we checked don't mention it:
- arXiv 2102.00268 ("Almost unimodal and real-rooted graph polynomials", which cites the acyclic polynomial)
- arXiv 2610.07943 (unimodality of independence polynomials of forests)

"Open" means open as far as this search could see.

## Smallest non-unimodal acyclic polynomial

The smallest order of a non-unimodal acyclic polynomial is now somewhere from 11 to 24:
- nothing on at most 10 vertices is non-unimodal;
- 24 is the smallest order we found, here;
- 26 was the smallest order in the paper.

Nothing has been posted anywhere.
