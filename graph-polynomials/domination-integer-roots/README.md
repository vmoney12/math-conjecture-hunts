# Integer domination roots below 33 vertices (search, nothing found)

Question: Alikhani–Griswold (arXiv 2608.00109, Open Problem 2) ask whether $n=33$ is the smallest order of a graph with $-4$ as a domination root, and whether $-6$ or $-8$ can occur.

Result: no graph in the classes below has $D(G,x)=0$ for any $x\in\{-3,-4,-5,-6,-7,-8\}$ ($-1$ never occurs since $D(G,-1)$ is odd).

- every graph on at most 11 vertices (full list of distinct domination polynomials, see `../domination-smallest-root/`)
- every tree on at most 26 vertices (`treedomint.c`, exact 128-bit evaluation of the tree DP)
- every connected unicyclic graph on 12 to 18 vertices, every bicyclic graph on 12 to 16, and every connected graph of cycle rank 3 or 4 on 12 to 14 vertices (`sparsedom.c`, spanning-tree DP with states for the ends of the non-tree edges; checked against brute force on all connected 8-vertex graphs). Counts per class are in `sparse-log.txt`.

So any example smaller than 33 vertices has 12 to 32 vertices and is outside these sparse classes. This is evidence only; it does not answer the question.

Tree DP: for a rooted subtree, $A$ = root in $S$, $B$ = root not in $S$ but dominated from below, $C$ = root not in $S$ and not yet dominated. With children $c$: $A=x\prod(A_c+B_c+C_c)$, $B=\prod(A_c+B_c)-\prod B_c$, $C=\prod B_c$, leaves $(x,0,1)$, and $D=A_{\text{root}}+B_{\text{root}}$.
