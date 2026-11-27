# Hosamani (arXiv 2026): the claimed maximum ISI graphs with fixed diameter are wrong for every diameter ≥ 3 and every n

Nov 26 2026, about 3:05 AM ET. Computer-checked, with an exact symbolic argument for every n. Not posted anywhere.

## The paper

S. M. Hosamani, *Maximum Inverse Sum Indeg Index of Trees and Unicyclic Graphs with Fixed Diameter*, arXiv 2603.10603v1 (submitted March 11, 2026, math.CO). A preprint, not a journal paper.

Index: $\mathrm{ISI}(G)=\sum_{uv\in E}f(d_u,d_v)$ with $f(x,y)=\dfrac{xy}{x+y}$.

Theorem 4.1 claims:

1. Trees, $d\ge3$, $n\ge d+3$: $\mathrm{ISI}(T)\le\mathrm{ISI}(T^*_{n,d})$, where $T^*_{n,d}$ is the diameter path $u_1\cdots u_{d+1}$ with all $n-d-1$ pendant vertices at $u_2$. Value $(n-d)f(1,n-d+1)+(d-3)f(2,2)+f(2,n-d+1)+f(1,2)$.
2. Unicyclic, $d=2$, $n\ge4$: maximum $S_n^+$ (triangle with $n-3$ pendants at one vertex).
3. Unicyclic, $d=3$, $n\ge5$: maximum $C^*_n=C_n(n-4,1,0)$ (triangle, $n-4$ pendants at one vertex, 1 at a second). Value $(n-4)f(1,n-2)+f(2,n-2)+f(3,n-2)+f(2,3)+f(1,3)$.
4. Unicyclic, $d\ge4$, $n\ge d+2$: maximum $U_{n,d}$ (diameter path $v_1\cdots v_{d+1}$, a new vertex $w$ joined to $v_2$ and $v_4$, and $n-d-2$ pendants at $v_2$).

The paper's own Table 1 marks hypothesis (ii) of its general theorems as failing for this $f$ ("No (reverse)"), then says the transformations "must be applied in the opposite direction" and omits the verification. So Theorem 4.1 is asserted, not proved.

## Result

Only claim 2 is true (for $n\ge6$ there is only one unicyclic graph with diameter 2). Claims 1, 3 and 4 are false for every $n$ and $d$ in their ranges, except $n=5$ in claim 3, where $C^*_5$ is the only candidate.

## Smallest counterexamples (exact)

- Trees, $n=6$, $d=3$: the balanced double star (two adjacent degree-3 vertices, two leaves each) has $\mathrm{ISI}=9/2$; $T^*_{6,3}$ has $22/5$. File `results/isi_tree_n6_d3.g6`.
- Unicyclic, $n=6$, $d=3$: the triangle with one pendant at each vertex has $27/4$; $C^*_6$ has $2771/420\approx6.598$. File `results/isi_unicyclic_n6_d3.g6`.
- Unicyclic, $n=6$, $d=4$: a triangle with a pendant at one vertex and a pendant path of length 2 at another has $6.5167$; $U_{6,4}$ has $6.3$.

## Every n: one pendant move

In each claimed extremal graph, move one pendant vertex from the big vertex ($u_2$, or the loaded triangle vertex, or $v_2$) to its degree-2 neighbour on the path or cycle. The diameter does not change, and the ISI change depends only on $D$, the big vertex's degree ($D\ge4$ throughout the range):

| claim | moved graph minus claimed, exactly |
|---|---|
| trees, $d=3$ | $\dfrac{(D-3)(5D^2-8)}{6D(D+1)(D+2)}$ |
| trees, $d\ge4$ | $\dfrac{19D^3-43D^2-22D+80}{20D(D+1)(D+2)}$ |
| unicyclic, $d=3$, $n\ge6$ | $\dfrac{(D-3)(21D^3+89D^2-22D-120)}{20D(D+1)(D+2)(D+3)}$ |
| unicyclic, $d\ge4$, $n\ge d+3$ | $\dfrac{(3D-4)(7D^2-3D-30)}{20D(D+1)(D+2)}$ |

Each is positive for every $D\ge4$: after the shift $D=E+4$ every numerator has only positive coefficients (`results/pendant_move_symbolic.txt`). They tend to $5/6$, $19/20$, $21/20$, $21/20$.

For unicyclic $n=d+2$ (no pendants to move), $d\ge5$: the triangle with two pendant paths (lengths 2 and $d-3$) beats $U_{d+2,d}$ by exactly $13/60$. $d=4$, $n=6$ is the case above.

## Checks

- `code/tdiam.c` + `code/isi.py`: all trees with $n\le21$ (nauty gentreeg, deduplicated by edge degree pairs): $T^*$ is beaten in all 136 pairs $(n,d)$. Output `results/trees_exhaustive_n_le_21.txt`.
- `code/ucheck_U.py` (run as `python3 ucheck_U.py 12 isi`): all connected unicyclic graphs with $n\le12$ (nauty geng): claim 2 holds, claims 3 and 4 fail in all 35 cases. Output `results/unicyclic_exhaustive_n_le_12.txt`.
- `code/isi_family.py`: networkx builds and exact fractions; balanced leaf splits beat $T^*$ for $d<30$, $n<d+120$, and balanced $C_n(a,b,c)$ beats $C^*_n$ for $n<400$. Output `results/explicit_families_exact.txt`.
- `code/isi_proof.py`: the symbolic table above (sympy, exact rationals), plus a second code path that builds the moved graphs in networkx and compares in fractions (1674 cases, all larger).

## Literature check

The preprint says the fixed-diameter ISI problem has not been studied and cites no earlier ISI-with-diameter paper. Searched Nov 26; found none. The known maximum-ISI results (Chen–Li–Lin 2021; Jiang–Chen–Lin, MATCH 86 (2021)) have no diameter constraint. No v2 or comment found.
