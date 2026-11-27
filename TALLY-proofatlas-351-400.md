# ProofAtlas Top 500 (v35), ranks 351–400: tally

One line per problem tried. Times are UTC, Nov 26 2026.

Summary (01:55 UTC Nov 27, continuation): 50 problems triaged; only rank 375 (Erdős matching conjecture) had a computer angle. Eight new slices proved, each checked by at least two different solvers, none in print: $\nu\le2$ for $k=4,5$ (all $n$), $k=6$ with $\nu\le2$, $k=5$ with $\nu\le3$, and $k=4$ with $\nu\le3,4,5,6,7$. $k=7$, $\nu\le2$ stopped with a partial bound; $k=5$, $\nu\le4$ in progress. The other 49 problems are out of reach.

| Rank | Problem | Outcome | Time |
|---|---|---|---|
| 351 | Minkowski's conjecture (products of linear forms) | abandoned: known through dimension 9; next case far beyond a 15-minute search | 02:10 |
| 355 | Projective plane of non-prime-power order (order 12) | abandoned: order 12 search is far out of reach (order 10 took years of CPU) | 02:10 |
| 357 | Pólya's conjecture (variant on ProofAtlas) | abandoned: no finite search angle in the stated form | 02:10 |
| 359 | Turán density of $K_4^{(3)}$ | abandoned: flag-algebra bounds already far beyond what a small run can improve | 02:10 |
| 363 | Frankl's union-closed sets conjecture | abandoned: small-universe cases already verified to large sizes in print | 02:10 |
| 371 | Square-lattice site percolation threshold (closed form) | abandoned: numerical estimates already to ~10 digits; no proof angle | 02:10 |
| 372 | Sums of three cubes | abandoned: open cases need $10^{17}$-scale searches | 02:10 |
| 376 | Lovász conjecture (disputed claim) | abandoned: no finite counterexample angle | 02:10 |
| 380 | MUBs in dimension 6 | abandoned: numerical searches exhausted in print; no exact method in reach | 02:10 |
| 383 | Andrews–Curtis conjecture | abandoned: known potential counterexamples resist large searches already | 02:10 |
| 384 | Pisot substitution conjecture | abandoned: no finite search angle | 02:10 |
| 393 | F-conjecture for $\overline M_{0,n}$ | abandoned: known through n = 7 by computer; n = 8 is out of reach here | 02:10 |
| 395 | Hall's conjecture | abandoned: record searches already to $10^{18}$+ | 02:10 |
| 396 | Voronoi conjecture on parallelohedra | abandoned: known through dimension 5; no small computation | 02:10 |
| 352–354, 356, 358, 360–362, 364–370, 373–374, 377–379, 381–382, 385–392, 394, 397–400 | deep structural problems | abandoned: no computer-search or short-proof angle | 02:10 |
| 375 | Erdős matching conjecture, case $\nu\le2$ | new result (computer-assisted, unposted): conjecture holds for $\nu\le2$, $k=4$ ($n=13..17$ were open) and $k=5$ ($n=16..22$ were open), so $\nu\le2$ is settled for all $n$ when $k\le5$; checked with HiGHS, CP-SAT and an untruncated formulation. See proofatlas-351-400/375-erdos-matching/README.md | 02:35 |
| 375b | Erdős matching conjecture, $k=4$, $\nu\le3$ | new result (computer-assisted, unposted): holds for $n=17..24$, the open range, so $k=4$, $\nu\le3$ is settled for all $n$; checked with HiGHS lazy cuts, CP-SAT on the saved 180,000-constraint pool, and an untruncated CP-SAT run | 02:57 |
| 375c | Erdős matching conjecture, $k=6$, $\nu\le2$ | new result (computer-assisted, unposted): holds for $n=19..27$, the open range, so $\nu\le2$ is settled for all $n$ when $k\le6$; checked by CP-SAT lazy cuts (590,504 constraints), CP-SAT on the validated pool and untruncated CP-SAT, and by MaxSAT (PySAT RC2) at every $n$; HiGHS and SCIP too slow; no paper found covering it | 05:05 |
| 375d | Erdős matching conjecture, $k=4$, $\nu\le4$, $n=21..31$ | new result (computer-assisted, unposted): holds for $n=21..31$, the open range, so $k=4$, $\nu\le4$ is settled for all $n$. Stronger (dominance-minimal) partition constraints: a validated pool of 12,468 suffices. Checked by CP-SAT (formula and brute-force weights) and HiGHS at every $n$, SCIP at $n=21$, untruncated CP-SAT at $n=21,22,31$. (Earlier attempt with 2.27M plain constraints only reached $\le3878$ at $n=21$.) | 19:20 |
| 375e | Erdős matching conjecture, $k=5$, $\nu\le3$ | new result (computer-assisted, unposted): holds for $n=21..31$, the open range, so $k=5$, $\nu\le3$ is settled for all $n$; a validated pool of 91,652 partitions suffices; checked by CP-SAT and by MaxSAT (PySAT RC2) at every $n$, plus untruncated CP-SAT at $n=21$; no paper found covering it | 07:04 |
| 375f | Erdős matching conjecture, $k=7$, $\nu\le2$, $n=22..32$ | abandoned: $\binom{21}{7}=116{,}280$ variables; MaxSAT and plain CP-SAT stalled in a round; the stronger anytime loop (19:42–19:57) reached the conjectured 93,024 as best solution but the bound stayed at 156,115 | 19:57 |
| 375g | Erdős matching conjecture, $k=4$, $\nu\le5$, $n=25..38$ | new result (computer-assisted, unposted): holds for $n=25..38$, the open range (Frankl 2017's range is only $n=24$ here), so $k=4$, $\nu\le5$ is settled for all $n$; 5,429 strengthened partitions; CP-SAT with formula and brute-force weights at every $n$, HiGHS at every $n$ but 26, untruncated CP-SAT at 25, 26, 38; at 26 HiGHS and SCIP timed out and MaxSAT (RC2) confirmed 8965 | 20:40 |
| 375h | Erdős matching conjecture, $k=4$, $\nu\le6$, $n=29..45$ | new result (computer-assisted, unposted): holds for $n=29..45$, the open range, so $k=4$, $\nu\le6$ is settled for all $n$; 5,844 strengthened partitions, all valid; CP-SAT with formula and brute-force weights and MaxSAT (RC2) at every $n$, untruncated CP-SAT at 29, 30, 45 | 21:23 |
| 375i | Erdős matching conjecture, $k=4$, $\nu\le7$, $n=33..52$ | new result (computer-assisted, unposted): holds for $n=33..52$, the open range, so $k=4$, $\nu\le7$ is settled for all $n$; 6,276 strengthened partitions, all valid; CP-SAT (formula and brute-force weights) and MaxSAT (RC2) at every $n$ but 35, untruncated CP-SAT at 33, 34, 52; $n=35$ (the near-tie, 31,465 vs 31,885) by a three-case split, the hard case closed by CP-SAT's core-guided bound (31,804) and by two RC2 runs whose core lower bound reached the target | 01:55 Nov 27 |
