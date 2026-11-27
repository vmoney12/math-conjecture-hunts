# Mean subtree order: contraction (Conj 1.6) and edge deletion (Conj 1.4(i))

Source: Cambie–Jooken–Wagner, arXiv 2508.20593.
- **Conj 1.6:** contracting any edge of a connected graph lowers the mean subtree order $\mu$ by at least $1/3$, with equality only for paths.
- **Conj 1.4(i):** if $G$ is not a tree, some edge $e$ has $G\setminus e$ connected and $\mu(G\setminus e)<\mu(G)$.

Earlier tonight both were checked on all connected graphs with at most 9 vertices.

## Trees (Conj 1.6), exhaustive
`tcon.c` reads trees from `nauty-gentreeg` and computes $\mu$ by a linear tree DP over (count, total size). It does this for the tree and for each one-edge contraction. The comparison with $1/3$ is exact in 128-bit integers.

**Result:** no tree with at most 24 vertices fails. That is every order from 4 to 24, including all 39,299,897 trees at 24. Equality holds only on paths. Among non-paths, the tightest case is always the path with one extra leaf on its second vertex (the spider $S(1,1,n-3)$), contracting an end edge. There the drop is $1/3+\varepsilon_n$ with
- $\varepsilon_{16}=4.17\times10^{-3}$
- $\varepsilon_{20}=2.75\times10^{-3}$
- $\varepsilon_{24}=1.96\times10^{-3}$

so $\varepsilon_n$ shrinks to 0 but stays positive.

## Graphs built from cliques (both conjectures)
`ccon.py` uses the blow-up subtree counter from mean-subtree-edge-addition. A contraction inside a twin class shrinks the class. A contraction across classes merges one vertex from each side.

Lollipops and barbells with cliques of size 3 to 10 and paths of 1 to 12 vertices, in families.txt:
- **Conj 1.6:** the smallest drop is 0.3458 (triangle plus a 12-vertex path). It tends to $1/3$ from above as the path grows.
- **Conj 1.4(i):** every graph has a non-bridge edge whose deletion lowers $\mu$.
