# An 8,556-vertex cubic graph with no cycle of length 4, 8, 16, 32 or 64

Nov 25, 2026. The first version (afternoon) had 9,300 vertices; this one (evening) has 8,556.

## The problem

$f(k)$ is the smallest number of vertices of a cubic graph that has no cycle of length $2^m$ for any $2 \le m \le k$. It comes from the Erdős–Gyárfás conjecture (Erdős problem #64), which says every graph with minimum degree 3 has a cycle whose length is a power of 2.

Published upper bounds on $f(6)$:

- **Garcia, arXiv 2609.04686 (Sept 2026), Theorem 5.1:** $f(6) \le 32{,}640$. This is $15 \cdot n_3(17)$, using $n_3(17) = 2176$.
- **Henry, Zenodo record 23886386 (Nov 3, 2026):** $f(k) \le 15\,n_3(2^{k-2}) - 8$.
  - For $f(6)$ the record states $f(6) \le 10{,}522$. That number rests on a "reported" 702-vertex girth-16 graph, which the record says it did not rebuild.
  - With the published 936-vertex girth-16 graph (arXiv 2511.07247), the same theorem gives $14{,}032$.

**New:** $f(6) \le 8{,}556$. The steps were 9,300, then 9,108, 8,932 and 8,556, each checked the same way.

## The construction (9,300 vertices, all large gadgets)

1. **The base graph.** Take the sextet graph $S(31)$ of Biggs and Hoare. It has 620 vertices and girth 15, and is the smallest known girth-15 cubic graph. `sextet.py` builds it:
   - **Vertices:** the 620 subgroups isomorphic to $S_4$ in one conjugacy class of $\mathrm{PSL}(2,31)$.
   - **Edges:** two vertices are adjacent when the subgroups share a dihedral subgroup of order 8.
   - **Check:** the script confirms it is cubic with girth 15.
2. **The gadget.** Replace every vertex by Garcia's 15-vertex gadget $H_{15}$, which has three attachment vertices $z, u_A, u_B$.
   - Its internal cycles have lengths $\{3,5,6,7,9,\dots,15\}$.
   - Simple paths between $z$ and $u_A$ or $u_B$ have lengths $[3,14]$.
   - Simple paths between $u_A$ and $u_B$ have lengths $[5,14]$.
3. **The orientation.** At each base vertex, choose which base edge goes to $z$. A base cycle of length $\ell$ that enters or leaves through $z$ at $a$ of its vertices expands to every length in $[6\ell - 2a,\ 15\ell]$. So 64 is avoided exactly when $a \le 3\ell - 33$:
   - at most 12 such visits on each 15-cycle;
   - at most 15 such visits on each 16-cycle;
   - nothing to check for 17-cycles and longer.
4. **Solving.** $S(31)$ has 1,984 cycles of length 15 and 4,185 of length 16. A SAT solver (CaDiCaL) finds a valid orientation in 0.2 s. The orientation is in `g_S31.txt.orient`: one number per vertex, the index of the base edge attached to $z$.

## The improvement to 8,556: mixing in a 7-vertex gadget

**The small gadget.** $H_7$ is the 7-vertex graph with graph6 code `FCZTO`; its vertex 1 is the special attachment.

- Its internal cycles have lengths $\{3,5,6,7\}$.
- Its shortest paths are 2 from the special attachment to either other attachment.
- The shortest path between the other two attachments is 3.

**The condition.** Give each base vertex either $H_{15}$ or $H_7$, and say which base edge goes to its special attachment ($z$ for $H_{15}$). A base cycle $C$ of length $\ell$ crosses each of its gadgets on an internal path. Its shortest expansion is

$$\ell + \sum_{v \in C} c(v), \qquad c(v) = \begin{cases} 3 \text{ (special used) or } 5 \text{ (not used)} & \text{for } H_{15}, \\ 2 \text{ (special used) or } 3 \text{ (not used)} & \text{for } H_7. \end{cases}$$

Every base cycle needs this to be at least 65. Since $c(v) \ge 2$, cycles with $\ell \ge 22$ pass automatically. That leaves the 100,037 base cycles of length 15 to 21 to check.

**The search.**

- **The symmetry:** an element of order 31 in $\mathrm{PSL}(2,31)$ acts on $S(31)$ by conjugation and fixes no vertex (`symperm.py`, output `perm31.txt`). It splits the 620 vertices into 20 orbits of 31.
- **The smaller problem:** requiring the same choice on each orbit leaves 20 variables and 3,032 classes of cycles.
- **The optimum:** CP-SAT (`symmix.py`) proved the optimum among symmetric choices. It uses 527 copies of $H_{15}$ and 93 of $H_7$, and $527 \cdot 15 + 93 \cdot 7 = 8{,}556$.
- **The certificate:** `f6_8556_choice.txt`, with one number per base vertex.
  - 0, 1 or 2 means $H_{15}$, with $z$ on that base edge.
  - 3, 4 or 5 means $H_7$, with its special attachment on base edge (value − 3).
  - The expanded graph is in `f6_8556.adj.gz`.

**Without the symmetry.** A search over all 620 vertices (`pack.py`, joint mode) reached 8,916 in 15 minutes and stalled there. A search with only an order-5 symmetry was still running when this was written.

## Independent check

`verify2.py` shares no code with the search. It builds the full graph from the base graph and the choice file, then checks:

- the graph is cubic, simple and connected;
- the internal cycle lengths of both gadgets, by brute force;
- for each edge between gadgets, the shortest cycle through it has length at least 65. It finds this with one breadth-first search per edge, with that edge removed.

Every cycle either stays inside one gadget or uses an edge between gadgets. So the only cycles of length at most 64 are gadget cycles, and none of those has length 4, 8, 16, 32 or 64.

**Output:** "expanded graph: 8556 vertices, cubic, simple, connected; H15 x527, H7 x93; shortest cycle through an inter-gadget edge: 65".

**Rerun the check** (about 6 s):

```
python3 verify2.py g_S31.txt f6_8556_choice.txt
```

`verify.py g_S31.txt g_S31.txt.orient` checks the 9,300 version.

**Rerun the search** (about 3 minutes on 4 cores):

```
gcc -O2 -o cyc cyc.c && ./cyc 15 21 c21.txt < g_S31.txt
cp g_S31.txt s31.txt && python3 symmix.py perm31.txt 600 4
```

## What else was tried

**Other gadgets.** A 3-terminal gadget has exactly three vertices of degree 2 and all others of degree 3, so its order is odd. Up to 21 vertices, the only ones with no internal cycle of length 4, 8 or 16 are:

- a single vertex and the triangle;
- two on 7 vertices: $H_7$, and one whose three shortest attachment paths are all 2;
- $H_{15}$ on 15 vertices.

There are none on 9, 11, 13, 17, 19 or 21 vertices. The 21-vertex case alone has 18,580,327 graphs, and none qualifies.

**Other base graphs.**

- **The weighted-girth view:** an $H_{15}$-only construction on a base with a perfect matching amounts to weighted girth at least 33, with matching edges weighing 1 and the rest 3. A Moore-type count gives $n \ge 328$ for such a base.
- **Coset graphs:** I searched coset graphs of $\mathrm{PSL}(2,q)$ and $\mathrm{PGL}(2,q)$ with cyclic stabilizers, for $q$ from 7 to 31, and found none with that property.
- **Girth-13 and girth-14 coset graphs:** those on 272, 506 and 544 vertices admit no valid orientation (by CP-SAT or LP).

**The 812-vertex AGL(1,29) instance Garcia left open.** It is LP-infeasible, so no orientation exists. The-omega-institute/trureturing PR #14876 settled this on Oct 9, 2026, so it is not new.

**A girth-15 cubic Cayley graph of $\mathrm{PGL}(2,11)$.** It has 1,320 vertices on three involutions (`psl.cpp`) and gives $19{,}800$, which is superseded.

**$f(5)$ on the Tutte–Coxeter graph.** Mixing in $H_7$ there reproduces Henry's $f(5) \le 370$ exactly.

**A correction.** The 9,300 version of this note said a 30-minute CP-SAT mixing run "found no mix below 9,300". In fact that run found no solution at all within its time limit, which says nothing about whether one exists. The runs above, with better formulations, found 8,556.

## Prior-work check (Nov 25, 2026)

- **Read:**
  - Garcia's paper;
  - Henry's Zenodo abstract (its PDF could not be read);
  - arXiv 2610.26403 and 2609.28594;
  - the trureturing issues #14828 and #14838 and PR #14876;
  - thatnealpatel/proofs issue #78;
  - formal-conjectures issue #7281.
- **Found:** no bound on $f(6)$ below $10{,}522$, and no use of girth-15 bases or $S(31)$.

This is computer-checked, not checked in Lean. Nothing has been posted or submitted anywhere.
