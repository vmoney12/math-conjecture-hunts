# Liu–Tang Question 5.4: does $\mathbf G^{(2)}_T$ distinguish trees?

**Source.** Liu and Tang, "Generalized degree polynomials of trees", arXiv:2411.18972 (v2). Their Definition 5.1 is
$$\mathbf G_F^{(m)}=\sum_{A_1\sqcup\cdots\sqcup A_m\subseteq V}x_1^{|A_1|}\cdots x_m^{|A_m|}\,y^{d(A_1,\dots,A_m)}\,z_1^{e(A_1)}\cdots z_m^{e(A_m)},$$
where:
- the sum is over ordered tuples of disjoint vertex subsets;
- $e(A_i)$ counts the edges inside $A_i$;
- $d$ counts the edges with exactly one endpoint in some $A_i$.

Question 5.4 asks: "Does there exist a positive integer $m$ such that $G_T^{(m)}$ distinguishes trees?" For $m=1$ the answer is no, because of a pair of trees on 11 vertices. For $m=2$ the authors found no pair on 20 or fewer vertices.

**Result: $\mathbf G^{(2)}$ separates all trees on 27 or fewer vertices.** This covers 1,031,082,849 trees on 21 to 27 vertices, and 751,065,460 on 27 alone. No two non-isomorphic trees of the same order have the same $\mathbf G^{(2)}$. This does not answer Question 5.4; it extends the authors' search from 20 to 27 vertices.

**Method.**
- In a tree, $\mathbf G^{(m)}$ is a partition function with $m+1$ states per vertex: state $i$ means $v\in A_i$, and state 0 means $v$ is in no $A_i$. Each edge contributes a weight:
  - 1 if both ends are in state 0;
  - $z_i$ if both ends are in state $i\ge1$;
  - $y$ otherwise, including an edge between $A_1$ and $A_2$, which lies in $D(A_1)\cup D(A_2)$ and is counted once.
- `lt.c` evaluates this by dynamic programming over every tree from nauty's `gentreeg`, at two fixed random points modulo $2^{61}-1$.
- Equal polynomials give equal fingerprints, so if all fingerprints at an order are distinct, all the polynomials at that order are distinct. This is a proof for each order, not a probabilistic claim.
- `fpsort.c` and `fpsortb.c` sort the 16-byte fingerprints; orders 26 and 27 were sorted in 8 buckets.

| $n$ | trees | distinct $\mathbf G^{(2)}$ fingerprints |
|---|---|---|
| 20 | 823,065 | 823,065 |
| 21 | 2,144,505 | 2,144,505 |
| 22 | 5,623,756 | 5,623,756 |
| 23 | 14,828,074 | 14,828,074 |
| 24 | 39,299,897 | 39,299,897 |
| 25 | 104,636,890 | 104,636,890 |
| 26 | 279,793,450 | 279,793,450 |
| 27 | 751,065,460 | 751,065,460 |

Every tree count matches OEIS A000055.

**Checks.**
- `exact.py` computes $\mathbf G^{(m)}$ symbolically. It reproduces the paper's Example 2.3 for the star $K_{1,3}$: $x^4z^3+x^3y^3+3x^3yz^2+3x^2y^2z+3x^2y^2+xy^3+3xy+1$.
- With $m=1$ the same pipeline finds no collision for $n\le10$ and exactly one pair at $n=11$. That matches the paper, and the two polynomials were confirmed equal exactly. The pair, as 1-indexed parent arrays, is in `m1_pair_11.txt`:
  - `0 1 2 3 3 2 2 1 8 9 8`
  - `0 1 2 3 3 1 6 7 6 6 1`
- The same exact check shows $\mathbf G^{(2)}$ separates that pair.
- For $m=1$, collisions grow as 1, 1, 1, 5 pairs for $n=11$ to $14$.
