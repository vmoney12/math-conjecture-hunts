# Oboudi's starlike-tree ordering conjecture is false (order 10)

## The conjecture

M. R. Oboudi, *On the largest real root of independence polynomials of graphs, an ordering on graphs, and starlike trees*, arXiv:1303.3222 (2013), states this as Conjecture 3 and again in the abstract. A shortened version was published as *On the largest real root of independence polynomials of trees*, Ars Combinatoria 137 (2018) 149–164. We could not read the published text, so we don't know whether Conjecture 3 survived there.

**Notation.** $I(G,x)=\sum_k s(G,k)x^k$ is the independence polynomial, where $s(G,k)$ counts independent sets of size $k$. $\xi(G)$ is its largest real root.

**The ordering.**
$$G\succeq H \iff I(H,x)\ge I(G,x)\ \text{for all } x\in[\xi(G),0],$$
and $G\succ H$ means $G\succeq H$ with $I(G,x)\ne I(H,x)$.

**Starlike trees.** For $n_i\ge 2$, $T(n_1,\dots,n_k)$ is the tree with a vertex $v$ of degree $k$ such that $T-v=P_{n_1-1}+\dots+P_{n_k-1}$.

**Conjecture 3.** Let $n_1\ge\dots\ge n_k\ge2$ and $m_1\ge\dots\ge m_k\ge2$, and let $T(n_1,\dots,n_k)$ and $T(m_1,\dots,m_k)$ be trees of the same order with maximum degree $k$. Then
$$(n_1,\dots,n_k)\succ(m_1,\dots,m_k)\ \text{lexicographically}\iff T(m_1,\dots,m_k)\succ T(n_1,\dots,n_k).$$

The paper's Theorem 14 settles the pairs that are comparable in the dominance (majorization) order. Conjecture 3 says the lexicographic order decides every pair.

## Status before this work

None of the citing work we found mentions Conjecture 3. We looked at:
- OpenAlex forward citations of both versions
- Beaton–Cameron and Brown–Cameron
- Cameron's thesis
- Oboudi's later papers

Some sources could not be checked: the Ars Combinatoria full text is not online, and Google Scholar, DBLP and zbMATH refused automated access. So "still open" means open as far as this search could see.

## Counterexample

Take $A=T(6,3,3)$ and $B=T(5,5,2)$. Both have 10 vertices and maximum degree 3.

Since $(6,3,3)$ is lexicographically larger than $(5,5,2)$, Conjecture 3 asserts $T(5,5,2)\succ T(6,3,3)$. The two tuples are not comparable in the dominance order ($6\ge5$ but $6+3<5+5$), so Theorem 14 says nothing about this pair.

Counting independent sets gives
$$I(A,x)=1+10x+36x^2+57x^3+38x^4+7x^5,\qquad I(B,x)=1+10x+36x^2+57x^3+39x^4+10x^5,$$
so
$$I(A,x)-I(B,x)=-x^4(1+3x).$$

**Why the conjectured relation fails.**
1. $T(5,5,2)\succ T(6,3,3)$ would need $I(A,x)\ge I(B,x)$ on $[\xi(B),0]$.
2. All coefficients of $I(B,x)$ are positive, so $\xi(B)<0$, and every $x$ in $(\max(\xi(B),-1/3),0)$ lies in that interval.
3. At every such $x$, $I(A,x)-I(B,x)=-x^4(1+3x)<0$. For a concrete point, take $x=-1/10$: the difference is $-7/10^5$, and $I(B,x)$ has no root in $[-1/10,0]$.
4. So $T(5,5,2)\not\succeq T(6,3,3)$.

**The true order is the reverse.** $I(A,x)$ has a root in $(-1/3,0)$, so $\xi(A)>-1/3$. Numerically, $\xi(A)\approx-0.25225$ and $\xi(B)\approx-0.25469$. On $[\xi(A),0]\subset[-1/3,0]$ we have $I(B,x)-I(A,x)=x^4(1+3x)\ge0$, so $T(6,3,3)\succ T(5,5,2)$.

## How it was checked

1. **Independent check.** `verify.py` uses pure Python with exact rationals and no libraries. Run it with `python3 -I verify.py`; it ends with `ALL CHECKS PASSED`. It:
   - builds both trees from edge lists and checks that each is a tree with maximum degree 3
   - counts independent sets over all $2^{10}$ vertex subsets
   - confirms the factorization of the difference
   - evaluates the certificate point $-1/10$ exactly
   - proves the root claims with a Sturm sequence over $\mathbb Q$, written in the same file
2. **Separate search code.** `starlike_count.py`, with `starlike_lib.py`, `order_lib.py` and `cert.py`:
   - computes $I$ from the closed form $I(T(n_1,\dots,n_k),x)=\prod_i I(P_{n_i-1},x)+x\prod_i I(P_{n_i-2},x)$
   - decides $\succeq$ exactly, with sympy real-root isolation and Sturm counts
   - confirms every failure by an independent rational point where the required inequality is violated
   - agrees with Theorem 14 on every dominance-comparable pair it tested
3. **Literature cross-check.** The literature check found the same relation $T(6,3,3)\succ T(5,5,2)$ with its own code.

Lean is not installed in this environment, so there is no formal proof. The argument above is short enough to check by hand.

## How common it is

All starlike pairs of the same order and the same maximum degree:

| order $\le$ | pairs | pairs where Conjecture 3 fails |
|---|---|---|
| 9 | 39 | 0 |
| 10 | 89 | 1 ($T(6,3,3)$ vs $T(5,5,2)$) |
| 11 | 188 | 4 |
| 12 | 368 | 12 |
| 13 | 707 | 30 |
| 14 | 1285 | 72 |

The next smallest failures:
- order 11: $(7,3,3)$ vs $(6,5,2)$; $(6,3,3,2)$ vs $(5,5,2,2)$; $(5,3,3,3)$ vs $(4,4,4,2)$
- order 12: $(8,3,3)$ vs $(7,5,2)$

The run up to order 20 is logged in `starlike_count_20.txt`. In every failing pair seen so far, the lexicographic order simply points the wrong way: the tree with fewer, longer legs is the larger one in Oboudi's order.

## The paper's other conjectures (not counted as new)

- **Conjecture 1** says any two trees of the same order are comparable. Beaton and Cameron had already disproved it with incomparable trees of order 8 (arXiv:2006.05511; Open J. Discrete Appl. Math. 5(3) (2022) 30–46).
  - `verify.py` also contains a different order-8 incomparable pair of our own: $T(5,2,2,2)$ against the tree with two adjacent degree-3 vertices (edges are in the file).
  - Starlike trees of different maximum degree can also be incomparable: $T(5,4,4)$ and $T(8,2,2,2)$ at order 11, certified in both directions.
- **Conjecture 2**, as printed on arXiv, says every chain in $(\mathcal T_n,\succeq)$ has at most $n-2$ elements. It already fails at $n=6$, where all six trees of order 6 form one chain. The longest chains we found have 11, 19, 34 and 54 elements for $n=7,\dots,10$. Because it fails so trivially and contradicts the paper's own remarks, it looks like a misprint rather than an intended conjecture, so we don't count it.

Nothing has been posted anywhere.
