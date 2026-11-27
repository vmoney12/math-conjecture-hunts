# Lvov–Van Werde Conjecture 3.1 (square-free walk-matrix determinants): consistent with simulation

Worked out Nov 26–27 2026, about 23:40–00:40 UTC. Not posted anywhere. No disproof; this is a "held" item.

## The conjecture

As stated in A. Van Werde, arXiv 2511.19625v2, Conjecture 3.1 (attributed to Lvov and Van Werde; read through a fetch tool): let $X$ be a uniformly random symmetric $n \times n$ matrix with entries in $\{0,1\}$ (diagonal included), $\zeta$ uniform in $\{0,1\}^n$, independent, and $W = [\zeta, X\zeta, \dots, X^{n-1}\zeta]$ the walk matrix. Then
$$\lim_{n\to\infty} \Pr(\det W \text{ is square-free}) = \prod_p c_p, \qquad c_p = \big(1 - p^{-2} - p^{-3} + p^{-4}\big)\prod_{k \ge 1}\big(1 - p^{-2k}\big),$$
with $\prod_p c_p \approx 0.29428$ (recomputed here). Local factors: $c_2 = 0.47337$, $c_3 = 0.75752$, $c_5 = 0.91393$, $c_7 = 0.95675$.

## Checks

**Local factors, $\Pr(p^2 \nmid \det W)$** (`wsq.cpp`: exact elimination mod $p^2$ with full pivoting; if no unit pivot is left and the remaining block has size at least 2 then $v_p(\det) \ge 2$, and a $1\times1$ block is read mod $p^2$; 20,000 samples each, standard error about 0.002–0.0035; cross-checked against exact determinants at $n = 10$ with `exact.py`). Output `wsq_out.txt`.

| $n$ | $p=2$ | $p=3$ | $p=5$ | $p=7$ |
|---|---|---|---|---|
| 20 | 0.4757 | 0.7600 | 0.9134 | 0.9572 |
| 40 | 0.4691 | 0.7498 | 0.9138 | 0.9542 |
| 80 | 0.4759 | 0.7568 | 0.9124 | 0.9590 |
| conjecture | 0.4734 | 0.7575 | 0.9139 | 0.9568 |

All within about 2.5 standard errors. At $n = 10$ the factors are visibly off (finite size: $p = 3$: 0.691, $p = 5$: 0.806).

**Whole product** (`sqfree.py`: exact Bareiss determinants, test $p^2 \mid \det$ for every prime $p < 10^5$; 3,000 samples, so this checks the product up to that prime cutoff). Output `sqfree_out.txt`.
- $n = 16$: 0.3103 ± 0.0084 (13 zero determinants among 3,000) vs 0.2943.
- $n = 24$: 0.2860 ± 0.0083 (no zero determinants) vs 0.2943.

Both within 2 standard errors; the $n = 16$ excess shrinks by $n = 24$, as finite-size effects should.

## Verdict

Consistent with the conjecture at the sizes reachable; nothing to report. A disproof would need a provable asymptotic mismatch, which simulation cannot give.

## Literature check

Only 2511.19625v2 was read (statement and the $c_p$ formula). The cited Lvov–Van Werde source was not read.
