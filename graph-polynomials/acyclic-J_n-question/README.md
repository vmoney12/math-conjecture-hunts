# Barton–Brown–Pike's Question 2.17 has answer "no" for every order $n\ge 9$

## The question

J. Barton, J. I. Brown and D. Pike, *Acyclic polynomials of graphs*, arXiv:2011.01735 (v3, Jan 2022); Australas. J. Combin. 82(2) (2022) 146–181.

The acyclic polynomial of a graph $G$ is
$$A(G,x)=\sum_k a_k x^k,$$
where $a_k$ counts the $k$-sets of vertices that induce a forest.

The paper's extremal family is $J_n=\overline{S_{n-4}\cup C_4}$, the complement of a star of order $n-4$ next to a 4-cycle.
- **Lemma 2.18** ($n\ge5$): $A(J_n,x)=x^4+B(n)\,x^3+\tfrac{n^2-n}{2}x^2+nx+1$, where
$$B(n)=\frac{n^2+5n-34}{2}.$$
- **Theorem 2.19** ($n\ge6$): $A(J_n,x)$ has a real root in $(-B(n),-B(n)+1)$ and no root of modulus larger than $B(n)$.

**Question 2.17** ($n\ge5$) asks two things:
- whether $A(J_n,x)$ has a real root smaller than the real acyclic roots of every other graph of order $n$;
- whether $J_n$ has the acyclic root of largest modulus among graphs of order $n$.

The evidence the paper gives is that this holds for orders 5 to 8. The paper also says it cannot prove that $J_n$ has the smallest real root for general $n$. This is posed as a question, not a conjecture.

## Answer

The answer to both parts is no for every $n\ge 9$.

Orders 5 to 8 agree with the paper. A scan of every connected graph of order 3 to 8 (`search-output/`) found $J_n$ on top there.

### Smallest cases, found by scanning every connected graph

| $n$ | graph (graph6) | $A(G,x)$ | smallest real root | $J_n$'s bound $-B(n)$ |
|---|---|---|---|---|
| 9 | `HEnbvI\` ($G_9$) | $1+9x+36x^2+71x^3+57x^4+x^5$ | $\approx-55.738$ | $-46$ |
| 10 | `ICOethku_` ($G_{10}$) | $1+10x+45x^2+108x^3+141x^4+88x^5+x^6$ | $\approx-86.382$ | $-58$ |
| 11 | $G_{10}$ plus a pendant vertex | $(1+x)\,A(G_{10},x)$ | $\approx-86.382$ | $-71$ |

The edge lists of $G_9$ and $G_{10}$ are in `verify.py`.

In each case the graph has a real acyclic root below every root of $A(J_n,x)$. That root's modulus also exceeds the modulus of every root of $A(J_n,x)$.

### An infinite family: replace every edge of a cycle by a diamond

Take the cycle $C_m$ on $x_0,\dots,x_{m-1}$, with $m\ge3$. For each cycle edge $x_ix_{i+1}$:
- add two new adjacent vertices $u_i,u_i'$;
- join both of them to $x_i$ and to $x_{i+1}$;
- delete the edge $x_ix_{i+1}$ itself.

Each $\{x_i,u_i,u_i',x_{i+1}\}$ is then a diamond $K_4-e$, and consecutive diamonds share a vertex. Call this graph $D_m$. It has $n=3m$ vertices. $A(D_3,x)=1+9x+36x^2+78x^3+93x^4+54x^5+x^6$, with smallest real root $\approx-52.25$, which is also below $J_9$'s.

**Closed form.** Let
$$T=\begin{pmatrix}(1+x)^2 & 1+2x\\ x(1+2x) & x(1+2x)\end{pmatrix}.$$
Then
$$A(D_m,x)=\operatorname{tr}\!\left(T^m\right)-2^m x^{2m}.$$

*Proof.* Index the rows and columns of $T$ by whether $x_i$ is in the chosen set $S$. The factor $x$ in the second row counts $x_i$ itself. Each entry counts the choices inside the diamond $\{x_i,u_i,u_i',x_{i+1}\}$ that induce no cycle there:
- with neither $x_i$ nor $x_{i+1}$ in $S$, any subset of $\{u_i,u_i'\}$ works, giving $(1+x)^2$;
- with one or both of them in $S$, taking both $u_i$ and $u_i'$ closes a cycle, which leaves $1+2x$.

So $\operatorname{tr}(T^m)$ counts the sets with no cycle inside any one diamond.

Each $x_i$ is a cut vertex of $D_m$ minus any one diamond. So a cycle that does not lie inside one diamond must run all the way round. That happens exactly when:
- every $x_i$ is in $S$, and
- exactly one of $u_i,u_i'$ is in $S$ for every $i$.

There are $2^m$ such sets, each of size $2m$, and the formula subtracts them. $\square$

`family.py` also checks the formula against a brute-force count of induced forests for $m=3,\dots,7$.

**A real root below $-B(3m+2)$.** Put $x=-t$ with $t>0$. Then
$$\operatorname{tr}T=3t^2-3t+1,\qquad \det T=t^3(2t-1).$$
For $t\ge14$ the eigenvalues $\lambda_1\ge\lambda_2$ of $T$ are real and positive.

Let $L=2t^2-4t$. Then $L^2-(\operatorname{tr}T)L+\det T=t^3+2t^2+4t>0$, and $L\ge \operatorname{tr}T/2$ for $t\ge6$. So:
- $\lambda_1\le 2t^2-4t$;
- $\lambda_2\le\operatorname{tr}T/2<\tfrac32t^2$.

Hence
$$A(D_m,-t)=\lambda_1^m+\lambda_2^m-(2t^2)^m\le(2t^2)^m\Big[(1-\tfrac2t)^m+(\tfrac34)^m-1\Big].$$

Now take $t=B(3m+2)=\tfrac{9m^2+27m-20}{2}$, which is below $\tfrac92m(m+3)$. Then
$$\left(1-\tfrac2t\right)^m\le e^{-2m/t}<e^{-4/(9(m+3))}\le 1-\tfrac{2}{9(m+3)},$$
so $A(D_m,-t)<0$ as soon as $(3/4)^m<\tfrac{2}{9(m+3)}$. That holds for every $m\ge16$. `family.py` evaluates $A(D_m,-B(3m+2))$ exactly for $m=4,\dots,400$ and finds it negative each time.

So for every $m\ge4$ the inequality $A(D_m,-B(3m+2))<0$ holds. Since $A(D_m,x)$ has degree $2m$ and leading coefficient 1, it has a real root $r_m<-B(3m+2)$.

**Comparison with $J_n$.** For real $x\le-B(n)$:
$$A(J_n,x)=x^3\big(x+B(n)\big)+x\Big(\tfrac{n^2-n}{2}x+n\Big)+1>0,$$
because both products are nonnegative there. So every real root of $A(J_n,x)$ is above $-B(n)$. By Theorem 2.19, every root of $A(J_n,x)$ has modulus at most $B(n)$. `family.py` also certifies that bound independently, with an exact Schur–Cohn test, for every $9\le n\le1202$.

For $n=3m+j$ with $j\in\{0,1,2\}$ and $m\ge4$, take $D_m$ with $j$ pendant vertices hung on $x_0$. A pendant vertex never lies on a cycle, so it multiplies $A$ by $1+x$. This graph is connected, has order $n$, and its root $r_m$ satisfies
$$r_m<-B(3m+2)\le-B(n).$$
So $r_m$ is below every real root of $A(J_n,x)$, and $|r_m|$ exceeds the modulus of every root of $A(J_n,x)$. Together with the table, this covers every $n\ge9$.

### How big the gap is

$J_n$'s extreme root is quadratic in $n$. The root of $D_m$ grows exponentially:
- the smallest real roots for $m=3,\dots,7$ (orders 9, 12, 15, 18, 21) are about $-52.2$, $-149.3$, $-386.3$, $-943.2$ and $-2220.0$;
- $J_{21}$'s root is about $-256$.

From $(1-\tfrac{5}{2t})^m\approx1-2^{-m}$, the root sits near $t\approx\tfrac52m\,2^m$, that is, about $\tfrac56\,n\,2^{n/3}$.

This also bears on the paper's **Question 3.7**, which asks for the maximum modulus of an acyclic root of a graph of order $n$. It is at least of order $n\,2^{n/3}$. It is also at most $2^n+1$, by Cauchy's bound, since the leading coefficient is a positive integer and every $a_k\le\binom nk$. So the true answer is exponential, not quadratic. Finding the exact maximum is still open.

## Status before this work

- The paper states the question for $n\ge5$, with evidence for orders 5 to 8 only. It says the general case could not be shown.
- We did not find any later work that answers it. We did not search citing papers exhaustively, so "open" means open as far as this search saw.

## How it was checked

1. **`verify.py`** uses pure Python and exact integers, with no libraries. Run it with `python3 -I verify.py`; it ends with `ALL CHECKS PASSED`, and the saved output is in `verify_output.txt`. For $n=9,10$ it:
   - builds $J_n$ from its definition and checks Lemma 2.18 by brute force;
   - certifies with Schur–Cohn that every root of $A(J_n,x)$ has modulus below $B(n)$;
   - builds $G_9$ and $G_{10}$ from edge lists and counts their induced forests;
   - certifies a real root in $[-56,-55]$ and $[-87,-86]$ by a sign change.
2. **`family.py`** also uses only standard Python, with `verify_lib.py` holding the same helpers. Run it with `python3 -I family.py` (about 7 s); it ends with `ALL CHECKS PASSED`, and the saved output is in `family_output.txt`. It checks:
   - the closed form for $A(D_m)$ against brute force for $m=3,\dots,7$;
   - $A(D_m,-B(3m+2))<0$ for $m=4,\dots,400$;
   - Lemma 2.18 by brute force for $n=9,\dots,12$;
   - the Schur–Cohn bound for $J_n$ for $n=9,\dots,1202$;
   - the $n=11$ case.
3. **The search** used `acyclic.c` (all subsets, forest test by edge and component count) over nauty `geng -c` and `acyc_roots.py` (numpy roots), for connected graphs of order 3 to 10. The per-order summaries are in `search-output/c3.txt` to `c10.txt`. `diamondfam.py`, `pairfam.py` and `pairsearch.py` are the exploratory scripts that led to the family.

Lean is not installed here, so there is no formal proof. The family's argument above is short enough to check by hand.

Nothing has been posted anywhere.
