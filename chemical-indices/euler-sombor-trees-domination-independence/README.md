# Euler–Sombor index of trees with given domination or independence number (tally #121)

Source: Sekar et al., Ars Combin. 167 (2026) 57–77. Checked 3:59 PM ET Nov 26, 2026.

$EU(T)=\sum_{uv\in E}\sqrt{d_u^2+d_v^2+d_ud_v}$. Elliptic Sombor: $ESO=\sum(d_u+d_v)\sqrt{d_u^2+d_v^2}$; the paper's own wording is also read as $ESO_2=\sum(d_u^2+d_v^2)^{3/2}$, and both were checked.

## What was tested

Every tree with $4\le n\le27$ vertices: 1,198,738,053 trees in total, generated with `nauty-gentreeg -p` (counts agree with OEIS A000055). For each tree, `code/ed.c` computes the domination number $\gamma$ (three-state tree DP), the independence number $\beta$ (two-state DP), and $EU$, $ESO$ and $ESO_2$. It keeps the minimum and maximum, how many trees reach each, and one example, for each $(n,\gamma)$ and $(n,\beta)$.

Second code path: `code/brute.py` uses networkx trees, finds $\gamma$ and $\beta$ by brute force over vertex subsets, and recomputes everything for $n\le12$. It agrees with the scanner on all 102 $(n,\text{index},k)$ cases.

## Theorems in the paper (all hold, all already known)

- **Thm 3.2 (lower bound, given $\gamma$):** $EU\ge g(n,\gamma)=(3\sqrt{19}+\sqrt7-6\sqrt3)n+(24\sqrt3-9\sqrt{19}-3\sqrt7)\gamma+2\sqrt7-6\sqrt3$.
  - Never violated for $n\le27$.
  - Equality holds only at $(n,\gamma)$ = (6,2), (9,3), (12,4), (13,4), (15,5), (16,5), (18,6), (19,6), (20,6), (21,7), (22,7), (23,7), (24,8), (25,8), (26,8), (27,8), (27,9).
  - The extremal family needs a path $P_{3l}$ with $l\ge3$ before its second operation. So outside that narrow band the bound is not sharp, and the true minimum with given $\gamma$ is still open for most $(n,\gamma)$. See `results/cmp_output.txt`.
- **Thm 3.3 (upper bound, given $\gamma$):** $EU\le h(n,\gamma)$. The unique maximiser is the star $S_{n-\gamma+1}$ with a pendant edge on $\gamma-1$ of its leaves. It holds and is unique for every $(n,\gamma)$.
- **Thm 4.2 (upper bound, given $\beta$):** the unique maximiser is $S_{n,\beta}=K_{1,\beta}$ with a pendant edge on $n-\beta-1$ of its leaves. It holds and is unique for every $(n,\beta)$.
- **Already known:**
  - Thms 3.2–3.3 are Das–Mondal–Pal, MATCH 95(3) (2026) 777–811, Thms 5–6.
  - Thm 4.2 is Ren–Cao–Wang–Zhou, MATCH 94(3) (2025) 739–760, Thm 1 (stated there with matching number).

## Open Problem 5.2: minimum $EU$ over trees with given independence number

Neither Ren et al. nor Zhou–Lin–Miao (arXiv 2103.04645, for the Sombor index) gives this minimum, except Zhou–Lin–Miao at $n=2m$. Write $\nu=n-\beta$ for the matching number.

**Conjectured answer.** Some minimiser is a *subdivided skeleton tree*, built in four steps:

1. Take $\nu$ centres.
2. Join the centres by any tree (the skeleton).
3. Subdivide each skeleton edge once, which adds $\nu-1$ connectors of degree 2.
4. Hang $n-2\nu+1$ leaves on the centres.

If centre $i$ has skeleton degree $c_i\ge1$ and $\ell_i\ge0$ leaves, with $d_i=c_i+\ell_i$, then

$$\min EU=\min\Big\{\sum_{i=1}^{\nu}\big[\ell_i\,f(1,d_i)+c_i\,f(2,d_i)\big]\ :\ c_i\ge1,\ \sum c_i=2\nu-2,\ \sum\ell_i=n-2\nu+1\Big\},$$

where $f(a,b)=\sqrt{a^2+ab+b^2}$. When $\nu=1$ the answer is the star.

- `code/fam52.py` computes this minimum by dynamic programming over the centres.
- It equals the true minimum for every $(n,\beta)$ with $n\le27$, with no exception (`results/problem52_family_check.txt`, `results/problem52_minima_table.txt`).
- Shape of the optimum:
  - For small $\nu$, the skeleton is a star whose centre takes all the connectors, and the centre degrees are as equal as possible (for example $n=27$, $\nu=4$ gives centre degrees 7, 7, 6, 6).
  - For $\nu$ close to $n/2$, the centre degrees cluster at 2 and 3.
- No closed form yet.

**Partial proof.** Let $K$ be a minimum vertex cover chosen with no leaves, so $|K|=\nu$ by König, and let $I=V\setminus K$.

- (i) An $I$-vertex of degree $k\ge3$ can lose one edge to a leaf elsewhere, which keeps $n$ and $\nu$ and lowers $EU$. The reason is that each step $f(a,k)-f(a,k-1)$ is more than 0.5, while $f(2,d)-f(1,d)\le\sqrt7-\sqrt3\approx0.914$ and decreases in $d$.
- (ii) A $K$–$K$ edge $vw$ where $v$ has a leaf $x$ can be replaced by $xw$ without raising $EU$.
- Still open: a $K$–$K$ edge where neither end has a leaf. That case is what is missing for a full proof.

**Status: conjecture, verified for $n\le27$.**

## Open Problem 5.3: elliptic Sombor index of trees with given domination number

- **Maximum.** For both $ESO$ and $ESO_2$, the maximiser for every $(n,\gamma)$ with $n\le27$ is the same tree as for $EU$: the star $S_{n-\gamma+1}$ with a pendant edge on $\gamma-1$ leaves. It is unique each time. Its value is $(n-2\gamma+1)F(1,n-\gamma)+(\gamma-1)F(2,n-\gamma)+(\gamma-1)F(1,2)$. See `results/problem53_eso_check.txt`.
- **Minimum: Theorem 3.2's family does not carry over.**
  - The family $\mathcal T$ is the $EU$ minimiser where Thm 3.2 is sharp. It has $n-3\gamma+2$ leaves, $n-3\gamma$ vertices of degree 3 and $6\gamma-n-2$ of degree 2.
  - For $ESO$ and $ESO_2$, other trees with the same degree sequence go below $\mathcal T$ at every $(n,\gamma)$ with $3\gamma<n\le6\gamma-2$ tested: 30 cases each, for example $n=27$, $\gamma=8$, where $ESO=327.69<331.56$.
  - The reason: those trees hang the leaves on the degree-3 vertices instead of on degree-2 vertices. Compare
    - $F(1,3)+F(2,2)=23.96$ against $F(1,2)+F(2,3)=24.74$ for $ESO$;
    - $f(1,3)+f(2,2)=7.07$ against $f(1,2)+f(2,3)=7.00$ for $EU$, which goes the other way.
  - A formula with every leaf on a degree-3 vertex gives the exact $ESO$ minimum in 31 of 44 in-band cases. In the other cases the domination number blocks that shape (`code/eso_min.py`, `results/problem53_eso_min_candidate.txt`).
- **Status: maximum conjectured and verified for $n\le27$; minimum not settled.**

## Files

- `code/ed.c`: the scanner. Input is gentreeg parent arrays, output is min and max per $(n,k)$.
- `code/run.sh`: runs 4 parts per $n$.
- `code/merge.py`: merges the parts.
- `code/cmp.py`: checks Thms 3.2, 3.3 and 4.2.
- `code/tab.py`: tables per $(n,k)$.
- `code/fam52.py`: Problem 5.2 family DP.
- `code/eso_cmp.py`: Problem 5.3 maximum, and comparison with $\mathcal T$.
- `code/eso_min.py`: $ESO$ minimum candidate.
- `code/brute.py`: networkx brute force, $n\le12$.
- `results/ed_4_22.txt`, `results/ed_23_27.txt`: raw extremes and examples for every $(n,k)$.
- The other files in `results/` are the check outputs named above.
