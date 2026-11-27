# σ-maximal trees with maximum degree Δ ≥ 7 need a degree strictly between 2 and Δ when n ≡ 3 (mod Δ): counterexample to Hamoud–Abdullah, Conjecture 3.5

Nov 25, 2026 (about 9:10 PM ET). A proof, checked by computer. Nothing has been posted or submitted anywhere.

**Status: already known.** Knor, Sedlar and Škrekovski (arXiv 2608.07402, posted six days before the conjecture) had already determined these maximal trees for $\Delta\ge7$, $n\equiv3\pmod\Delta$, and they have a degree-3 vertex. See the last section. This writeup is an independent, elementary proof of the same failure, valid from $n=3\Delta+3$ on.

## The conjecture

$\sigma(T)=\sum_{uv\in E(T)}(d_u-d_v)^2$ (σ-irregularity). Hamoud and Abdullah, "σ-Irregularity of trees with prescribed maximum degree: a majorization–duality–stability framework", arXiv 2608.12991 (2026, unrefereed), Conjecture 3.5:

> For every $\Delta\ge3$ there exists $n_0(\Delta)$ such that every maximal tree $T$ on $n\ge n_0(\Delta)$ vertices with maximum degree $\Delta$ has vertex degrees only in $\{1,2,\Delta\}$, has all internal leaves of degree $\Delta$, and has $m_{2,2}(T)$ and $m_{\Delta,\Delta}(T)$ each bounded by an explicit function of $\Delta$ alone.

(Wording from the arXiv HTML of v1, read through a summarizing fetch tool; check against the PDF before quoting.)

## Result

**Theorem.** Let $\Delta\ge7$ and $n=\Delta q+3$ with $q\ge3$. Then every tree on $n$ vertices with maximum degree $\Delta$ that maximises σ has a vertex whose degree lies in $\{3,\dots,\Delta-1\}$.

So the first clause of Conjecture 3.5 fails for every $\Delta\ge7$, for infinitely many $n$ (a whole residue class), whatever $n_0(\Delta)$ is. Smallest case: $\Delta=7$, $n=24$.

## Proof

**Upper bound for trees with degrees in $\{1,2,\Delta\}$.** Let $T$ be such a tree, $n\ge3$, with $a$ vertices of degree Δ, $b$ of degree 2 and $\ell$ leaves. Handshake: $\ell=(\Delta-2)a+2$, so $b=n-2-(\Delta-1)a$. There is no leaf–leaf edge. Write $x=m_{1,2}$, so $m_{1,\Delta}=\ell-x$. Deleting the leaves leaves a tree on $a+b$ vertices, so $m_{2,2}+m_{2,\Delta}+m_{\Delta,\Delta}=a+b-1$; counting at the degree-2 vertices, $2b=x+2m_{2,2}+m_{2,\Delta}$. Together these give
$$m_{2,\Delta}=x+2a-2-2m_{\Delta,\Delta},\qquad m_{2,2}=b-a+1-x+m_{\Delta,\Delta}\ \ge0 .$$
Hence
$$\sigma(T)=(\Delta-1)^2(\ell-x)+x+(\Delta-2)^2m_{2,\Delta}=(\Delta-1)^2\ell+2(\Delta-2)^2(a-1)-(2\Delta-4)\,x-2(\Delta-2)^2m_{\Delta,\Delta}.$$
Both penalty terms are nonnegative, and $m_{2,2}\ge0$ forces $m_{\Delta,\Delta}\ge a-1-b+x$. So
$$\sigma(T)\le F(a):=(\Delta-1)^2\big((\Delta-2)a+2\big)+2(\Delta-2)^2\min(a-1,\;n-2-(\Delta-1)a).$$
With $n-1=\Delta q+2$: $F$ increases for $a\le q$ (slope $(\Delta-1)^2(\Delta-2)+2(\Delta-2)^2>0$) and does not increase for $a\ge q+1$ (slope $(\Delta-1)(\Delta-2)(3-\Delta)\le0$). So $\sigma(T)\le\max(F(q),F(q+1))$, where
$$F(q)=(\Delta-1)^2\big((\Delta-2)q+2\big)+2(\Delta-2)^2(q-1),\qquad F(q+1)-F(q)=(\Delta-2)\,(-\Delta^2+8\Delta-11).$$
For $\Delta\ge7$ the last factor is negative ($-4$ at $\Delta=7$), so every $\{1,2,\Delta\}$-tree has $\sigma\le F(q)$.

**A better tree.** Take $q$ hubs $h_1,\dots,h_q$ and one extra vertex $c$. Join $c$ to $h_1$ directly and to $h_2$ and $h_3$ through one new degree-2 vertex each; join $h_3,h_4,\dots,h_q$ in a path, putting one degree-2 vertex on each of those $q-3$ links; then hang leaves on every hub until it has degree Δ. This tree has $\Delta q+3$ vertices, maximum degree Δ, one vertex of degree 3, and edge counts $m_{1,\Delta}=(\Delta-2)q+3$, $m_{3,\Delta}=1$, $m_{2,3}=2$, $m_{2,\Delta}=2(q-3)+2$. So
$$\sigma=(\Delta-1)^2\big((\Delta-2)q+3\big)+(\Delta-3)^2+2+2(\Delta-2)^2(q-2)=F(q)+4 .$$
(The identity $(\Delta-1)^2+(\Delta-3)^2+2-2(\Delta-2)^2=4$ does the work.) So the maximum of σ exceeds every $\{1,2,\Delta\}$-tree by at least 4, and every maximiser has the degree-3 vertex or some other degree in $\{3,\dots,\Delta-1\}$. $\blacksquare$

For $\Delta=7$: every $\{1,2,7\}$-tree on $7q+3$ vertices has $\sigma\le230q+22$, and the tree above has $230q+26$.

At $\Delta=3$ and $\Delta=6$ the same comparison is a tie (margin 0), and for $\Delta=4,5$ the $\{1,2,\Delta\}$ trees win, so this family says nothing there.

## Checks

- `code/dp.c`: exact tree DP for $\max\sigma$ over trees with $n$ vertices and maximum degree exactly Δ, with all degrees allowed and with degrees restricted to $\{1,2,\Delta\}$. It matches brute force over every tree (`nauty-gentreeg`, `code/bf.c`) for $\Delta=4,\dots,7$ and every $n\le19$ (54 cases).
- Brute force over all trees with 24 vertices and maximum degree 7 (`code/bf2.c`): the maximum is 716, attained by exactly one tree, which is the tree above with $q=3$ (degrees $18\times1,2\times2,1\times3,3\times7$; edge types $(1,7)\times18,(2,3)\times2,(2,7)\times2,(3,7)\times1$). Saved as `maximal_tree_D7_n24.g6`. The best $\{1,2,7\}$-tree has 712.
- DP to $n=400$ for $\Delta=3,\dots,12$ (`dp_needs_intermediate_n_le_400.txt`): for $\Delta\le6$ the $\{1,2,\Delta\}$ trees are optimal for every $n\ge22$; for $\Delta=7$ an intermediate degree is needed exactly at $n\equiv3\pmod7$ from $n=24$ on (gap always 4); for larger Δ more residues appear ($\Delta=8$: $n\equiv3,4$; $\Delta=10$: $n\equiv3,4,5$; $\Delta=12$: $n\equiv3,4,5,6$). At the few values of $n$ checked with `code/dp3.c`, allowing just degree 3 besides $\{1,2,\Delta\}$ already reaches the true maximum at $\Delta=7$.
- `code/verify.py` and `code/verify_general.py` (networkx, exact integers): build the tree above for $\Delta=7,\dots,30$ and $q=3,\dots,40$, confirm it is a tree with $\Delta q+3$ vertices and maximum degree Δ, and that its σ beats the bound $\max_aF(a)$ by at least 4 every time; the DP maximum equals the construction for $\Delta=7$ at every $n=7q+3\le400$; and the bound $\max_aF(a)$ equals the DP's restricted maximum whenever the optimum has $a\ge2$ hubs (it overestimates only for tiny $n$ where one hub is best, which is harmless for an upper bound).

## Limits

- Only the first clause of Conjecture 3.5 is refuted. Conjecture 4.9 ($m_{d,d}=0$ for $3\le d\le\Delta-1$) is not contradicted: the trees here have $m_{3,3}=0$.
- For $\Delta\le6$ nothing here contradicts the conjecture.

## Is it still open?

No, the first clause was already refuted before it was posed (checked Nov 25, 2026):

- Knor, Sedlar, Škrekovski, arXiv 2608.07402 (7 Aug 2026) characterise the σ-maximal trees for $\Delta\ge6$ and $n\ge\Delta(\Delta-1)+1$ in every residue class. Their abstract: "for every Δ≥7 and every n≡3 (mod Δ) the trees of 𝒯'''_{n,Δ} have strictly greater σ-irregularity", and the trees of that family "contain precisely one medium vertex, which is of degree j+1" (here $j=2$, so degree 3). That is exactly the failure proved above, for large $n$.
- For $\Delta=6$, $n\equiv3\pmod6$, Bašić (arXiv 2602.01262, Feb 2026) found a family with a degree-3 vertex that ties with the $\{1,2,6\}$ trees, so "every maximal tree" already fails at $\Delta=6$ as well. Our margin 0 at $\Delta=6$ agrees.
- Hamoud–Abdullah (arXiv 2608.12991v1, 13 Aug 2026, only version) cite neither paper. No paper citing 2608.12991 was found.
- Only new here: a short self-contained proof, and the range $n\ge3\Delta+3$ instead of $n\ge\Delta(\Delta-1)+1$. Since the conjecture is about large $n$, that does not change its status. Counted as already known; not reported.
