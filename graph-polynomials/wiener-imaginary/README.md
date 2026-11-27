# Wang's Conjecture 6.1 on Wiener roots of trees: counterexample at 29 vertices

## The conjecture

D. Wang, "On roots of Wiener polynomials of trees", Discrete Math. 343 (2020) 111643; arXiv 1807.10967. The reduced Wiener polynomial of a tree is $\hat W(T;x)=\sum_{i\ge1} d_i(T)\,x^{i-1}$, where $d_i$ is the number of vertex pairs at distance $i$. Its roots are the Wiener roots.

> **Conjecture 6.1.** For $n\ge 9$, the tree of order $n$ with a Wiener root of largest imaginary part is the tree $\tilde T_n$ shown in Figure 8.

The paper says this was verified for $9\le n\le 18$. It remarks that the root's imaginary part seems to grow like $c\sqrt n$.

**Which tree $\tilde T_n$ is.** We could not see Figure 8, since the arXiv text has only its caption. We identified $\tilde T_n$ by computation. For every $n$ from 9 to 24, the unique maximiser among all trees is the same spider: a centre vertex with two pendant paths of 3 edges and $n-7$ pendant leaves. That matches the paper's verified range and its $c\sqrt n$ remark. No later paper we found discusses the conjecture.

## Counterexample

Let $A_n$ be the tree with:
- a vertex $v$ carrying two pendant paths of 4 edges;
- one more neighbour $h$ of $v$, carrying $n-10$ pendant leaves.

At $n=29$:
- $\hat W(\tilde T_{29};x)=x^5+2x^4+47x^3+48x^2+280x+28$, largest imaginary part of a root $=6.2107530\ldots$
- $\hat W(A_{29};x)=x^7+2x^6+41x^5+44x^4+45x^3+46x^2+199x+28$, largest imaginary part $=6.2285396\ldots$

So $\tilde T_{29}$ does not have the Wiener root of largest imaginary part among trees of order 29, and the conjecture is false. $A_n$ beats the spider for every $n$ from 29 to 40 (checked exactly), and at every larger order we tried (50, 60, 80, 100, $10^3$ to $10^6$, in floating point). The spider still wins for $n\le 28$ against $A_n$, and for $n\le 24$ against every tree.

**Why it happens.** For the spider, the terms $\binom{n-7}{2}x$, $2n x^3$ and $x^5$ balance at $x\sim\sqrt n$. Setting $x^2=yn$ gives $y^2+2y+\tfrac12=0$, so the top imaginary part is $\sim\sqrt{(1+1/\sqrt2)\,n}\approx1.3066\sqrt n$. In $A_n$ the leaves sit one step further out, so the leaf-to-leaf term drops out of the balance. That leaves $2n x^5+x^7$, which gives $\sim\sqrt{2n}\approx1.4142\sqrt n$. The constants agree with `asymptotics_output.txt`: $1.30656$ and $1.41421$ at $n=10^6$. This is a heuristic explanation; the counterexample itself rests only on the exact check.

## How it was checked

- `verify.py` builds both trees, counts distances by BFS, and checks that the counts sum to $\binom n2$. It then isolates every complex root in exact rational rectangles of width $10^{-10}$ with sympy. A tree "wins" only when its lowest bound beats the other's highest bound. The output is in `verify_output.txt` and ends with "ALL CHECKS PASSED".
- `treewien.c` scanned every tree on 9 to 24 vertices from nauty's gentreeg (counts match OEIS A000055; 39,299,897 trees at 24), finding roots by Aberth iteration. At 21 to 24 vertices, the runner-up was always $A_n$, and the gap was closing: 0.218, 0.181, 0.146, 0.115.
- A local search at 25 to 28 vertices (moving one leaf at a time from the spider, $A_n$ and a longer-legged variant) found nothing better than the spider. So 29 is probably the smallest counterexample, but orders 25 to 28 were not searched exhaustively.

## Side result (Wang's Problem 8)

Wang asked whether any tree has a repeated Wiener root other than $-1$. She found none up to 16 vertices. `treewien.c` screens for this by removing factors $(x+1)$ exactly and testing $\gcd(R,R')$ modulo two large primes. It found **no tree with a repeated root other than $-1$ on up to 24 vertices**. It also reproduced her counts of trees divisible by $(x+1)^2$: 2 at 9 vertices and 54 at 16.
