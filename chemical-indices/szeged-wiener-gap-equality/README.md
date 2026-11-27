# Which 2-connected graphs have Szeged minus Wiener exactly 2n? (Zhang–Li, Problem 7): answered for n = 10 and n = 11, a new infinite family, and a conjecture for all n

Nov 26 2026, about 2:01 PM ET. Not posted anywhere.

## The problem

$\eta(G)=Sz(G)-W(G)$, with $Sz(G)=\sum_{uv\in E}n_u n_v$. $K_n^t$ is $K_{n-1}$ plus a vertex joined to $t$ of its vertices; $G$ is *$n$-exceptional* if it is $K_n$, $K_n^2$ or $K_n^{n-2}$.

- Bonamy, Knor, Lužar, Pinlou, Škrekovski (AMC 312 (2017), arXiv 1602.05184), Conjecture 5: $\eta(G)\ge 2n$ for every 2-connected $n$-unexceptional $G$ with $n\ge10$.
- Zhang–Li, *Improved bounds on the Szeged–Wiener gap and the BKLPS conjecture*, arXiv 2609.20025 (Sept 17 2026), Theorem 6: a proof of that conjecture. Lemma 8 gives one graph with $\eta=2n$ ($K_{n-2}$ plus $x,y$ with edges $ax$, $by$, $xy$) and the paper says other equality graphs exist, without giving any.
- **Problem 7** (verbatim): "Find all integers n ≥ 10 and n-unexceptional 2-connected graphs of order n such that η(G) = 2n."

## Result 1: a new infinite family with $\eta=2n$

$F(p,q)$, $p\ge q\ge2$, $n=p+q$: two cliques $K_p$ and $K_q$ sharing one vertex $z$, plus a vertex $x$ joined to one vertex $a\ne z$ of $K_p$ and one vertex $b\ne z$ of $K_q$.

**$\eta(F(p,q))=2n$ for all $p\ge q\ge2$.** The diameter is 2, so $W=n(n-1)-m$ with $m=\binom p2+\binom q2+2$. Writing $A''=K_p\setminus\{z,a\}$ and $B''=K_q\setminus\{z,b\}$, the edge classes give $n_un_v$:

| edges | count | $n_u n_v$ |
|---|---|---|
| inside $A''$ | $\binom{p-2}{2}$ | $1\cdot1$ |
| $a$–$A''$ | $p-2$ | $2\cdot1$ |
| $z$–$A''$ | $p-2$ | $q\cdot1$ |
| $z$–$a$ | 1 | $q\cdot2$ |
| $x$–$a$ | 1 | $2\cdot p$ |

and the same with $p,q$ swapped on the other side. So $Sz=\binom{p-2}2+\binom{q-2}2+2pq+4n-8$, and

$$\eta=\Big[\tbinom{p-2}2+\tbinom p2\Big]+\Big[\tbinom{q-2}2+\tbinom q2\Big]+2pq+4n-8-n(n-1)+2=(p^2-3p+3)+(q^2-3q+3)+2pq+4n-6-n^2+n=2n.$$

$F(n-2,2)$ is Zhang–Li's Lemma 8 graph. Checked in networkx for every $p,q$ with $6\le n\le40$ (2-connected, unexceptional, $\eta=2n$).

## Result 2: the complete answer for $n=10$ and $n=11$

Exhaustive search over all 2-connected graphs (nauty `geng -C`): 9,743,542 at $n=10$ and 900,969,091 at $n=11$ (both match OEIS A002218).

- **$n=11$: exactly 4 unexceptional graphs have $\eta=22$, and they are $F(9,2)$, $F(8,3)$, $F(7,4)$, $F(6,5)$.** Every other unexceptional 2-connected graph has $\eta\ge23$. This also confirms Theorem 6 at $n=11$ independently of the paper.
- **$n=10$: exactly 14 graphs have $\eta=20$**: $F(8,2)$, $F(7,3)$, $F(6,4)$, $F(5,5)$ and 10 graphs with a vertex adjacent to all others, among them the fan $K_1\vee P_9$ (whose $\eta=3n-10$ equals $2n$ only at $n=10$). graph6 codes in `results/equality_graphs_n10_n11.txt`.
- For $6\le n\le10$ the minimum of $\eta$ over unexceptional 2-connected graphs is $3n-10$ (8, 11, 14, 17, 20); at $n=11$ it is $22=2n$.

## Conjecture (answer to Problem 7 for $n\ge11$)

For $n\ge11$, an $n$-unexceptional 2-connected graph has $\eta(G)=2n$ if and only if $G\cong F(p,q)$ with $p+q=n$, $p\ge q\ge2$. So there are exactly $\lfloor n/2\rfloor-1$ of them.

**Evidence beyond $n=11$.** Zhang–Li prove Theorem 6 by induction with four cases. For $n\ge12$, assuming the conjecture at $n-1$:

- **Their main case** (a vertex $u$ with $N[u]\subseteq N[v]$ and $G-u$ 2-connected, unexceptional): equality forces $\eta(G-u)=2(n-1)$, so $G-u\cong F(p,q)$. Every way of adding such a vertex $u$ to every $F(p,q)$ (twins reduced) was tried for $11\le n\le31$: the graphs with $\eta=2n$ are exactly $F(p+1,q)$ and $F(p,q+1)$, and none has $\eta<2n$ (`results/case_B_extensions.txt`).
- **The case $G-u$ exceptional** gives $\eta\ge3n-10>2n$, so it cannot give equality.
- **The block case** ($G-u$ not 2-connected) gives $\eta\ge 2n-4+2k(k-1)$, tight only if $k=2$ and both blocks have $\eta(G_i)=2m_i-4$; that happens only for $m_i\le6$, which forces $n\le10$.
- **No pair with $N[u]\subseteq N[v]$**: Bonamy et al.'s Lemma 10 shows every vertex contributes at least 4, so equality would need every vertex to contribute exactly 4. No such graph exists at $n=10$ or $11$; I have not proved there is none for larger $n$. The margin grows: over all 2-connected graphs with no such pair, the minimum of $\eta$ is 5, 17, 15, 26, 30, 50 for $n=5,\dots,10$ (`code/sz2.c`, `results/dominance_free_n5_10.txt`, added 2:46 PM), so at $n=10$ it is already $5n$. This is the one step that would turn the conjecture into a theorem, apart from the gap below.

## A gap in the proof of Theorem 6 (not a counterexample)

The block case applies Lemma 4 ($\eta(G_i)\ge 2m_i-4$) to every block, but Lemma 4 assumes the block is unexceptional. A complete block gives $\eta(G_i)=0$. The theorem still held in every such graph tested: with complete blocks ($k=2,3$, $n\le22$) the minimum of $\eta-2n$ over unexceptional graphs is $n-10$ (`results/caseD_complete_blocks.txt`), and the exhaustive search confirms the theorem itself at $n=11$.

## Checks

- `code/sz.c` computes $\eta$ from BFS distances for every graph; `code/desc.py` recomputes it in networkx straight from the definition. Both agree on all 18 equality graphs.
- The family check (`fam_pq.py`), the isomorphism matching (`iso_check.py`) and the extension search (`ext.py`) all use networkx.

## Files

- `code/sz.c`, `code/sz2.c` (adds the no-dominated-pair minimum), `code/run11.sh` (exhaustive search), `code/desc.py`, `code/eqstruct.py`, `code/fam_pq.py`, `code/iso_check.py`, `code/ext.py`, `code/caseD2.py`
- `results/eta_min_n5_11.txt`, `results/low_eta_graphs_n10_n11.txt`, `results/equality_graphs_n10_n11.txt`, `results/case_B_extensions.txt`, `results/caseD_complete_blocks.txt`, `results/dominance_free_n5_10.txt`
