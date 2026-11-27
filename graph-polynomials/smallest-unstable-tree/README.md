# The smallest non-stable tree has 28 vertices

## Background

J. I. Brown and B. Cameron, *On the stability of independence polynomials*, Electron. J. Combin. 25(1) (2018) #P1.46.

The independence polynomial of a graph $G$ is
$$i(G,x)=\sum_k i_k x^k,$$
where $i_k$ counts the independent $k$-sets. $G$ is **stable** when every root of $i(G,x)$ has real part at most $0$.

What the paper says about trees:
- Section 3 and Section 4: every tree on at most 20 vertices is stable (by computation).
- Section 4: non-stable trees exist, but only "for sufficiently large $n$"; no size is given.
- Section 5, **Problem 4**: "Characterize when a tree is stable."

Problem 4 is a request for a characterization, not a conjecture. The result below does not answer it; it pins down where stability first fails.

## Result

**The tree $T_n$.** Take a centre vertex with $n$ children, and give each child two leaves. $T_n$ has $3n+1$ vertices, and
$$i(T_n,x)=(1+3x+x^2)^n+x(1+x)^{2n}.$$
- The first term counts sets that avoid the centre. Each child's branch, a path on three vertices with the child in the middle, contributes $1+3x+x^2$.
- The second term counts sets containing the centre. All $n$ children are then excluded and the $2n$ leaves are free.

**$T_9$ is not stable.** It has 28 vertices, and
$$i(T_9,x)=1+28x+351x^2+2637x^3+13326x^4+48042x^5+127722x^6+255300x^7+388107x^8+451863x^9$$
$$+404903x^{10}+280494x^{11}+150978x^{12}+63546x^{13}+21078x^{14}+5544x^{15}+1149x^{16}+180x^{17}+19x^{18}+x^{19}.$$
- Exactly two roots have positive real part, at about $0.19704\pm3.64576i$.
- The count is exact (Routh array over $\mathbb Q$). The Hurwitz minors confirm it independently.

**Every tree on at most 27 vertices is stable.** So the smallest non-stable tree has exactly 28 vertices.

**There are exactly two non-stable trees on 28 vertices.** The full scan of all 2,023,443,032 trees on 28 vertices flags only $T_9$ and one other tree, $T'$:
- $T'$ has a centre with 8 children. Seven of the children carry two leaves each.
- The eighth child carries one leaf and a path of length 2, whose end vertex carries two leaves.
- Its edges, as numbered in `verify.py`, are
$$01,12,23,24,15,56,57,18,89,8\,10,1\,11,11\,12,11\,13,1\,14,14\,15,14\,16,1\,17,17\,18,17\,19,1\,20,20\,21,20\,22,0\,23,23\,24,24\,25,24\,26,0\,27.$$
- Its polynomial is
$$i(T',x)=1+28x+351x^2+2630x^3+13214x^4+47230x^5+124215x^6+245304x^7+368381x^8+424282x^9$$
$$+377322x^{10}+260768x^{11}+140982x^{12}+60039x^{13}+20266x^{14}+5432x^{15}+1142x^{16}+180x^{17}+19x^{18}+x^{19}.$$
- It has exactly two roots with positive real part, at about $0.06194\pm3.45048i$ (exact Routh count, confirmed by the Hurwitz minors).

In other words, $T'$ is $T_9$ with one of its nine cherries moved two steps further from the centre, with a leaf added to keep the order at 28.

**The family.** $T_n$ is stable for $n\le 8$ and not stable for $9\le n\le 40$ (exact Routh counts). So there is a non-stable tree on $3n+1$ vertices for every $9\le n\le40$.

**Trees of depth 2.** These are the trees $T(c_1,\dots,c_k)$: a centre with $k$ children, where child $j$ has $c_j$ leaves. Their polynomial is
$$\prod_j\big((1+x)^{c_j}+x\big)+x(1+x)^{\sum c_j}.$$
Scanning all of them on 21 to 30 vertices:
- none on 21 to 27 vertices is non-stable;
- on 28 vertices, $T_9$ is the only one;
- on 29 vertices there are two, $T(3,2,2,2,2,2,2,2,2)$ and $T(3,3,3,3,3,3,3)$;
- on 30 vertices there are none.

## How it was checked

1. `verify.py` is pure Python with exact rationals and no libraries. Run it with `python3 -I verify.py`; it ends with `ALL CHECKS PASSED`. Saved output is in `verify_output.txt`. It:
   - builds $T_9$ from its edge list, checks it is a tree, and computes $i(T_9,x)$ by a tree recursion;
   - checks the result against the closed form;
   - counts right half-plane roots exactly with the Routh array, and cross-checks with the Hurwitz minors;
   - checks controls: $T_8$ and the star $K_{1,27}$ are stable;
   - gives the exact counts for $T_n$, $n\le 40$;
   - does the same exact checks for the second tree $T'$.
2. `treestab.c` runs over every tree from nauty's `gentreeg`. For each tree it:
   - computes $i(T,x)$ by the tree recursion;
   - runs the Routh array in long-double arithmetic;
   - flags any tree with a sign change, and any tree whose pivot is tiny relative to its row (where rounding could matter).

   No tree on 21 to 27 vertices was flagged. The tree totals match OEIS A000055 for every order:

   | vertices | trees | flagged |
   |---|---|---|
   | 21 | 2,144,505 | 0 |
   | 22 | 5,623,756 | 0 |
   | 23 | 14,828,074 | 0 |
   | 24 | 39,299,897 | 0 |
   | 25 | 104,636,890 | 0 |
   | 26 | 279,793,450 | 0 |
   | 27 | 751,065,460 | 0 |
   | 28 | 2,023,443,032 | 2 ($T_9$ and $T'$) |

   Both flagged trees at 28 vertices were rechecked exactly in `verify.py`.
3. As a check on the floating-point test, 2,443 trees sampled evenly from one part of the 27-vertex run were rechecked with the exact Routh array. All were stable.

The scan from 21 to 28 vertices is a floating-point test with a guard, not an exact proof for each tree. Every flagged or sampled case was rechecked exactly.

## Status before this work

- Brown and Cameron show that non-stable trees exist for large $n$ but give no size.
- We found no later paper that gives a smallest non-stable tree. We checked Chen–Ning–Tu (arXiv:2505.24381) and Bautista-Ramos–Guillén-Galván–Gómez-Salgado (arXiv:2603.14204).
- One related paper, arXiv:2611.26962 on well-covered Ferrers graphs, could not be read (rate limited).

Lean is not installed here, so there is no formal proof. Nothing has been posted anywhere.
