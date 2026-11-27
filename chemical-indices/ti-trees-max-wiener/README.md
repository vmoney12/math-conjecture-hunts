# Transmission irregular trees with maximum Wiener index (Damnjanović–Xu–Xu, Problem 5.1): the cases n = 30 and n = 32 solved

Nov 26 2026, about 6:55 AM ET; n = 32 added at about 9:53 AM ET. Not posted anywhere.

## The problem

I. Damnjanović, A. Xu, K. Xu, *On the transmission irregular trees with the maximum Wiener index*, arXiv 2512.13585 (Dec 2025).

A graph is transmission irregular (TI) when all its vertex transmissions $\mathrm{Tr}(v)=\sum_u d(u,v)$ are distinct. The paper determines the unique TI tree of maximum Wiener index for every odd $n\ge7$ (Theorem 3.1) and for every even $n\ge14$ except the even $n\ge30$ with

- (1) $4n-7$ a perfect square, or
- (2) $4n-15$ and $4n-7$ not squares and $8n-15$ a square.

Problem 5.1 asks for the maximum TI trees in these remaining cases. The paper gives no candidate for them.

The open orders begin $30$ (case 2: $8\cdot30-15=225=15^2$), $32$ (case 1: $4\cdot32-7=121$), $38$ (case 2: $289$), $44$ (case 1: $169$).

## Result: n = 30

**The unique TI tree of order 30 with maximum Wiener index is $C_{26}(7,2;12,2)$, with $W=3879$.** It is the path $v_1\cdots v_{26}$ with a pendant path of 2 vertices at $v_7$ and another at $v_{12}$.

- Its 30 transmissions are all distinct: 187, 189, 191, 193, 197, 199, 205, 207, 213, 215, 217, 227, 229, 241, 243, 245, 253, 259, 265, 277, 281, 287, 297, 311, 319, 337, 343, 365, 369, 397.
- This shape (two pendant paths of length 2 on $P_{n-4}$) is not among the paper's answers for other even $n$, which use $P_{n-3}$ with a pendant path of 2 and a leaf, or a starlike tree.

**How it was found.** All 14,830,871,802 trees of order 30 (nauty `gentreeg -p`, split into 8 parts) were passed to `ti.c`, which computes $W$ and all transmissions of each tree by a linear-time tree recursion and keeps the TI trees of largest $W$. The part totals add to 14,830,871,802, which is the number of unlabelled trees on 30 vertices. Seven parts top out below 3879 (best 3871); part 1 has exactly one TI tree with $W=3879$. Run time about 23 minutes on 4 cores.

**Checks.**

- The same program, run exhaustively for every $7\le n\le24$, reproduces the paper's answer in every case: the same maximum $W$, attained by exactly one TI tree, and no TI tree at $n=8,10,12$ (`results/paper_check_n7_24.txt`).
- The winner's $W$ and the TI property were recomputed in networkx from all-pairs distances, and it was confirmed isomorphic to $C_{26}(7,2;12,2)$ built directly.
- An earlier separate run over trees of order 30 with diameter 23, 24 or 25 found the same tree and value.
- What is not double-checked: the claim that no other tree reaches 3879 rests on one program (`ti.c`) over the full enumeration.

## Result: n = 32

$n=32$ is open in the paper by case (1): $4\cdot32-7=121=11^2$.

**The unique TI tree of order 32 with maximum Wiener index has $W=4636$.** It is the path $v_1\cdots v_{28}$ with a leaf at $v_{11}$, a pendant path of 2 vertices at $v_{14}$ and a leaf at $v_{18}$ (4 vertices off a $P_{28}$ spine, three branch points).

- Its 32 transmissions are all distinct: 208, 210, 212, 214, 218, 220, 226, 228, 236, 238, 240, 252, 254, 256, 258, 266, 268, 270, 286, 288, 306, 308, 328, 330, 352, 354, 378, 380, 406, 408, 436, 438.
- Like the $n=30$ answer, it is not of the shape the paper uses for the even orders it settles ($P_{n-3}$ with a pendant path of 2 and a leaf, or a starlike tree).

**How it was found.** All trees of order 32 (nauty `gentreeg -p`, 16 parts, `code/run32.sh`) were passed to `ti.c`, 6:50 to 9:51 AM ET on 4 cores. The part totals add to 109,972,410,221, which is the number of unlabelled trees on 32 vertices (rechecked from Otter's formula). Fifteen parts top out below 4636 (next best 4618, then 4595 and 4594); part 14 has exactly one TI tree with $W=4636$ (`results/n32_exhaustive_parts.txt`).

**Checks.** The winner's $W$ and TI property were recomputed in networkx from all-pairs distances, and it was confirmed isomorphic to the tree built directly from the description above. It is also the tree the earlier large-diameter search (diameters 25–30) had found. As for $n=30$, uniqueness and maximality rest on one program over the full enumeration, the same program that reproduces the paper for $7\le n\le24$.

## Next open orders (candidates only)

Best TI trees among trees of large diameter (exhaustive within each diameter listed):

- $n=38$: $W=8051$, the starlike tree $S(17,16,4)$ (spine $P_{34}$, pendant path of 4 at $v_{17}$); searched diameters 31–36.
- $n=44$: $W=12553$, the starlike tree $S(20,19,3,1)$ (spine $P_{40}$, pendant paths of 3 and 1 at $v_{20}$); searched diameters 38–42.

A full search at $n=38$ (47,436,313,524,262 trees, about 430 times the $n=32$ run, so over 1,000 hours at that rate) is out of reach for this program. The simple diameter bound in `code/bound.py` (proved: the edges whose smaller side has at least $j$ vertices form a subtree, which has at most $\max(d-2,\,n-3j+2)$ edges) is too weak to cut the search down.

## Files

- `code/ti.c`: reads `gentreeg -p` parent arrays, prints the tree count, the largest $W$ among TI trees, and every TI tree attaining it.
- `code/describe.py`: describes a tree by its longest path and what hangs off it, and rechecks $W$ and TI in networkx.
- `code/paper_check.py`: the comparison with the paper for $7\le n\le24$.
- `code/bound.py`, `code/run30.sh`, `code/run32.sh`.
- `results/n30_exhaustive_parts.txt`, `results/n32_exhaustive_parts.txt`, `results/paper_check_n7_24.txt`, `results/large_diameter_searches.txt`, `results/best_trees_described.txt`.
