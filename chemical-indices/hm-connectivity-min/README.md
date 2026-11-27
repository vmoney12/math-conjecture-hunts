# Minimum hyper-Zagreb index with given vertex or edge connectivity

Nov 26 2026, ET. Short proof plus computer checks. Not posted anywhere.

## The problem

K. C. Das, J. Bera, *Resolving Open Problems on the Hyper-Zagreb Index and its Chemical Applications*, arXiv 2605.00044. They find the maximum of $HM(G)=\sum_{uv\in E}(d_u+d_v)^2$ with given vertex or edge connectivity. Their conclusions say that "determining the minimum HM index and characterizing the minimal graphs among connected graphs with fixed order and given vertex or edge connectivity" remains open. (The problem itself goes back to Hayat et al.)

## Answer

Let $G$ be connected of order $n$ with vertex connectivity $\kappa(G)=k$, or edge connectivity $\lambda(G)=k$, where $1\le k\le n-1$.

- $k=1$: $HM(G)\ge 16n-30$, with equality iff $G=P_n$ ($n\ge3$).
- $k\ge2$, $nk$ even: $HM(G)\ge 2nk^3$, with equality iff $G$ is $k$-regular (and has connectivity $k$).
- $k\ge2$, $nk$ odd: $HM(G)\ge 4k^2\big(\tfrac{nk+1}2-k-1\big)+(k+1)(2k+1)^2$, with equality iff $G$ has one vertex of degree $k+1$ and all others of degree $k$ (and has connectivity $k$).

All bounds are attained by the Harary graph $H_{k,n}$, so they are sharp for every $n$ and $k$.

## Proof

Either connectivity being $k$ gives minimum degree $\delta\ge k$ (as $\kappa\le\lambda\le\delta$).

*$k\ge2$.* Every edge has $(d_u+d_v)^2\ge(2k)^2$, and $m=\frac12\sum d_v\ge\frac{nk}2$. If $nk$ is even this gives $HM\ge 2nk^3$, with equality iff $m=nk/2$ and every edge joins two degree-$k$ vertices, i.e. $G$ is $k$-regular. If $nk$ is odd the degree sum is at least $nk+1$, so $m\ge\frac{nk+1}2$, and some vertex $w$ has degree at least $k+1$. Its at least $k+1$ edges each contribute at least $(2k+1)^2$, and every other edge contributes at least $4k^2$. So
$$HM\ge(k+1)(2k+1)^2+\Big(\frac{nk+1}2-k-1\Big)4k^2.$$
Equality forces $m=\frac{nk+1}2$, $d_w=k+1$, all other degrees $k$. Conversely such a graph has exactly this value.

*$k=1$.* Removing an edge on a cycle keeps $G$ connected and strictly lowers $HM$, so the minimum is reached only by trees. Among trees with $n\ge3$ vertices the path is the unique minimiser of $HM=F+2M_2$ (forgotten index plus twice the second Zagreb index, both uniquely minimised by $P_n$), and $HM(P_n)=2\cdot 9+16(n-3)=16n-30$.

*Sharpness.* $H_{k,n}$ has vertex and edge connectivity exactly $k$. It is $k$-regular when $nk$ is even. When $nk$ is odd it has one vertex of degree $k+1$ and all others of degree $k$.

## Checks

- `code/hm.py`: every connected graph with $3\le n\le9$ (nauty geng, about 270,000 graphs at $n=9$). For each $n$, each connectivity type and each $k$ it gives the true minimum and the degree sequences of all minimisers. Every case matches the formula, and every minimiser has the predicted degree sequence (`results/bruteforce_n3_9.txt`, 70 cases).
- `code/harary_check.py`: builds $H_{k,n}$ for $4\le n\le40$ and $2\le k\le n-1$. It checks that vertex and edge connectivity are both exactly $k$ and that $HM$ equals the formula (740 cases, no failures; `results/harary_n4_40.txt`).
