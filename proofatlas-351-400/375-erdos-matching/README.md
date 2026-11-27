# Erdős Matching Conjecture: the case $\nu\le 2$ for $k=4$ and $k=5$ (ProofAtlas rank 375)

Status: computer-assisted proofs of eight new slices ($k=4,5$ with $\nu\le2$; $k=4$ with $\nu\le3$; $k=6$ with $\nu\le2$; $k=5$ with $\nu\le3$; $k=4$ with $\nu\le4,5,6,7$), each checked by separate programs and at least two different solvers. Not posted anywhere.

## Statement

For $\mathcal F\subseteq\binom{[n]}{k}$ let $\nu(\mathcal F)$ be the largest number of pairwise disjoint members. The Erdős Matching Conjecture says that for $n\ge (s+1)k$,
$$
\nu(\mathcal F)\le s\ \Longrightarrow\ |\mathcal F|\le m_k(n,s):=\max\Big\{\binom{(s+1)k-1}{k},\ \binom nk-\binom{n-s}{k}\Big\}.
$$
(ProofAtlas writes $s'=s+1$ for the forbidden number of disjoint sets.)

**Result.** The conjecture holds for $s=2$ (no three pairwise disjoint sets) and $k\in\{4,5\}$, for every $n\ge 3k$.

What was already known for $s=2$:

- $k=2$: Erdős–Gallai. $k=3$: Frankl (all $s$).
- $n=3k$: Kleitman.
- $n\ge (2s+1)k-s = 5k-2$: Frankl (2013). That is $n\ge 18$ for $k=4$ and $n\ge 23$ for $k=5$.
- The other general ranges need $n<(s+1)(k+\varepsilon_k)$ with $\varepsilon_k=k^{-2k-1}/2$ (Frankl 2017, so only $n=(s+1)k$ unless $s\ge 2k^{2k+1}$) or $\varepsilon_k=1/(100k)$ with $k\ge5$, $s>101k^3$ (Kolupaev–Kupavskii, arXiv 2206.01526, Thm 1.2), or $k=4$ with $n\ge 5s$ and $n\ge n_0$ for an unstated absolute $n_0$ (Frankl–Lu–Ma–Wu, arXiv 2602.19230, Thm 1.2), or $s\ge s_0(k)$ (Frankl–Kupavskii; Cao–Liu–Zhang, arXiv 2608.19118; Chi–Sun–Wang, arXiv 2610.16203), or $k=4$ with $s\ge 6004$ (Hou–Hu–Liu, arXiv 2605.26060). None of these covers $s=2$, or $s=3$ for $k\le 5$ (the clique-number range of Frankl–Liu–Wang, arXiv 2012.15142, reaches only $n\le (s+1)k+s/(3k)$).

So the open part, settled here, is
$$
k=4,\ 13\le n\le 17 \qquad\text{and}\qquad k=5,\ 16\le n\le 22 .
$$
The 2605.26060 introduction (Sept 2026) says that before it the full conjecture was known for every admissible $n$ only for $k=2,3$. With this computation, the slice $s=2$ is now complete for $k\le 5$. (Mishra, arXiv 2602.01471, claims a proof for all $k$; the later papers above do not treat it as settled.)

## Reduction to a finite problem

Let $m=(s+1)k$. By the standard shifting argument we may assume $\mathcal F$ is shifted: if $A\in\mathcal F$, $a\in A$, $b<a$, $b\notin A$, then $(A\setminus\{a\})\cup\{b\}\in\mathcal F$. Equivalently, if $B=\{b_1<\dots<b_k\}$ and $A=\{a_1<\dots<a_k\}$ with $b_i\le a_i$ for all $i$, then $A\in\mathcal F\Rightarrow B\in\mathcal F$. Shifting keeps $|\mathcal F|$ and does not increase $\nu$.

**Lemma 1.** For shifted $\mathcal F$, $\nu(\mathcal F)\le s$ iff no $s+1$ members of $\mathcal G:=\mathcal F\cap\binom{[m]}{k}$ partition $[m]$.

*Proof.* If $A_1,\dots,A_{s+1}\in\mathcal F$ are pairwise disjoint, let $U$ be their union ($|U|=m$) and $\varphi:U\to[m]$ the order-preserving bijection. Then $\varphi(x)\le x$, so $\varphi(A_i)$ is componentwise below $A_i$, hence $\varphi(A_i)\in\mathcal G$. The sets $\varphi(A_i)$ partition $[m]$. The converse is trivial. $\square$

**Lemma 2.** For $A=\{a_1<\dots<a_k\}\subseteq[n]$ put $\tau(A)_i=\min(a_i,\,m-k+i)$. Then $\tau(A)\in\binom{[m]}{k}$ and $\tau(A)\le A$ componentwise, so $A\in\mathcal F\Rightarrow\tau(A)\in\mathcal G$. Hence
$$
|\mathcal F|\le \sum_{B\in\mathcal G} w_n(B),\qquad w_n(B):=|\tau^{-1}(B)|.
$$
If $j$ is the least index with $b_j=m-k+j$, then $w_n(B)=\binom{n-(m-k+j)+1}{k-j+1}$; if there is no such $j$, then $w_n(B)=1$.

*Proof.* Once $a_i>m-k+i$ we have $a_{i+1}>m-k+i+1$, so $\tau(A)$ is strictly increasing and lies in $[m]$. For the fibre: $a_i=b_i$ for $i<j$, and $a_j<\dots<a_k$ is any increasing choice from $\{m-k+j,\dots,n\}$. $\square$

So $\max|\mathcal F|\le \mathrm{OPT}(k,s,n)$, where $\mathrm{OPT}$ is the optimum of the 0/1 program
$$
\max\sum_{B\in\binom{[m]}{k}} w_n(B)\,x_B\quad\text{s.t.}\quad x_B\le x_{B'}\ \ (B'\text{ = }B\text{ with one element lowered by }1),\qquad \sum_{B\in P}x_B\le s\ \ (P\text{ a partition of }[m]\text{ into }s+1\ k\text{-sets}).
$$
The two standard constructions show $\max|\mathcal F|\ge m_k(n,s)$. So $\mathrm{OPT}=m_k(n,s)$ proves the conjecture at $(k,s,n)$.

## Computation

| $k$ | $s$ | variables | partition constraints | $n$ checked | $\mathrm{OPT}=m_k(n,s)$ |
|---|---|---|---|---|---|
| 4 | 2 | 495 | 5,775 | 12–19 | 330, 385, 506, 650, 819, 1015, 1240, 1496 |
| 5 | 2 | 3,003 | 126,126 | 15–23 | 2002, 2366, 3185, 4200, 5440, 6936, 8721, 10830, 13300 |

In every case the solver's proven bound equals the conjectured value, and the optimum is attained by $\binom{[m-1]}{k}$ at $n=m$ and by "all sets meeting $\{1,2\}$" for $n>m$.

Checks:

1. `emc_ilp.py`: HiGHS MIP on the program above. The weights come from the formula, and the gap is 0.
2. `emc_verify.py A`: written separately. The weights are counted by brute force over all of $\binom{[n]}{k}$, and the solver is OR-tools CP-SAT (exact integers).
3. `emc_verify.py B` (HiGHS) and `emc_verify.py C` (CP-SAT): no truncation at all. There is one variable per $k$-subset of $[n]$, with shiftedness constraints and the partition constraints of Lemma 1. B was run for $k=4$, $n=13$–$17$; C for $k=5$, $n=16$–$22$ (up to 26,334 variables; HiGHS found no incumbent on this formulation within 15 minutes, so CP-SAT was used). Every run gave the conjectured value with a proven bound. For $k=4$, $n=13,14$ it was also run with **every** triple of pairwise disjoint 4-sets in $[n]$ (75,075 and 525,525 constraints), which checks Lemma 1 too.
4. Sanity: the same code reproduces Erdős–Ko–Rado ($k=2,3$, $s=1$), Erdős–Gallai ($k=2$, $s=2$) and Frankl's $k=3$, $s=2$ case.

Each run takes under two minutes on 4 cores.

## Second result: $k=4$, $s=3$ (no four pairwise disjoint 4-sets)

**Result.** For $k=4$ and $s=3$ the conjecture holds for every $n\ge 16$. Combined with the above, the conjecture is now known for $k=4$ whenever $s\le 3$, and it was already known for $s\ge 6004$ (Hou–Hu–Liu).

Known before: $n=16$ (Kleitman) and $n\ge (2s+1)k-s=25$ (Frankl). New: $17\le n\le 24$.

| $n$ | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 |
|---|---|---|---|---|---|---|---|---|
| $\mathrm{OPT}=m_4(n,3)$ | 1379 | 1695 | 2056 | 2465 | 2925 | 3439 | 4010 | 4641 |

Here $[m]=[16]$ has 2,627,625 partitions into four 4-sets, so the constraints are added lazily (`emc_lazy.py`): solve, list every partition of $[16]$ inside the solution, add those, repeat. After 10 rounds, 180,000 partitions suffice.

Since the saved pool `cuts_k4_s3.npy` is a subset of the true constraints, any solver's optimum over it is an upper bound on $\max|\mathcal F|$. That makes the certificate easy to recheck:

1. HiGHS with the lazy loop (`emc_lazy.py`), formula weights. At the final solution an exhaustive search finds no partition of $[16]$, and the gap is 0.
2. `cpsat_pool.py`: first checks that every pool entry is a genuine partition of $[16]$ into four 4-sets. It then solves with CP-SAT and brute-force weights, giving the values above for $n=17$–$24$, each in about 5 s.
3. `direct_pool.py`: untruncated, with one CP-SAT variable per 4-subset of $[n]$, shiftedness and the pool constraints. Run at $n=17$, $20$ and $24$ (up to 10,626 variables), it gives the same values.
4. `scip_pool.py`: SCIP 10 (a third MIP solver) on the pool gives $1379$ at $n=17$, with a proven bound.

The optimum is "all sets meeting $\{1,2,3\}$".

## Third result: $k=6$, $s=2$ (no three pairwise disjoint 6-sets)

**Result.** For $k=6$ and $s=2$ the conjecture holds for every $n\ge 18$. With the first result, $\nu\le 2$ is now settled for every $n$ when $k\le 6$.

Known before: $n=18$ (Kleitman) and $n\ge (2s+1)k-s=28$ (Frankl). New: $19\le n\le 27$.

| $n$ | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |
|---|---|---|---|---|---|---|---|---|---|
| $\mathrm{OPT}=m_6(n,2)$ | 14756 | 20196 | 27132 | 35853 | 46683 | 59983 | 76153 | 95634 | 118910 |

Here the program has $\binom{18}{6}=18{,}564$ variables and $[18]$ has $2{,}858{,}856$ partitions into three 6-sets, so the constraints are again added lazily, this time with CP-SAT (`emc_lazy_cpsat.py`, 3 workers): solve, list every partition of $[18]$ inside the solution by an exhaustive search, add them as clauses, repeat. At every $n$ the final solution contains no partition and CP-SAT proves optimality. The pool that suffices has $590{,}504$ partitions (`cuts_k6_s2.npy`). The optimum is "all sets meeting $\{1,2\}$".

Checks on the saved pool (a subset of the true constraints, so any optimum over it is an upper bound):

1. `emc_lazy_cpsat.py`: CP-SAT lazy loop, formula weights, exhaustive final separation.
2. `cpsat_pool.py`: checks that all $590{,}504$ entries are genuine partitions of $[18]$, then solves with brute-force weights. $n=19$ and $n=27$ give the values above.
3. `direct_pool.py`: untruncated, one variable per 6-subset of $[n]$, at $n=19$ ($27{,}132$ variables): $14756$.
4. `maxsat_pool.py`: a different kind of solver. PySAT's RC2 (core-guided MaxSAT on the Glucose 4 SAT solver) shares no code with the MIP and CP-SAT checks. It validates the pool again, counts weights by brute force, and gives the values above at every $n=19$–$27$ (about 1–2 minutes each; `maxsat_k6.log`).
5. HiGHS (20 min) and SCIP (18 min, bound 22925) could not close the gap on this program, so they give no verdict here.

## Fourth result: $k=5$, $s=3$ (no four pairwise disjoint 5-sets)

**Result.** For $k=5$ and $s=3$ the conjecture holds for every $n\ge 20$. With the results above, the conjecture is now known for $k=4$ when $s\le 3$ and for $k=5$ when $s\le 3$.

Known before: $n=20$ (Kleitman) and $n\ge (2s+1)k-s=32$ (Frankl). New: $21\le n\le 31$.

| $n$ | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $\mathrm{OPT}=m_5(n,3)$ | 11781 | 14706 | 18145 | 22155 | 26796 | 32131 | 38226 | 45150 | 52975 | 61776 | 71631 |

The program has $\binom{20}{5}=15{,}504$ variables, and $[20]$ has $488{,}864{,}376$ partitions into four 5-sets. A pool of $91{,}652$ partitions (`cuts_k5_s3.npy`), built by the lazy loop, suffices for every $n=21$–$31$: at each $n$ the optimum over the pool equals the conjectured value, and an exhaustive search finds no partition of $[20]$ inside the optimal solution. The optimum is "all sets meeting $\{1,2,3\}$".

Checks:

1. `emc_lazy_cpsat.py`: CP-SAT on the pool, every $n=21$–$31$ (about 7 minutes each; `lazycp_k5_s3.json`).
2. `emc_lazy_maxsat.py`: PySAT RC2 MaxSAT on the same pool, every $n=21$–$31$ (`lazyms_k5_s3.json`).
3. The pool was checked separately: all $91{,}652$ entries are genuine partitions of $[20]$ into four 5-sets. The weight formula of Lemma 2 was checked against a brute-force count over $\binom{[n]}{5}$ for every $n=21$–$31$.
4. `direct_pool.py`: untruncated CP-SAT, one variable per 5-subset of $[21]$ ($20{,}349$ variables), with shiftedness and the pool: $11781$ at $n=21$.

## Stronger partition constraints (used for the fifth and sixth results)

For a shifted $G$ and partitions $P,P'$ of $[m]$ into $s+1$ $k$-sets, write $P'\preceq P$ when every block of $P'$ lies componentwise below some block of $P$. If $P\subseteq G$ then $P'\subseteq G$, so the constraint "not all blocks of $P'$ are in $G$" implies the one for $P$. Each partition found in a lazy round is replaced by a $\preceq$-minimal one: repeatedly re-split the union of two blocks into two $k$-sets that lie below blocks of the current partition, whenever this makes a removed block no longer lie below any block. Every step yields a genuine partition of $[m]$, so the pool is still a set of valid constraints (each saved row is re-validated by the checkers). On all partitions for $(k,s)=(3,2),(3,3),(4,2)$, and on 200,000 random ones for $(4,3)$ and $(5,2)$, this local step always ended at a globally $\preceq$-minimal partition. Effect on solved cases: $k=4$, $s=3$, $n=17$ needs 11,130 constraints instead of 31,408; $k=5$, $s=3$, $n=21$ needs 14,278 instead of 91,652.

Two further changes: the search for partitions inside a solution is in C (`fastpm.c`, with a memo of sets already known to have no partition; checked to return exactly the same partitions as the Python search on random shifted families), and the CP-SAT loop is "anytime" (`emc_anytime_cpsat.py`): every intermediate solution worth more than $m_k(n,s)$ is searched for partitions, and only the last round has to be solved to optimality.

## Fifth result: $k=4$, $s=4$ (no five pairwise disjoint 4-sets)

**Result.** For $k=4$ and $s=4$ the conjecture holds for every $n\ge 20$.

Known before: $n=20$ (Kleitman) and $n\ge (2s+1)k-s=32$ (Frankl). New: $21\le n\le 31$.

| $n$ | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $\mathrm{OPT}=m_4(n,4)$ | 3876 | 4255 | 4979 | 5781 | 6665 | 7635 | 8695 | 9849 | 11101 | 12455 | 13915 |

The program has $\binom{20}{4}=4{,}845$ variables, and $[20]$ has $2{,}546{,}168{,}625$ partitions into five 4-sets. A pool of $12{,}468$ strengthened partitions (`k4s4/cuts_min_k4_s4.npy`, one lazy round) suffices for every $n=21$–$31$. The optimum value is attained by $\binom{[19]}{4}$ at $n=21$ and by "all sets meeting $\{1,2,3,4\}$" for $n\ge22$.

Checks, all on that one pool:

1. `emc_anytime_cpsat.py`: CP-SAT, formula weights, every $n$ (`k4s4/anytime_cpsat.log`).
2. `cpsat_pool.py`: CP-SAT with weights counted by brute force over $\binom{[n]}{4}$ and every pool row re-validated as a partition of $[20]$, every $n$ (`k4s4/cpsat_pool.log`).
3. `highs_pool.py`: HiGHS MIP, every $n$ (`k4s4/highs_pool.log`).
4. `scip_pool.py`: SCIP at $n=21$ (`k4s4/scip_pool.log`).
5. `direct_pool.py`: untruncated CP-SAT, one variable per 4-subset of $[n]$, shiftedness and the pool, no weights: $n=21$, $22$ and $31$ (`k4s4/direct_pool.log`).

The earlier attempt with 2.27 million unstrengthened partitions and MaxSAT had only reached $|\mathcal F|\le 3878$ at $n=21$.

## Sixth result: $k=4$, $s=5$ (no six pairwise disjoint 4-sets)

**Result.** For $k=4$ and $s=5$ the conjecture holds for every $n\ge 24$.

Known before: $n=24$ (Kleitman) and $n\ge (2s+1)k-s=39$ (Frankl). New: $25\le n\le 38$.

| $n$ | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\mathrm{OPT}=m_4(n,5)$ | 8855 | 8965 | 10235 | 11620 | 13125 | 14755 | 16515 | 18410 | 20445 | 22625 | 24955 | 27440 | 30085 | 32895 |

The program has $\binom{24}{4}=10{,}626$ variables, and $[24]$ has $4{,}509{,}264{,}634{,}875$ partitions into six 4-sets. A pool of $5{,}429$ strengthened partitions (`k4s5/cuts_min_k4_s5.npy`, built in five lazy rounds at $n=25,26$) suffices for every $n$. The optimum is attained by $\binom{[23]}{4}$ at $n=25$ and by "all sets meeting $\{1,\dots,5\}$" for $n\ge26$.

Checks, all on that one pool:

1. `emc_anytime_cpsat.py`: CP-SAT, formula weights, every $n$ (`k4s5/anytime_cpsat.log`).
2. `cpsat_pool.py`: CP-SAT, brute-force weights, every pool row re-validated as a partition of $[24]$, every $n$ (`k4s5/cpsat_pool.log`).
3. `highs_pool.py`: HiGHS MIP, every $n$ except $26$, where it hit its 900 s limit with bound 9684 (`k4s5/highs_pool.log`).
4. `scip_pool.py`: SCIP at $n=26$ also hit its time limit (1100 s, bound 10533) (`k4s5/scip_pool.log`).
5. `direct_pool.py`: untruncated CP-SAT, no weights: $n=25$, $26$ and $38$ (`k4s5/direct_pool.log`).
6. `maxsat_pool.py`: MaxSAT (PySAT RC2) at $n=26$: maximum 8965, in 56 s (`k4s5/maxsat_pool.log`). So $n=26$ too is confirmed by a solver other than CP-SAT.

## Seventh result: $k=4$, $s=6$ (no seven pairwise disjoint 4-sets)

**Result.** For $k=4$ and $s=6$ the conjecture holds for every $n\ge 28$.

Known before: $n=28$ (Kleitman) and $n\ge (2s+1)k-s=46$ (Frankl). New: $29\le n\le 45$.

| $n$ | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 | 40 | 41 | 42 | 43 | 44 | 45 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\mathrm{OPT}=m_4(n,6)$ | 17550 | 17550 | 18815 | 21010 | 23370 | 25901 | 28609 | 31500 | 34580 | 37855 | 41331 | 45014 | 48910 | 53025 | 57365 | 61936 | 66744 |

The program has $\binom{28}{4}=20{,}475$ variables, and $[28]$ has $13{,}189{,}599{,}057{,}009{,}375$ partitions into seven 4-sets. A pool of $5{,}844$ strengthened partitions (`k4s6/cuts_min_k4_s6.npy`, built at $n=29,30,31$) suffices for every $n$. The optimum is attained by $\binom{[27]}{4}$ for $n\le30$ and by "all sets meeting $\{1,\dots,6\}$" for $n\ge31$.

Checks, all on that one pool:

1. `emc_anytime_cpsat.py`: CP-SAT, formula weights, every $n$ (`k4s6/anytime_cpsat.log`).
2. `cpsat_pool.py`: CP-SAT, brute-force weights, every pool row re-validated as a partition of $[28]$, every $n$ (`k4s6/cpsat_pool.log`).
3. `maxsat_pool.py`: MaxSAT (PySAT RC2), every $n$ (`k4s6/maxsat_pool.log`).
4. `direct_pool.py`: untruncated CP-SAT, no weights: $n=29$, $30$ and $45$ (`k4s6/direct_pool.log`).

HiGHS did not finish $n=29$ or $n=45$ in 19 minutes, so it was stopped.

## Eighth result: $k=4$, $s=7$ (no eight pairwise disjoint 4-sets)

**Result.** For $k=4$ and $s=7$ the conjecture holds for every $n\ge 32$.

Known before: $n=32$ (Kleitman) and $n\ge (2s+1)k-s=53$ (Frankl). New: $33\le n\le 52$.

| $n$ | 33 | 34 | 35 | 36 | 37 | 38 | 39 | 40 | 41 | 42 | 43 | 44 | 45 | 46 | 47 | 48 | 49 | 50 | 51 | 52 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\mathrm{OPT}=m_4(n,7)$ | 31465 | 31465 | 31885 | 35154 | 38640 | 42350 | 46291 | 50470 | 54894 | 59570 | 64505 | 69706 | 75180 | 80934 | 86975 | 93310 | 99946 | 106890 | 114149 | 121730 |

The program has $\binom{32}{4}=35{,}960$ variables, and $[32]$ has $59{,}287{,}247{,}761{,}257{,}140{,}625$ partitions into eight 4-sets. A pool of $6{,}276$ strengthened partitions (`k4s7/cuts_min_k4_s7.npy`, built at $n=33$, $34$, $35$) suffices for every $n$. The optimum is attained by $\binom{[31]}{4}$ for $n\le34$ and by "all sets meeting $\{1,\dots,7\}$" for $n\ge35$.

$n=35$ is the hard one: the two families are close there ($31{,}465$ against $31{,}885$). It was done with the case split above. Case 3 (both $A=\{1,2,3,32\}$ and $B=\{8,9,10,11\}$ in $G$) was run through CP-SAT with core-guided, tree-search and LP workers (`bound_probe.py 4 7 35 ... core,lb_tree_search,max_lp`): the upper bound reached $31{,}885$ after 3,129 s and $31{,}804$ after 3,724 s, so in case 3 every family has at most $31{,}804$ sets (`k4s7/case3_n35_cpsat_core.log`). Cases 1 and 2 are at most $\binom{31}{4}$ and $\binom{35}{4}-\binom{28}{4}=31{,}885$ by counting.

Checks, all on that one pool:

1. `emc_anytime_cpsat.py`: CP-SAT, formula weights, every $n$ but 35 (`k4s7/anytime_cpsat.log`; $n=35$ hit its time limit there and was done by the split).
2. `cpsat_pool.py`: CP-SAT, brute-force weights, every pool row re-validated as a partition of $[32]$, every $n$ but 35 (`k4s7/cpsat_pool.log`).
3. `maxsat_pool.py`: MaxSAT (PySAT RC2), every $n$ but 35 (`k4s7/maxsat_pool.log`).
4. `direct_pool.py`: untruncated CP-SAT, no weights: $n=33$, $34$ and $52$ (`k4s7/direct_pool.log`).
5. $n=35$, case 3: CP-SAT as above, and MaxSAT with `maxsat_target.py 4 7 35 cuts_min_k4_s7.npy split stratified g4` (RC2, hardening off): its core lower bound reached $\binom{35}{4}-31{,}885=20{,}475$ after 1,593 s, so case 3 has at most $31{,}885$ (`k4s7/case3_n35_maxsat_target.log`); plain (unstratified) RC2 reached the same bound after 1,600 s. Plain RC2 optimisation of case 3 did not finish in 2 hours, since it has to prove the true case-3 optimum ($31{,}390$ is the best found), not just the bound.

## Faster partition search and a case split (used from $k=4$, $s=7$ on)

**Pruned search (`fastpm2.c`).** For $k$-sets write $X\le Y$ when the $j$-th smallest element of $X$ is at most the $j$-th smallest of $Y$ for every $j$. If $G$ is shifted, $X\le Y$ and $Y$ has a partition into members of $G$, then so does $X$ (the order-preserving bijection $Y\to X$ moves every block down, and blocks moved down stay in $G$). At a node $R$ of the search, if a block $M$ was tried and $R\setminus M$ has no partition, then every candidate $M'\le M$ gives $R\setminus M\le R\setminus M'$, so $R\setminus M'$ has none either and $M'$ is skipped. Candidates are tried in decreasing order of element sum, so a block is always tried before the blocks below it. The search stays exhaustive. On 210 random shifted families it returned exactly the partitions of `fastpm.c`; on the $m=32$ families it cut one search from 18 s to under 0.01 s.

**Case split (`emc_split_cpsat.py`).** Let $m=(s+1)k$ and $A=\{1,\dots,k-1,m\}$, $B=\{s+1,\dots,s+k\}$, the two "first sets not in" the two extremal families. A shifted $G$ either (1) misses $A$, so no member contains $m$ and $|F|\le\binom{m-1}{k}$ after untruncation; or (2) misses $B$, so every member meets $[s]$ and $|F|\le\binom nk-\binom{n-s}k$; or (3) contains both. Cases 1 and 2 are at most the conjectured value by the Erdős–Ko–Rado-type counts, so only case 3 needs a solver: the same program with $x_A=x_B=1$ forced. `maxsat_pool.py ... split` runs the MaxSAT recheck on case 3.

**Stopping at the target (`maxsat_target.py`).** RC2 raises a lower bound on the minimum cost as it finds cores (the sum of the core weights). We only need $\binom nk-\text{cost}\le m_k(n,s)$, not the optimum, so the run stops as soon as the cost reaches $\binom nk-m_k(n,s)$. Clause hardening is switched off so that the bound is for the formula as given. Tested on $k=4$, $s=4$, $n=21$ (proves the bound in 5 s) and with a 40-row pool there (correctly fails: optimum 4,546 above 3,876). On case 3 this finishes where full optimisation does not, because the case-3 optimum lies well below the target.

## Tried and not finished

- $k=7$, $s=2$ (open range $22\le n\le 32$). The program has $\binom{21}{7}=116{,}280$ variables and $[21]$ has $66{,}512{,}160$ partitions into three 7-sets. Neither MaxSAT nor CP-SAT finished one round in 15 minutes with $100{,}000$ partitions, so it was stopped. With strengthened partitions and the anytime loop (`emc_anytime_cpsat.py 7 2 22`, 14 minutes, pool $10{,}870$) the best solution reached the conjectured $93{,}024$ but the bound stayed at $156{,}115$.

## Files

- `emc_ilp.py`: main program (HiGHS).
- `emc_verify.py`: independent checks A (CP-SAT) and B (direct, untruncated).
- `emc_lazy.py`: same program with lazily added partition constraints, for larger cases ($k=4$, $s=3$; $k=6$, $s=2$). It saves its constraint pool as `cuts_k{k}_s{s}.npy`.
- `emc_lazy_cpsat.py`: CP-SAT version of the lazy loop (used for $k=6$); saves the pool every round.
- `cpsat_pool.py`, `direct_pool.py`: CP-SAT rechecks of a saved pool (truncated and untruncated).
- `scip_pool.py`, `highs_pool.py`: SCIP and HiGHS rechecks of a saved pool.
- `emc_lazy_maxsat.py`: the lazy loop with an incremental MaxSAT solver (PySAT RC2) in place of a MIP.
- `maxsat_pool.py`: MaxSAT (PySAT RC2) recheck of a saved pool. On the $k=4$, $s=3$ pool it gives 1379 at $n=17$ in 2 s.
- `cuts_k4_s3.npy`, `cuts_k6_s2.npy`, `cuts_k5_s3.npy`: saved pools, one int64 bitmask per set, $s+1$ per row.
- `cutmin.py`, `fastpm.c` / `fastpm.py` (build: `gcc -O3 -shared -fPIC -o libfastpm.so fastpm.c`): constraint strengthening (Python and C) and the C partition search.
- `emc_lazy_maxsat_min.py`: MaxSAT lazy loop with strengthened constraints. `emc_anytime_cpsat.py`: anytime CP-SAT loop with strengthened constraints.
- `fastpm2.c` / `fastpm2.py` (build: `gcc -O3 -march=native -shared -fPIC -o libfastpm2.so fastpm2.c`): the pruned partition search, used by the loops from $k=4$, $s=7$ on. `emc_split_cpsat.py`: anytime loop on case 3 of the split.
- `k4s4/`: pool and logs for the fifth result.
- `k4s5/`: pool and logs for the sixth result.
- `k4s6/`: pool and logs for the seventh result.
- `k4s7/`: pool and logs for the eighth result. `bound_probe.py`: CP-SAT on case 3 of the split with chosen workers. `maxsat_target.py`: RC2 that stops once its core lower bound is at or below the target.
