# Mostar index inverse problem (Alizadeh, Bašić, Damnjanović, Došlić, Pisanski, Stevanović, Xu): Problem 9 answered, Problem 6 solved, regular-graph parity claim proved

Nov 26 2026, about 6:15 AM ET. Not posted anywhere.

## The paper

Y. Alizadeh, N. Bašić, I. Damnjanović, T. Došlić, T. Pisanski, D. Stevanović, K. Xu, *Solving the Mostar index inverse problem*, J. Math. Chem. 62 (2024) 1079–1093, arXiv 2312.13083 (v1 only, Dec 20 2023).

$\mathrm{Mo}(G)=\sum_{uv\in E}|n_u-n_v|$, where $n_u$ is the number of vertices closer to $u$ than to $v$. A chemical graph is a connected graph with maximum degree at most 4. The paper proves that $p\ge0$ is a Mostar index iff $p\ne1$, that every $p\notin\{1,3,5\}$ is the Mostar index of a chemical graph, and that $3$ is too (Fig. 1, 9 vertices).

Open items addressed here:

- **Problem 9:** "Is p = 5 the only nonnegative integer greater than one not realizable by chemical graphs?" Section 6.3 adds: "Our empirical results suggest that any graph realizing 5 by its Mostar index has the maximum degree 5", and calls a chemical graph with $\mathrm{Mo}=5$ unlikely. Section 4 lists as unproved: "The graphs with Mo(G) = 5 have the min degree 3 and the max degree 5."
- **Problem 6:** "Which nonnegative integers are Mostar indices of bipartite graphs?"
- **Section 4, unproved claim:** "The Mostar index of regular graphs is even."

Literature check (Nov 26): Alex–Gutman (Trans. Comb. 14 (2025) 65–77) treat bicyclic molecular graphs only (5 is not attained there); Alex–Das (Symmetry 17 (2025) 291) treat c-cyclic graphs; Došlić's parity note (MATCH 96 (2026) 865–872, received Dec 8 2025) proves that $\mathrm{Mo}$ of a tree is even and invites other classes. None of them answers the three items above.

## 1. Problem 9: answer no. Chemical graphs realize every nonnegative integer except 1

The 11-vertex graph with graph6 code `JCOfBaKFAT?` has $\mathrm{Mo}=5$ and maximum degree 4.

- 19 edges: 0-3, 0-6, 0-8, 1-4, 1-6, 1-7, 1-10, 2-5, 2-6, 2-7, 3-7, 3-9, 4-8, 4-9, 4-10, 5-8, 5-9, 6-10, 8-10.
- Degrees $3^6\,4^5$; 2-connected; not planar; 3 triangles.
- Transmissions: six vertices have 17, five have 18. Exactly five edges join the two classes (0-3, 1-7, 2-6, 4-9, 5-8), each with $|n_u-n_v|=1$; every other edge has $n_u=n_v$.

So 5 is realized by a chemical graph, and with the paper's results the chemical graphs attain exactly the integers $\ne 1$. The empirical claims that graphs with $\mathrm{Mo}=5$ have maximum degree 5 are false.

Recount: all 900,969,091 2-connected graphs on 11 vertices (by Lemma 6 of the paper, $\mathrm{Mo}\in\{1,3,5\}$ forces 2-connectivity) give exactly 10 with $\mathrm{Mo}=5$ and 2 with $\mathrm{Mo}=3$, the paper's own counts (Table 2). So this graph is one of the paper's ten; the other nine have degrees $5\,4^9\,3$, which is presumably where the maximum-degree-5 reading came from. Chemical 2-connected graphs with $\mathrm{Mo}=5$: 1 on 11 vertices, none on 12, 2 on 13 (`L?ABEagX?sB_Sa`, `L?ABCfGU@gD_BH`); every chemical $\mathrm{Mo}\in\{3,5\}$ graph found has degrees in $\{3,4\}$ and a triangle. `results/all_2connected_n11_Mo5.txt`, `results/chemical_2connected_n9_13_Mo3_Mo5.txt`.

## 2. Problem 6: bipartite graphs realize every nonnegative integer except 1, 3, 5 and 13

**Lemma (parity and a lower bound).** Let $G$ be connected and bipartite with $n$ vertices and $m$ edges. For each edge $uv$ and each vertex $w$, $d(u,w)$ and $d(v,w)$ have different parities, so no vertex is equidistant and $n_u+n_v=n$. Hence $|n_u-n_v|\equiv n\pmod 2$ for every edge, so
$$\mathrm{Mo}(G)\equiv mn\pmod 2,$$
and if $\mathrm{Mo}(G)$ is odd then $n$ and $m$ are odd, every edge contributes at least 1, and $\mathrm{Mo}(G)\ge m\ge n-1$.

**Small odd values.** If $\mathrm{Mo}(G)=p\le13$ is odd, then $n\le13$ and $m\le13$ are odd. All 8,975 connected bipartite graphs with $n$ odd, $n\le13$ and $n-1\le m\le13$ were checked (nauty `geng -cb`, networkx): the odd values attained are only 7, 9 and 11. So 1, 3, 5 and 13 are not Mostar indices of bipartite graphs. The C code over all connected bipartite graphs with $5\le n\le13$ (2,485,118 graphs) agrees.

**Even values.** All even $p\ge0$ are Mostar indices of trees (Theorem 11 of the paper).

**Odd values $\ge 21$: a family.** For odd $n\ge7$, $0\le\ell\le\frac{n-3}{2}$ and $0\le h\le\ell$, let $G(n;\ell,h)$ be the 4-cycle $a\,b\,d\,c$ with a path $a\,v_1\cdots v_\ell$ hung at $a$, one leaf $x$ attached at $v_h$ ($v_0=a$), and $n-5-\ell$ further leaves attached at $a$. It is bipartite and unicyclic on $n$ vertices. Each cycle edge contributes $n-4$ (all tree vertices hang at $a$). A tree edge whose side away from the cycle has $s$ vertices contributes $n-2s$, and here $s\le\ell+1\le\frac{n-1}{2}$. Summing,
$$\mathrm{Mo}(G(n;\ell,h))=n^2-2n-8-\ell(\ell-1)-2h .$$
For fixed $\ell$ this runs over the odd numbers from $N-\ell(\ell+1)$ to $N-\ell(\ell-1)$, $N=n^2-2n-8$, and consecutive $\ell$ abut, so $G(n;\cdot,\cdot)$ attains every odd number in
$$\Big[\tfrac{3n^2-4n-35}{4},\ n^2-2n-8\Big].$$
For $n\ge17$ the next interval starts no later than two past the end of this one ($\tfrac{3(n+2)^2-4(n+2)-35}{4}\le n^2-2n-6\iff n^2-16n+7\ge0$), so every odd $p\ge191$ is attained, and $n=7,9,11,13,15$ give $21..27$, $43..55$, $71..91$, $105..135$, $145..187$.

**The rest.** The 31 odd values in $[7,189]$ not covered above (7, 9, 11, 15, 17, 19, 29–41, 57–69, 93–103, 137–143, 189) each have an explicit witness on at most 13 vertices, listed in `results/bipartite_witnesses.txt` and rechecked with networkx.

So a nonnegative integer is the Mostar index of a connected bipartite graph iff it is not 1, 3, 5 or 13.

## 3. Regular graphs (and more) have even Mostar index (tally row 31 proved the regular case on Nov 25; this is the sharper form)

For an edge $uv$, each vertex $w$ has $d(v,w)-d(u,w)\in\{-1,0,1\}$, equal to $+1$ exactly when $w$ is closer to $u$. Summing over $w$ gives $n_u-n_v=\mathrm{Tr}(v)-\mathrm{Tr}(u)$, where $\mathrm{Tr}$ is the transmission. Hence
$$\mathrm{Mo}(G)=\sum_{uv\in E}|\mathrm{Tr}(u)-\mathrm{Tr}(v)|\equiv\sum_{uv\in E}\big(\mathrm{Tr}(u)+\mathrm{Tr}(v)\big)=\sum_{v}\deg(v)\,\mathrm{Tr}(v)\equiv\sum_{\deg v\ \mathrm{odd}}\mathrm{Tr}(v)\pmod 2 .$$
If all degrees are even the right side is 0; if all degrees are odd it is $\sum_v\mathrm{Tr}(v)=2W(G)$. So every graph whose degrees all have the same parity, in particular every regular graph, has even Mostar index. (This also gives Došlić's tree result and the bipartite parity above.)

Checked: the identity on all 12,112 connected graphs with $n\le8$; $\mathrm{Mo}$ even on every connected $k$-regular graph for $(k,n)$ = (3, 10–16), (4, 9–12), (5, 10 and 12), (6, 11–12), (7, 12).

## Files

- `code/mo.c`: reads graph6, computes $\mathrm{Mo}$ both from transmissions and from the $n_u,n_v$ counts (they must agree), prints graphs with small odd $\mathrm{Mo}$ and a histogram.
- `code/verify.py`: networkx second code path; `family` checks the formula for every $G(n;\ell,h)$ with $7\le n\le41$; `small` runs the bipartite search for odd values $\le13$.
- `code/witnesses.py`, `code/parity_check.py`.
- `results/`: `bipartite_exhaustive_n5_13.txt`, `bipartite_small_odd_values.txt`, `bipartite_witnesses.txt`, `family_check_n7_41.txt`, `parity_check.txt`.
