# Polynomials of graphs on $\mathbb{Z}_n$ (Rather, 2026): held

## 1. Zero-divisor graph, independence polynomial

B. A. Rather, arXiv 2606.04789, Conjecture 1: "The independence polynomial of zero divisor graph of ring $\mathbb{Z}_n$ is unimodal."

Here $\Gamma(\mathbb{Z}_n)$ has as its vertices the nonzero zero divisors of $\mathbb{Z}_n$, and $x\sim y$ when $xy\equiv 0$. The paper proves the conjecture for $n=p^3$, $pq$ and $p^2q$, and states no computer range for it.

**Result:** HELD for every $n\le 3500$. Every such polynomial is also log-concave.

**Method** (`zdindep.py`):
- The vertices split into classes $V_\rho=\{x:\gcd(x,n)=\rho\}$, one for each proper divisor $\rho$, with $|V_\rho|=\varphi(n/\rho)$. A class is a clique if $n\mid\rho^2$ and an independent set otherwise. Two classes are completely joined exactly when $n\mid\rho\rho'$.
- So $I$ is a sum over sets of pairwise non-joined classes. Each class in the set contributes $s\,x$ if it is a clique and $(1+x)^s-1$ if it is independent.
- The code was cross-checked against brute-force enumeration for $n\le 40$, and against the paper's printed formulas for $n=26$, $30$ and $45$.

## 2. Co-maximal graph, domination polynomial

B. A. Rather, arXiv 2603.08867, Question 1: "For which integers $n$ is the full coefficient sequence of $D(\Gamma(\mathbb{Z}_n),x)$ log-concave?" The paper confirms log-concavity for $n\in\{4,6,8,9,12,15,18,25,27,30,32,36\}$.

Here the vertices are all of $\mathbb{Z}_n$, and $a\sim b$ when $\gcd(a,b,n)=1$.

**Result:** log-concave, and so unimodal, for every $n\le 2500$. The one exception is $n=2310=2\cdot3\cdot5\cdot7\cdot11$, which was skipped because it has 5 prime factors. So within this range the answer is "every $n$".

**Method** (`comaxdom.py`):
- Start from $D=(1+x)^n-(1+x)^{n-\varphi(n)}+D(H_n,x)$, where $H_n$ is the graph on the nonunits.
- Group the nonunits by prime support. Each support class is an independent set, and two classes are joined when their supports are disjoint. Every dominating set of $H_n$ then gives a sum of terms $\pm x^a(1+x)^b$, which is expanded exactly.
- The code was cross-checked against brute-force enumeration of all dominating sets for $n\le 18$, and against the paper's formula for $n=32$.

`summary.txt` has the counts.
