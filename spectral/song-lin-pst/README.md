# Song–Lin Conjecture 22 and Problem 21 (perfect state transfer on mixed graphs): false, two infinite families

Worked out Nov 27 2026, about 02:37–02:45 UTC. Not posted anywhere.

## The statements

X. Song, H. Lin, "State transfer on mixed graphs", Electron. J. Combin. 33(3) (2026) #P3.60 (read in full through a fetch tool, PDF text).

Setup. $\Gamma$ is a mixed graph with Hermitian adjacency matrix $H$ ($h_{uv} = 1$ for an undirected edge, $i$ for an arc $u \to v$, $-i$ for $v \to u$), and $U(t) = \exp(-itH)$. PST from $u$ to $v$ at time $t$ means $U(t)e_u = \gamma e_v$ with $|\gamma| = 1$. If $t$ and $t'$ are the (first) PST times from $u$ to $v$ and from $v$ to $u$, the PST is *two-way* if $t = t'$ and *one-way* otherwise.

- **Problem 21** (paraphrase): are there only finitely many mixed graphs with two-way PST between $u$ and $v$ joined by an arc, or with one-way PST between $u$ and $v$ joined by an undirected edge?
- **Conjecture 22** (paraphrase with the paper's hypotheses): let the minimal polynomial of $H$ be $\prod_{j=1}^s (x^2 - \lambda_j)$ or $x\prod_{j=1}^s (x^2 - \lambda_j)$, and suppose PST occurs between $u$ and $v$. Then, except for finitely many graphs, (i) the PST is one-way iff $u$ and $v$ are joined by an arc, and (ii) it is two-way iff $u$ and $v$ are non-adjacent or joined by an undirected edge.

The paper itself names the oriented $P_2$ and a $K_3$ with one arc as exceptions ("just special examples"). No connectivity hypothesis is stated; the families below are connected anyway.

## Product lemma

For mixed graphs $\Gamma$, $K$, the Cartesian product has $H = H_\Gamma \otimes I + I \otimes H_K$, so $U_{\Gamma \square K}(t) = U_\Gamma(t) \otimes U_K(t)$. If $U_K(\tau) = I$, then for every vertex $x$ of $K$ the pair $(u,x), (v,x)$ has exactly the same transfer at time $\tau$ as $u, v$ in $\Gamma$, and $(u,x), (v,x)$ are joined by the same kind of edge as $u, v$. Since $|U_{\Gamma\square K}(t)_{(v,x),(u,x)}| = |U_\Gamma(t)_{vu}|\,|U_K(t)_{xx}| \le |U_\Gamma(t)_{vu}|$, the first PST times in each direction are those of $\Gamma$ whenever $U_K$ is the identity at those times. If the spectra of $H_\Gamma$ and $H_K$ are symmetric about $0$, so is the product's (eigenvalues are sums), so the minimal-polynomial hypothesis holds.

$K_{a,b}$ (undirected) has eigenvalues $0, \pm\sqrt{ab}$, so $U_{K_{a,b}}(\tau) = I$ whenever $\tau\sqrt{ab} \in 2\pi\mathbb Z$.

## Family A: two-way PST across an arc

$\Gamma$ = oriented $K_2$ (arc $1 \to 2$), $H_\Gamma = \begin{pmatrix} 0 & i \\ -i & 0\end{pmatrix}$, $U_\Gamma(t) = \begin{pmatrix} \cos t & \sin t \\ -\sin t & \cos t\end{pmatrix}$. So $|U_\Gamma(t)_{21}| = |U_\Gamma(t)_{12}| = |\sin t|$: PST in both directions, first at $t = \pi/2$ (two-way), across an arc.

$\Gamma \square K_{4j,4j}$, $j \ge 1$: $4\pi j \cdot \pi/2 \in 2\pi\mathbb Z$, so $U_{K_{4j,4j}}(\pi/2) = I$. Hence every pair $(1,x), (2,x)$ (joined by an arc) has two-way PST at $\pi/2$. These are connected, have $16j$ vertices, and distinct eigenvalues $\pm 1, \pm(4j-1), \pm(4j+1)$. Checked numerically for $j = 1, 2, 3$ (`prod.py`, `prod_out.txt`: $|U(\pi/2)_{(2,x),(1,x)}| = |U(\pi/2)_{(1,x),(2,x)}| = 1$ to $10^{-15}$).

## Family B: one-way PST across an undirected edge

$\Gamma$ = triangle on $\{0,1,2\}$ with undirected edges $01$, $02$ and the arc $1 \to 2$: $H_\Gamma = \begin{pmatrix} 0&1&1\\1&0&i\\1&-i&0\end{pmatrix}$, characteristic polynomial $x(x^2-3)$, $H^3 = 3H$, so $U_\Gamma(s) = I + \tfrac{\cos(\sqrt3 s)-1}{3}H^2 - \tfrac{i\sin(\sqrt3 s)}{\sqrt3}H$. Exactly (`famB.py`, sympy):
$$|U_\Gamma(s)_{10}|^2 = \tfrac19\big(2\cos(\sqrt3 s + \tfrac\pi3) - 1\big)^2, \qquad |U_\Gamma(s)_{01}|^2 = \tfrac19\big(2\cos(\sqrt3 s - \tfrac\pi3) - 1\big)^2,$$
so PST $0 \to 1$ first at $\tau = \tfrac{2\pi}{3\sqrt3}$ and $1 \to 0$ first at $2\tau$: one-way, across the undirected edge $01$. ($U_\Gamma(\tau)$ is the permutation-like matrix with $U e_0 = -ie_1$.)

$\Gamma \square K_{3j,9j}$, $j \ge 1$: $\sqrt{27j^2} = 3\sqrt3 j$ and $\tau \cdot 3\sqrt3 j = 2\pi j$, so $U_K(\tau) = U_K(2\tau) = I$. Hence every pair $(0,x), (1,x)$ (joined by an undirected edge) has one-way PST, first times $\tau$ and $2\tau$. Connected, $36j$ vertices, spectrum symmetric with $0$. Checked numerically for $j = 1, 2$ (`famB_out.txt`).

So infinitely many connected mixed graphs satisfying the hypothesis violate (i) and (ii): the answer to Problem 21 is no for both halves, and Conjecture 22 is false.

## Small graphs

`scan.py` classifies every PST pair in every connected mixed graph on $n \le 5$ vertices (`scan_2_5.txt`, numerical, first times searched up to $40\pi$; candidate times from the eigenvalue phases, then checked with `chk1.py`-style matrix exponentials for samples). Counts of pairs (kind, edge): $n = 3$: one-way across an arc 7, one-way across an undirected edge 2, two-way non-adjacent 6; $n = 4$: 9, 3, 14; $n = 5$: 39, 10, 44. Apart from the oriented $K_2$ at $n = 2$, no two-way PST across an arc and no one-way PST between non-adjacent vertices appeared up to 5 vertices. So the exceptions of type "one-way across an undirected edge" are common even among small graphs, not only in products.

## Literature check

- Song, arXiv 2610.08333 ("Perfect state transfer on mixed graphs: complete classes and transfer times"), read through a fetch tool except its reference list: answers Song–Lin Problems 35 and 36, uses Cartesian powers but only for transfer between non-adjacent vertices, and never mentions Problem 21 or Conjecture 22. Its Theorem 7.3 is a single 9-vertex oriented graph with one-way PST between non-adjacent vertices (another single exception).
- Search only otherwise (titles: arXiv 2301.01473 on complex quantum walks, 2210.08693, 2608.10643 zero transfer); none read. The product construction is standard for undirected graphs, so this is an easy disproof; nothing seen states it for this conjecture.
