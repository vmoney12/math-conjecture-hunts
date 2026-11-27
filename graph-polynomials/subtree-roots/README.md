# Subtree roots of trees (Brown–Mol): held for all trees up to 22 vertices

**Source.** Brown and Mol, "On the roots of the subtree polynomial", arXiv 1810.08655. $\Phi_T(x)=\sum_{k\ge1}s_k(T)x^k$, where $s_k$ is the number of subtrees of order $k$.

**Status in the literature.**
- Their Conjecture 4.1 (the disk $|z|\le 1+(n-1)^{1/(n-1)}$) was proved by Jin, Ma and Wang (arXiv 2608.07898). They also showed the star is the unique extremal tree for even $n$.
- Two items remain open, and Jin–Ma–Wang list the first as open (their Conjecture 5.1):
  - **Conjecture 4.2:** the nonzero subtree roots lie in the annulus $\tfrac12\le|z+\tfrac12|\le\tfrac12+(n-1)^{1/(n-1)}$.
  - The star $K_{1,n-1}$ is the unique tree with a root of largest modulus, still open for odd $n$.
- Brown and Mol checked both for $n\le18$.

**What we did.** `treesub.c` reads every tree from nauty's gentreeg and computes $\Phi_T$ exactly with the rooted recursion $\Phi_{T,v}=x\prod_i(1+\Phi_{T_i,u_i})$. It finds the roots of $\Phi_T/x$ by Aberth iteration in double precision and checks both sides of the annulus (tolerance $10^{-9}$, or $10^{-6}$ where the iteration stalled). The tree counts match OEIS A000055.

| order | trees | outside annulus | closest to inner circle, $\min|z+\tfrac12|$ | largest modulus | next largest |
|---|---|---|---|---|---|
| 18 | 123,867 | 0 | star, 0.69596 | star, 2.18135 | 2.16857 |
| 19 | 317,955 | 0 | star, 0.68729 | star, 2.16597 | 2.15057 |
| 20 | 823,065 | 0 | star, 0.67945 | star, 2.16762 | 2.15662 |
| 21 | 2,144,505 | 0 | star, 0.67231 | star, 2.15496 | 2.14204 |
| 22 | 5,623,756 | 0 | star, 0.66578 | star, 2.15601 | 2.14644 |

The star is extremal on both sides. Its roots are $-1+(n-1)^{1/(n-1)}e^{i\pi(2j+1)/(n-1)}$, a circle about $-1$ of radius $\rho=(n-1)^{1/(n-1)}$:
- It touches the outer circle exactly when $n$ is even.
- Its closest approach to the inner circle is about $\rho-\tfrac12\to\tfrac12$ from above.

So both bounds look sharp but true. The star was also the unique tree of largest modulus at the odd orders 19 and 21.
