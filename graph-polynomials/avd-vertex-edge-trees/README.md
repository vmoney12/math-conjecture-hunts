# Beaton–Brown Conj 5.2 on trees

**Source:** arXiv 2008.06531, Conjecture 5.2: for a nonempty graph $G$ there are a vertex $v$ and an edge $e$ with $\operatorname{avd}(G-v)<\operatorname{avd}(G)<\operatorname{avd}(G-e)$. Here avd is the average size of a dominating set, and it is additive over components.

**Status Nov 26:** held. Every tree with at most 25 vertices satisfies both inequalities. That includes all 104,636,890 trees at 25. The paper checked graphs up to 7 vertices, and an earlier run tonight checked all graphs up to 10.

**Method:** `tdom.c` runs a three-state tree DP: in the set, dominated by a child, or waiting for the parent. Each state carries a pair (number of sets, total size). It computes avd of the tree, of every $T-v$ (summed over components) and of every $T-e$. All comparisons use exact 128-bit fractions. `chk.py` matches it against brute force on all 7-vertex trees.

**Margins:** both inequalities have wide margins, about 0.5 for the vertex side and 0.33 for the edge side at 7 vertices.
