# Which integers are Steiner 4-Wiener indices of trees? (Beker–Mrazović, Problem 7.1, k = 4)

Nov 26 2026, ET. Computer result, not posted anywhere. All three checks passed (end of file).

## The problem

For a tree $T$ and $S\subseteq V(T)$, the Steiner distance $d_T(S)$ is the number of edges of the smallest subtree containing $S$, and
$$\mathrm{SW}_k(T)=\sum_{S\subseteq V(T),\ |S|=k} d_T(S).$$
Let $\mathcal T_k=\{\mathrm{SW}_k(T): T \text{ a finite tree}\}$, $e(k)=|\mathbb N\setminus\mathcal T_k|$ and $N_0(k)=\max(\mathbb N\setminus\mathcal T_k)$.

A. Beker and R. Mrazović, *The inverse problem for the Steiner–Wiener index of trees*, arXiv 2607.20383 (Jul 22 2026), prove that $\mathcal T_k$ is cofinite iff $k$ is even (Theorem 1.1). For $k=2$ (the Wiener index) the classical answer is $e(2)=49$, $N_0(2)=159$ (Wagner; Wang–Yu). Their **Problem 7.1**: *estimate $e(k)$ and $N_0(k)$ for even $k\ge4$.* The paper gives no numbers for $k\ge4$, and its effective bounds are described by the authors as "likely to be poor". Earlier work (Li–Mao–Gutman, DMGT 38 (2018) 83–95; Bernert–Shaw, arXiv 2603.17559) treats trees only for $k=n-1,n-2$, or general graphs.

## Result

$$\{N\le 10^6 : N\notin\mathcal T_4\}\ \text{has exactly } 14{,}099 \text{ elements, the largest being } 80{,}163,$$
and every integer from 80,164 to 1,000,000 is $\mathrm{SW}_4$ of some tree. Hence
$$e(4)\ \ge\ 14{,}099,\qquad N_0(4)\ \ge\ 80{,}163,$$
with equality unless some integer above $10^6$ is missed. Given the 919,837 consecutive attained values above 80,163, the natural conjecture is $e(4)=14{,}099$ and $N_0(4)=80{,}163$.

The largest exceptions: 46554, 46999, 47190, 48524, 51989, 59149, 71435, 75053, 75643, 76183, 76827, 76973, 77307, 78303, 80163. The full list is `results/exceptions_k4_up_to_1e6.txt`.

## Method

Removing an edge $e$ splits $T$ into sides of sizes $a_e$ and $n-a_e$, and $e$ lies in the Steiner tree of $S$ iff $S$ meets both sides, so
$$\mathrm{SW}_k(T)=\sum_{e}\Big[\binom nk-\binom{a_e}k-\binom{n-a_e}k\Big]=\mathrm{SW}_k(S_n)+\sum_e\delta_n(a_e),$$
with $\delta_n(a)=\binom{n-1}{k}-\binom ak-\binom{n-a}k\ge0$ and $\mathrm{SW}_k(S_n)=(n-1)\binom{n-1}{k-1}$. Since $\delta_n\ge0$, the star is the minimum over $n$-vertex trees, so only trees with $(n-1)\binom{n-1}{3}\le 10^6$, i.e. $n\le51$, matter for $N\le10^6$.

Rooting the tree, $a_e$ runs over the subtree sizes of the non-root vertices. So the set of values of $n$-vertex trees is $\mathrm{SW}_k(S_n)+F[n-1]$, where $F[0]=\{0\}$ and
$$F[s]=\bigcup_{m=1}^{s}\big(\delta_n(m)+F[m-1]\big)\oplus F[s-m]$$
(forests of rooted subtrees with $s$ vertices in all). Sumsets are computed as boolean convolutions by FFT (float64, threshold 1/2), truncated at the window. `code/swdp.py`, `code/run_dp.py`.

## Checks

1. DP against brute force: for $k=2,4,6$ and every $n\le14$, the DP value set for $n$-vertex trees equals the set from all nonisomorphic trees with $\mathrm{SW}_k$ computed edge by edge in networkx. For $k=2$ the pipeline reproduces the known answer, 49 exceptions with largest 159.
2. Direct enumeration (independent code): every tree with $n\le 30$ vertices (nauty `gentreeg`, about $2.3\times10^{10}$ trees), $\mathrm{SW}_4$ by subtree sizes in C (`code/swp.c`; a graph6 version `code/sw.c` for $n\le26$). Trees with $\ge31$ vertices have $\mathrm{SW}_4\ge 121{,}800$, so this alone decides every $N\le121{,}799$, including all 14,099 exceptions and the claim about 80,163. RESULT (6:27 AM ET): on $[1,121{,}799]$ the enumeration attains exactly 107,700 values, the same set as the DP, 0 mismatches; its non-values are exactly the 14,099 listed, largest 80,163. A separate graph6 run (`code/sw.c`, every tree with $n\le26$, window $[1,91{,}727]$) also agrees with the DP restricted to $n\le26$ (77,628 values, 0 mismatches). `code/cmp30.py`.
3. Witnesses: for sample values above 80,163 (80,164, 80,165, 99,999, 121,800, 250,001, 500,000, 777,777, 999,999 and random ones) an explicit tree is rebuilt from the DP and its $\mathrm{SW}_4$ recomputed by brute force over all 4-subsets, finding each Steiner tree by pruning leaves (`code/witness.py`). RESULT: all 14 sample values passed (80,164, 80,165, 99,999, 121,800, 146,336, 221,055, 250,001, 500,000, 677,017, 777,777, 881,039, 921,399, 968,762, 999,999), trees with 22 to 36 vertices. `results/witness_log.txt`.
