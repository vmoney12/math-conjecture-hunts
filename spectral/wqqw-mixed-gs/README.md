# Wang–Qiu–Qian–Wang Conjecture 8 (mixed graphs, generalized Hermitian spectrum): held for every mixed graph on at most 7 vertices

Worked out Nov 27 2026, about 01:10–02:31 UTC. Not posted anywhere. No counterexample; this is a "held" item.

## The conjecture

W. Wang, L. Qiu, J. Qian, W. Wang, "Generalized spectral characterization of mixed graphs", Electron. J. Combin. 27(4) (2020) #P4.55, Conjecture 8 (read through a fetch tool, PDF text).

For a mixed graph $G$ on $n$ vertices, $H = H(G)$ is its Hermitian adjacency matrix ($1$ for a digon, $i$ for an arc $u \to v$, $-i$ for $v \to u$), $e$ the all-ones vector and $W = [e, He, \dots, H^{n-1}e]$. The generalized Hermitian spectrum is the pair of spectra of $H$ and of $J - I - H$. $G$ is *SHDGS* if every mixed graph with the same generalized Hermitian spectrum is isomorphic to $G$ or to its converse $G^T$, and *RHDGS* if this holds among self-converse mixed graphs. Put $d = 2^{-\lfloor n/2 \rfloor}|\det W|$.

**Conjecture 8.** If $G$ is self-converse and $d$ is odd and square-free, then $G$ is RHDGS. If in addition every prime factor of $d$ is $\equiv 3 \pmod 4$ ("norm-free"), then $G$ is SHDGS.

## Check (`mixgs.cpp`, `post.py`, `run7.sh`)

- Generalized cospectral mixed graphs have the same $W^*W$, so the same $|\det W|$. So only graphs with $d$ odd and square-free can be candidates or mates of candidates, and filtering on $d$ loses nothing.
- `nauty-geng -q n | nauty-directg -q` lists every mixed graph on $n$ vertices up to isomorphism (a digon is a pair of opposite arcs). `mixgs` computes $\det W$ exactly over the Gaussian integers, keeps graphs with $d$ odd and square-free, and prints exact characteristic polynomials of $H$ and $J - I - H$ (Faddeev–LeVerrier over $\mathbb Z[i]$).
- `post.py` groups the kept graphs by the two polynomials, tests self-converseness with canonical labels (`nauty-labelg`), and flags a violation when a self-converse graph's group holds another self-converse graph (RHDGS part), or when $d$ is norm-free and the group holds any other graph (SHDGS part).
- **Validation:** for $n = 2, \dots, 6$ the counts of self-converse graphs with $d$ odd square-free (1, 1, 6, 54, 826) and of those also norm-free (1, 1, 6, 39, 464) match Table 1 of the paper exactly (`post_small.out`).

## Result

$n = 7$: all 882,033,440 mixed graphs (this is the number of digraphs on 7 vertices, OEIS A000273), no overflow or inexact case (`e7_all.txt`). 258,886 have $d$ odd and square-free; 28,962 of them are self-converse, 10,703 of those norm-free. **No violation of either part** (`post7.out`). $n \le 6$: no violation either. The kept list is `pass_7.txt.gz` (graph6/digraph6 string, $d$, $\mathrm{Re}\det W$, $\mathrm{Im}\det W$, the two polynomials).

$n = 8$ (about $1.8 \times 10^{12}$ mixed graphs) is out of reach this way.

## Literature check

Only the paper itself and search results were read. A 2025 follow-up seen in search still treats Conjecture 8 as open; the proved cases there are undirected and self-converse oriented graphs. Whether anyone has checked $n = 7$ before was not found. Treat this as a new but minor confirmation.
