# Odd Mostar indices realized by infinitely many graphs (Alizadeh et al. 2024, Problem 1): solved, every odd p ≥ 3

Nov 26 2026, about 7:10 AM ET (p ≥ 7), 7:45 AM ET (p = 5) and 8:00 AM ET (p = 3). Not posted anywhere.

## The problem

Y. Alizadeh, N. Bašić, I. Damnjanović, T. Došlić, T. Pisanski, D. Stevanović, K. Xu, *Solving the Mostar index inverse problem*, J. Math. Chem. 62 (2024) 1079–1093, arXiv 2312.13083, Section 5.

An integer $p$ is *infinitely realizable* if infinitely many graphs have $\mathrm{Mo}(G)=p$. The paper proves this for $p=0$ (cycles) and for every even $p$ (Prop. 9, a cyclic "level" construction), and writes: "At the present, we do not have an analogous result for odd integers. Moreover, we do not know of a single odd nonnegative integer which is infinitely realizable."

> **Problem 1.** "Are there any odd integers greater than one infinitely realizable by the Mostar index? Are all of them infinitely realizable? If not all, which ones are?"

Literature check (Nov 26, web search for the paper's citing work and the phrase "infinitely realizable"): the follow-ups (Alex–Gutman 2025, bicyclic; Alex–Das, Symmetry 17 (2025) 291, $c$-cyclic; Alex–Indulal–Mulloor 2026, tricyclic; Došlić 2026, parity of trees) do not settle it, and Alex–Das still list Problem 1 as open.

## Result

**Theorem 1.** Every odd integer $p\ge7$ is the Mostar index of infinitely many graphs. For each such $p$ there is one for every order $n=3m$ with $m$ odd and $m\ge m_0(p)$, and all of them are chemical graphs (maximum degree 4).

**Theorem 2.** $5$ is the Mostar index of infinitely many graphs: there is one on $n=8t+6$ vertices for every $t\ge1$ (14, 22, 30, …), and all of them are chemical graphs (see "The index-5 family" below).

**Theorem 3.** $3$ is the Mostar index of infinitely many graphs: there is one on $n=10t+7$ vertices for every $t\ge3$ (37, 47, 57, …), with $20t+15$ edges and maximum degree 5 (see "The index-3 family" below).

So Problem 1 is answered in full: every odd integer greater than one is infinitely realizable ($p=1$ is not a Mostar index at all). With the paper's even case, every nonnegative integer other than 1 is the Mostar index of infinitely many graphs. For 3 and 5 the paper's Problem 3 (the largest order of a graph with a given finitely realizable index) therefore does not arise.

## The graphs

Fix $L\equiv2\pmod 4$, $L\ge6$, and put $m=L/2$ (odd, $m\ge3$). Take vertex sets ("levels") $V_0,\dots,V_{L-1}$ around a cycle and join every vertex of $V_h$ to every vertex of $V_{h+1}$ (indices mod $L$). Each level is $K_1$, $K_2$ or $2K_1$ (two non-adjacent vertices).

- **Base:** $K_2$ on even levels, $K_1$ on odd levels.
- **Change 1:** level $0$ becomes $K_1$ and level $L-1$ becomes $K_2$ (one vertex moved one step).
- **Change 2:** for $k\ge0$, levels $2,4,\dots,2k$ become $2K_1$ (needs $2k\le m-3$).
- **Change 3 (only for $p\equiv3\pmod 4$):** level $L-2$ becomes $2K_1$.

With changes 1 and 2 only, $\mathrm{Mo}=9+4k$; with all three, $\mathrm{Mo}=7+4k$. The order is $n=3m$ in every case. The smallest one, $p=7$, $L=6$, is the 9-vertex graph `HjKGSMF`.

## Proof

**Distances.** For $x\in V_h$, $y\in V_{h'}$ with $h\ne h'$, $d(x,y)=D(h,h')=\min(|h-h'|,L-|h-h'|)$, since each edge changes the level by at most one and walking level to level achieves it. Two vertices in the same level are at distance 1 if adjacent and 2 otherwise (common neighbour in the next level).

**Transmissions.** If level $h$ has $w_h$ vertices and induces an $r_h$-regular graph, every $x\in V_h$ has
$$\mathrm{Tr}(x)=T_h:=\sum_{h'}w_{h'}D(h,h')+s_h,\qquad s_h=2(w_h-1)-r_h$$
($s=0$ for $K_1$, $1$ for $K_2$, $2$ for $2K_1$).

**Mostar index.** For any edge $xy$, $n_x-n_y=\mathrm{Tr}(y)-\mathrm{Tr}(x)$. Edges inside a level join vertices with equal $T$, so
$$\mathrm{Mo}(G)=\sum_{h}w_hw_{h+1}\,|T_h-T_{h+1}| .$$

**The base is balanced.** Let $E=\sum_{d\text{ even}}D(d)$ and $O=\sum_{d\text{ odd}}D(d)$ over $0\le d<L$. Since $L$ is even, level $h+d$ has the parity of $h+d$, so $T_{\text{even}}=2E+O+1$ and $T_{\text{odd}}=E+2O$. Now
$$E-O=\sum_{d=0}^{L-1}(-1)^dD(d)=2\sum_{d=1}^{m-1}(-1)^dd+(-1)^mm=(m-1)-m=-1$$
because $m$ is odd. So every level of the base has the same transmission $c$.

**After the changes.** Removing a vertex from level 0 and adding one to level $L-1$ changes every $T_h$ by $D(h,L-1)-D(h,0)$, which is $+1$ for $0\le h\le m-1$ and $-1$ for $m\le h\le L-1$. The changes of $s$ add $-1$ at level 0, $+1$ at level $L-1$ and $+1$ at each $2K_1$ level. So $T_h-c$ is:

| levels | $T_h-c$ |
|---|---|
| $0$ and $L-1$ | $0$ |
| $2,4,\dots,2k$ | $+2$ |
| other levels in $[1,m-1]$ | $+1$ |
| $L-2$ when change 3 is made | $0$ |
| other levels in $[m,L-2]$ | $-1$ |

The only unbalanced level pairs, with $w_hw_{h+1}|T_h-T_{h+1}|$:

- $(0,1)$: $1\cdot1\cdot1=1$.
- each $2K_1$ level $q\in\{2,\dots,2k\}$: pairs $(q-1,q)$ and $(q,q+1)$ give $1\cdot2\cdot1$ each, so $4$ per level ($q\pm1$ are odd levels with $T-c=1$).
- $(m-1,m)$: level $m-1$ is an even $K_2$ (not changed, as $2k\le m-3$) and level $m$ an odd $K_1$, so $2\cdot1\cdot2=4$.
- without change 3: $(L-2,L-1)$ gives $2\cdot2\cdot1=4$.
- with change 3: $(L-3,L-2)$ gives $1\cdot2\cdot1=2$ and $(L-2,L-1)$ gives $0$.

Total: $9+4k$, or $7+4k$ with change 3. Every odd $p\ge7$ is one of these, and every odd $m\ge2k+3$ gives a graph on $3m$ vertices, so there are infinitely many. The degrees are 2, 3 or 4. $\square$

## The index-5 family

Fix $t\ge1$, put $L=6t+3$ and $m=(L-1)/2=3t+1$ (so $m\equiv1\pmod 3$). Levels $V_0,\dots,V_{L-1}$ around a cycle, consecutive levels completely joined, as before.

- **Base:** level $h$ is $K_2$ if $3\mid h$ and $K_1$ otherwise.
- **Changes:** level $0$ becomes $K_3$; level $m-1$ (a $K_2$, since $3\mid m-1$) becomes $2K_1$; level $m$ (a $K_1$) becomes $K_2$.

The order is $4L/3+2=8t+6$. The smallest, $t=1$, is the 14-vertex graph `M~CGOKF?W?_B?Bw?_`, which is the 14-vertex example the MILP had found (isomorphic).

**Proof.** The distance and transmission formulas of the first proof hold for any such level graph. Write $T_h=\sum_j w_jD(h,j)+s_h$.

*The base is balanced.* With $w_j=1+[3\mid j]$ and $s_j=[3\mid j]$, $T_h=\sum_jD(h,j)+S(h)+[3\mid h]$ with $S(h)=\sum_{3\mid j}D(h,j)$, and $\sum_jD(h,j)$ does not depend on $h$. Since $3\mid L$, rotating by 3 and reflecting $j\mapsto-j$ preserve the multiples of 3, so $S(1)=S(-1)=S(2)$. Using $D(0,x)=\min(x,L-x)$,
$$S(1)-S(0)=\sum_{3\mid j}\big(D(0,j-1)-D(0,j)\big)=1-t+t=1,$$
the terms being $+1$ for $j=0$, $-1$ for the $t$ multiples $3,\dots,3t$ in $[1,m]$ and $+1$ for the $t$ multiples $3t+3,\dots,6t$ in $[m+1,L-1]$ (no term is 0, as $m+1=3t+2$ is not a multiple of 3). So $T_0=T_1=T_2$, and every level of the base has the same $T=c$.

*After the changes.* Levels $0$ and $m$ gain one vertex each, and $s$ goes up by 1 at levels $0$, $m-1$ and $m$. So
$$T_h-c=D(h,0)+D(h,m)+[h\in\{0,m-1,m\}].$$
For $0\le h\le m$, $D(h,0)+D(h,m)=h+(m-h)=m$; for $h=m+u$ with $1\le u\le m$, it is $(m+1-u)+u=m+1$. Hence $T_h-c-m$ is $1$ at level $0$, $0$ at levels $1,\dots,m-2$, and $1$ at levels $m-1,\dots,L-1$.

Only two level pairs have different $T$: $(0,1)$, giving $3\cdot1\cdot1=3$, and $(m-2,m-1)$, giving $1\cdot2\cdot1=2$ (level $m-2$ is a $K_1$). So $\mathrm{Mo}=5$. The degrees are 3 or 4 (the $K_3$ vertices and the vertices of level $m$ have degree 4). $\square$

## The index-3 family

Fix $t\ge3$, put $L=6t+3$ and $m=(L-1)/2=3t+1$ (so $m\equiv1\pmod 3$ and $3\mid L$). Levels $V_0,\dots,V_{L-1}$ around a cycle, consecutive levels completely joined, as before.

- **Block A**, levels $0,\dots,6$: $K_1,\ K_2,\ 2K_1,\ 2K_1,\ K_2,\ K_1,\ K_2$.
- **Block B**, levels $m,\dots,m+7$: $2K_1,\ 2K_1,\ K_2,\ K_1,\ K_2,\ 2K_1,\ 2K_1,\ K_2$.
- **Everything else** (the arcs $7,\dots,m-1$ and $m+8,\dots,L-1$): level $h$ is $K_3$ if $h\equiv1\pmod 3$ and $K_1$ otherwise.

So the cycle is made of two stretches of the balanced pattern $(K_1,K_1,K_3)$ joined by two short stretches of the balanced pattern $(K_1,K_2,2K_1,2K_1,K_2)$. The order is $12+15+2\cdot5(t-2)=10t+7$. The smallest, $t=3$, is the 37-vertex graph `dzWWoKF?W?_B?B?B_@w?F??C??G??O??K??E???W??B_??B???@???@_???W???E????K????o????W????[????B?????G????@_????F_????F`. (For $t=2$ the two arcs are empty and the graph has $\mathrm{Mo}=0$.)

**Proof.** The distance and transmission formulas of the first proof hold, with $T_h=\sum_jw_jD(h,j)+s_h$ ($w$ = size, $s=0,1,2,2$ for $K_1,K_2,2K_1,K_3$).

*A second-difference identity.* For odd $L=2m+1$ and fixed $j$, the function $h\mapsto D(h,j)$ has second difference $2$ at $h=j$, $-1$ at the two antipodal levels $h=j+m$ and $h=j+m+1$, and $0$ elsewhere. Hence, for every $h$ (indices mod $L$),
$$T_{h+1}-2T_h+T_{h-1}=E(h):=2w_h-w_{h+m}-w_{h+m+1}+s_{h+1}-2s_h+s_{h-1}.$$
$E(h)$ depends only on the five levels $h-1,h,h+1,h+m,h+m+1$.

*Generic levels.* If $h\notin\{-2,\dots,8\}\cup\{m-1,\dots,m+9\}$, all five levels lie in the arcs, where the type depends only on $h\bmod 3$. With $m\equiv1$ the antipodal levels have residues $h+1$ and $h+2$, and the three residue cases give
$E=2\cdot1-3-1+(2-0+0)=0$ ($h\equiv0$), $E=2\cdot3-1-1+(0-4+0)=0$ ($h\equiv1$), $E=2\cdot1-1-3+(0-0+2)=0$ ($h\equiv2$).

*The 22 junction levels.* For $h\in\{-2,\dots,8\}\cup\{m-1,\dots,m+9\}$ the five levels are the same types for every $t\ge3$ (each is either in a block at a fixed offset or in an arc at a fixed residue). Direct computation (table in `results/fam3_second_difference_certificate.txt`) gives $E(h)=0$ except
$$E(L-1)=+1,\quad E(0)=-1,\quad E(m+7)=-1,\quad E(m+8)=+1 .$$
For example $E(0)=2\cdot1-w_m-w_{m+1}+(s_1-2s_0+s_{-1})=2-2-2+(1-0+0)=-1$, and $E(m+8)=2\cdot1-w_7-w_8+(s_{m+9}-2s_{m+8}+s_{m+7})=2-3-1+(2-0+1)=+1$.

*The profile.* Let $\Delta_h=T_{h+1}-T_h$. Then $\Delta_h-\Delta_{h-1}=E(h)$, so $\Delta$ is a constant $c_0$ except $\Delta_{m+7}=c_0-1$ and $\Delta_{L-1}=c_0+1$. Summing around the cycle, $Lc_0=0$, so $c_0=0$. Thus $T$ is constant on levels $0,\dots,m+7$, one less on levels $m+8,\dots,L-1$, and only two level pairs are unbalanced: $(m+7,m+8)$, a $K_2$ next to a $K_1$, giving $2\cdot1\cdot1=2$, and $(L-1,0)$, two $K_1$ levels, giving $1\cdot1\cdot1=1$. So $\mathrm{Mo}=3$. The maximum degree is 5 (a $K_3$ vertex between a $K_2$ and a $K_1$ level). $\square$

**How it was found.** By the identity above, a profile with exactly two unit steps is the same as a solution of the linear equations $E(h)=\pm1$ at four given levels and $0$ elsewhere. Near the two windows these equations couple each level only with its neighbours and its two antipodal levels, so they can be solved level by level as a walk through finitely many states (`code/exact_two_step_search.py`). For index 3 the steps must sit at a $K_1$–$K_1$ pair and at a pair of sizes 1 and 2 (the products must be 1 and 2, since $\sum_h(T_{h+1}-T_h)=0$ and $\mathrm{Mo}$ is odd). Over all 89 balanced periodic bases of period 1, 3 or 5 with levels of up to 5 vertices (`results/balanced_periodic_bases_odd_L.txt`), the search with levels of up to 4 vertices finds six families (`results/exact_search_index3_levels_up_to_4.txt`), each checked to have $\mathrm{Mo}=3$ at every allowed length up to 80 periods; the one above is the first. Requiring maximum degree 4 (only 6 of the 89 bases qualify) gives none with levels of up to 5 vertices (`results/exact_search_index3_maxdeg4.txt`), so whether 3 is the Mostar index of infinitely many chemical graphs is left open. The same search finds the index-5 family above as the shortest solution on the $(K_2,K_1,K_1)$ base.

## The paper's unproved claims on graphs with index 3 and 5

Section 4 of the paper lists claims it could not prove ("Counterexamples to any, or at all, of them are welcome"). The graphs here settle three of them (`results/section4_claims_check.txt`, `code/section4_claims.py`):

- "The graphs with Mo(G) = 3 are bi-degreed, with max degree 4 and min degree 3": false. Every member of the index-3 family has degrees 3, 4 and 5 (for $t\ge3$: four of degree 3, six of degree 5); so does the 19-vertex example. The 35-vertex example on $L=17$ has degrees 4, 5, 6.
- "The graphs with Mo(G) = 5 have the min degree 3 and the max degree 5": false both ways. The index-5 family has maximum degree 4 (as does `JCOfBaKFAT?` in `mostar-inverse`), the 21-vertex example has a vertex of degree 2, and the 33-vertex example has maximum degree 6.
- "If the max degree is 5, then there is exactly one vertex of degree 5 and exactly one vertex of degree 3": false. The 24-vertex graph with $\mathrm{Mo}=5$ has maximum degree 5 with six vertices of degree 5 and ten of degree 3; the 19-vertex graph with $\mathrm{Mo}=3$ has six of degree 5 and four of degree 3.

Not settled: every graph found with index 3 or 5 contains a triangle, and none is planar, consistent with the claims "Each graph with Mostar degree 3 or 5 contains a triangle" and "Only one graph with Mo(G) = 3 is planar". In a cycle blow-up a triangle-free graph needs every level independent, and the exact search over the balanced bases with only independent levels ($K_1$, $2K_1$, …, $5K_1$, all of period 1; levels of up to 6 vertices) finds no two-step profile at all: no first change is even possible (`code/exact_two_step_search_trianglefree.py`). This is evidence for the triangle claim, not a proof.

## Checks

- Index 3: `results/fam3_networkx_check_t3_15.txt` (networkx from the definition, $t=3,\dots,15$, 13 graphs up to 157 vertices), `results/fam3_C_check_t3_50.txt` (a separate C program, `code/fam3check.c`, from the $n_u,n_v$ counts and from transmissions, $t=3,\dots,50$, 48 graphs up to 507 vertices) and `results/fam3_second_difference_certificate.txt` (the identity $T_{h+1}-2T_h+T_{h-1}=E(h)$ checked against directly computed transmissions and the four nonzero values of $E$, $t=3,\dots,40$): all have $\mathrm{Mo}=3$, $n=10t+7$, maximum degree 5, 0 failures.
- Index 5: `results/fam5_networkx_check_L9_99.txt` (networkx from the definition, $L=9,15,\dots,99$, 16 graphs), `results/fam5_C_check_L9_303.txt` (a separate C program, `code/fam5check.c`, from the $n_u,n_v$ counts and from transmissions, $L$ up to 303, 50 graphs up to 406 vertices) and `results/fam5_mo_c_check_L9_45.txt` (the `mostar-inverse` program `mo.c` on the 7 graphs up to 62 vertices): all have $\mathrm{Mo}=5$ and maximum degree 4.
- `results/allodd_check.txt`: for every odd $p$ from 7 to 61, the graphs at the four lengths $L_0,L_0+4,L_0+8,L_0+20$ ($L_0$ the smallest allowed) were built in networkx and $\mathrm{Mo}$ computed from the definition ($n_u$, $n_v$ by BFS distances): 112 graphs, all correct; graph6 codes included.
- `results/famcheck_7_201.txt`: a separate C program builds the graphs directly from the level rule and computes $\mathrm{Mo}$ both from the $n_u,n_v$ counts and from transmissions, for every odd $p$ from 7 to 201 at four lengths each (up to 315 vertices): 392 graphs, all correct both ways.
- The transmission formula for level blow-ups was checked against explicit graphs on 200 random quotients (`code/model_check.py`, 0 mismatches).
- Maximum degree 4 was confirmed on the sampled graphs.

## How it was found, and what did not work

- **Twin blow-ups of a fixed quotient (no).** Growing classes of twins inside a fixed graph keeps $\mathrm{Mo}$ fixed only if a linear "pumping" system has a solution. No connected graph with odd $\mathrm{Mo}$ on at most 10 vertices admits one (`code/oddbal.c`, `code/lp.py`; 3, 25, 540 and 11,473 candidates for $n=7,8,9,10$, all infeasible), and quotients on at most 6 vertices with other base weights gave none either.
- **Blow-ups of a growing cycle (yes).** This is the shape of the paper's even construction. An exhaustive search over cycle blow-ups with levels $K_1,K_2,2K_1,K_3,3K_1$ for $L\le11$ (`code/cyc.c`, `code/cycp.c`) showed $\mathrm{Mo}=7$ recurring at growing orders, and the pattern above was read off from it.
- **Index 5.** The sporadic examples below have transmissions taking only two values, on two arcs of the cycle, which pointed to changing the base at two opposite points. A search over two changed windows at opposite points of a balanced periodic cycle blow-up (`code/pert5.c`, results in `results/two_window_search.txt`) found index 5 with period-3 bases and odd $L$, and the family above was read off from it.
- **3 and 5 by one-window search (no).** A wider search over balanced periodic cycle blow-ups (period up to 4) with a changed window of up to 6 levels gives every odd value from 7 to 235 with $\mathrm{Mo}$ constant in $L$, but never 3 or 5 (`code/pert.c`, `code/pert2.c`, `code/pert3.c`, `results/perturbation_search_small_odd.txt`). For even $L$ a short argument (sketched, not written out) explains part of this: the far-away part of such a change contributes an even amount, at least 2 once weights move, so these families give at least 5.
- **Large graphs with index 3 and 5.** A MILP over cycle blow-ups (`code/cycmilp.py`) finds non-periodic examples at many odd lengths, far beyond the paper's search (which stopped at 11 vertices, with 3 graphs of index 3 and 10 of index 5):
  - $\mathrm{Mo}=3$ on 19, 23, 35, 35 and 39 vertices ($L=11,13,17,19,21$; none at $L=15$);
  - $\mathrm{Mo}=5$ on 14, 21, 24, 33, 35 and 41 vertices ($L=9,13,15,17,19,21$); the 14-vertex one has maximum degree 4.

  All 11 were checked from the definition in networkx and by the C program `mo.c` of the `mostar-inverse` folder (`results/mo3_mo5_cycle_blowups_up_to_41_vertices.txt`). Joint MILPs that look for one or two fixed gadgets between repeated blocks with a given index at three lengths at once (`code/jointmilp.py`, `code/joint2.py`, `code/joint3.py`) rediscover the index-7 family; their runs for 3 and 5 are in `results/joint_family_search.txt` and `results/index3_window_and_gadget_searches.txt` (none found 3; the two-window search with levels of up to 5 vertices was stopped once the exact search above found the family).

## Files

- `code/build.py`: builds a cycle blow-up from a list of level types and computes $\mathrm{Mo}$ from the definition.
- `code/allodd.py`: the level rule for each $p$ and the networkx check.
- `code/famcheck.c`: the independent C check.
- `code/cyc.c`, `code/cycp.c`, `code/cyclib.py`: the cycle blow-up search.
- `code/pert.c`, `code/pert2.c`, `code/pert3.c`: the one-window perturbation search; `code/pert5.c`: the two-window search.
- `code/fam5check.c`, `code/fam5_networkx_check.py`: the checks of the index-5 family.
- `code/fam3.py` (the index-3 level rule), `code/fam3_networkx_check.py`, `code/fam3check.c`, `code/fam3_E.py` (second-difference certificate): the index-3 family and its checks.
- `code/exact_two_step_search.py` (and `_maxdeg.py`, with a degree limit), `code/run_exact_search.sh`, `code/bases.txt`, `code/balanced_bases.py`, `code/exact_search_verify.py`: the exact search; `code/pert6.c`: the two-window search with levels of up to 5 vertices.
- `code/jointmilp.py`, `code/joint2.py`, `code/joint3.py` and their batch scripts: the gadget MILPs.
- `code/oddbal.c`, `code/lp.py`, `code/model_check.py`: the twin blow-up tests.
- `results/`: the check files above, `cycle_blowups_L6_11_odd_values.txt`, `pert_4_5.txt`, `pumping_test_n7_9.txt`, `pumping_test_n10.txt`.
