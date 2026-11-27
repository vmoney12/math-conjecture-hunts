# Pineapple and kite conjectures at small $n$ (Tait–Tobin settle both for large $n$ only)

Checked Nov 26 2026, about 23:00–23:15 UTC. Not posted anywhere. Computer checks only; no proof.

## The conjectures

- **Pineapple (Aouchiche et al., 2008):** over connected graphs on $n$ vertices, $\lambda_1 - 2m/n$ is maximised by a pineapple ($K_q$ with $n - q$ pendant vertices at one clique vertex). Tait–Tobin (arXiv 1606.01916) prove it for large $n$. Row 117 of the tally already checked this to 10 vertices (`agx-index-vns17`).
- **Kite (Cioabă–Gregory):** over connected graphs on $n$ vertices, the principal ratio $x_{\max}/x_{\min}$ of the Perron vector is maximised by a kite ($K_q$ with a pendant path). Tait–Tobin prove it for large $n$, and Liu–He (arXiv 2106.10967) for $n \ge 5000$, as far as we read. So the range $11 \le n \le 4999$ looks open.

## Results

- Every connected graph on 4 to 10 vertices (`irr.cpp`, `pr.cpp`, outputs `irr_out.txt`, `pr_out.txt`): the pineapple is the unique maximiser of $\lambda_1 - 2m/n$ (at $n = 10$: $K_6$ plus 4 pendants, $1.344852190759$), and a kite is the maximiser of the principal ratio (at $n = 10$: $K_5$ plus $P_5$, ratio $841.88025415623$). Best kites at $n = 11, 12$: $q = 5$, ratio $3191.81$; $q = 6$, ratio $13239.56$.
- Structured search for the kite conjecture up to 45 vertices (`headpath3.py`, `headpath3_7_45.txt`): every graph made of a head $H$ and a pendant path attached at one vertex of $H$, for $H$ any connected graph on at most 7 vertices or a near-clique ($K_s - e$, $K_s - 2e$, $K_s$ with an edge removed at the attachment vertex, $K_s$ plus a pendant or a degree-2 vertex, $s \le 24$). Leaving out graphs that are themselves kites, the best one is always at least 23% below the best kite (between 23% and 34% for $n = 5..45$). The near-clique heads $K_s - e$ come closest at large $n$.
- All connected graphs on 11 vertices (`both.cpp`, about a billion graphs) were queued for both conjectures.

## Numerical note

At large $n$ the principal ratio exceeds $10^{10}$ and an eigenvector from a dense solver loses the small entries. `headpath3.py` takes $\lambda_1$ from the full matrix and rebuilds the Perron vector exactly: along the path from the free end, $x_{\text{end}} = 1$, $x_j = \lambda x_{j+1} - x_{j+2}$; on the head, $x_H = c\,(\lambda I - A_H)^{-1} e_v$, scaled to match at the attachment vertex $v$. It agrees with the direct eigenvector at $n = 10$. An earlier version without this step gave false "beats the kite" hits from $n = 16$ on.

## Literature check

Statements from Tait–Tobin 1606.01916 and Liu–He 2106.10967 as summarised earlier in the hunt; not re-read here.
