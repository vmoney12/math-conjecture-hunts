# A connected graph with GA(G) = ABC(G): Conjecture 1 of Raza–Bhatti–Ali is false

Nov 25, 2026 (about 7:35 PM ET). Computer search plus a two-line hand check. Nothing has been posted or submitted anywhere.

## The conjecture

Z. Raza, A. A. Bhatti, A. Ali, "More on comparison between first geometric-arithmetic index and atom-bond connectivity index", *Miskolc Math. Notes* 17 (2016), DOI 10.18514/MMN.2016.1265, arXiv 1401.7514, Section 3, Conjecture 1:

> If G is a non-trivial and connected graph, then GA(G) ≠ ABC(G).

Just before it the authors write: "Is there any graph G with the property GA(G) = ABC(G)? All our attempts to find such a graph were unsuccessful."

Here
$$GA(G)=\sum_{uv\in E}\frac{2\sqrt{d_ud_v}}{d_u+d_v},\qquad ABC(G)=\sum_{uv\in E}\sqrt{\frac{d_u+d_v-2}{d_ud_v}}.$$

## Counterexample (39 vertices, 64 edges)

Take the multigraph $H$ on seven vertices: hubs $A,B,C$ and $P_1,\dots,P_4$, with edges

- $P_1$: $A,A,B,C$; $P_2$: $A,A,B,C$; $P_3$: $A,B,B,C$; $P_4$: $A,B,C,C$;
- $AB$ five times, $AC$ five times, $BC$ six times.

So each $P_i$ has degree 4 and each hub has degree 16. Let $G=S(H)$ be its subdivision: put a new vertex in the middle of every one of the 32 edges. $G$ is a simple connected graph with 39 vertices and 64 edges, degrees $2^{32}4^4 16^3$, and two edge types: 16 edges of type $(2,4)$ and 48 of type $(2,16)$. Graph6 is in `g39.g6`; the adjacency list is in `edges39.txt`.

**Hand check.** Every edge with an endpoint of degree 2 has ABC term $\sqrt{y/(2y)}=1/\sqrt2$, so $ABC(G)=64/\sqrt2=32\sqrt2$. For GA: type $(2,4)$ gives $2\sqrt8/6=\tfrac23\sqrt2$ and type $(2,16)$ gives $2\sqrt{32}/18=\tfrac49\sqrt2$, so
$$GA(G)=16\cdot\tfrac23\sqrt2+48\cdot\tfrac49\sqrt2=\left(\tfrac{32}{3}+\tfrac{64}{3}\right)\sqrt2=32\sqrt2 .$$
Hence $GA(G)=ABC(G)=32\sqrt2\approx45.2548$.

## Infinitely many

For the subdivision $S(H)$ of any loopless multigraph $H$, every edge of $S(H)$ is of type $(2,d_H(v))$, so
$$GA(S(H))-ABC(S(H))=\frac1{\sqrt2}\sum_{v\in V(H)} d_v\Big(\frac{4\sqrt{d_v}}{d_v+2}-1\Big).$$
For $d=4$ the bracket is $\tfrac13$ and for $d=16$ it is $-\tfrac19$. So $S(H)$ has $GA=ABC$ whenever $H$ has only degrees 4 and 16 in the ratio $4:3$, for example $4k$ vertices of degree 4 and $3k$ of degree 16 for any $k\ge1$. Every connected such $H$ gives a connected counterexample with $39k$ vertices. More families come from other degree mixes; a second, unrelated example with 381 vertices and six edge types is in `g381.g6` ($GA=ABC=134\sqrt2+42\sqrt{14}+10\sqrt5$).

## How it was found

The radicals $\sqrt r$ for distinct squarefree $r$ are linearly independent over $\mathbb Q$, so $GA=ABC$ holds exactly if and only if, for every squarefree $r$, the rational coefficients of $\sqrt r$ cancel. That turns the question into a linear system in the edge-type counts $m_{xy}$. `milp.py` solves it as an integer program with integer vertex counts per degree and a flow constraint that keeps the non-leaf degree classes connected, minimizing the number of vertices.

- With maximum degree $\le16$ and at least one degree-2 vertex, 39 vertices is the minimum (see "Size" below for the other cases).
- With maximum degree $\le10$ the smallest found has 381 vertices.

## Verification

- **Path 1 (exact):** `verify.py` reads the graph6 file, counts edge types from the adjacency, and simplifies $GA-ABC$ in sympy with exact radicals: the result is exactly 0, with both sides equal to $32\sqrt2$.
- **Path 2 (numeric, independent):** the same script sums every edge separately in mpmath at 120 digits. Both sums agree to all digits; $|GA-ABC|$ prints as 0.
- **By hand:** shown above.
- Connectivity and simplicity checked with networkx; edge types recounted from raw adjacency lists.
- **Lean:** not done (no Lean/Mathlib here). The proof is the two-line computation above.

## Is it still open?

Checked Nov 25, 2026:

- Read the arXiv paper (HTML and abstract page). The conjecture is stated as above, with only "non-trivial and connected" as hypotheses. No theorem there gives equality.
- Listed all 26 papers citing it on Semantic Scholar. None has a title suggesting equality, a proof or a disproof. Read the two closest: Wan Zuki et al., *J. Math. Comput. Sci.* 22 (2021) 49–58 (GA − ABC for trees, abstract only) and the ABC review of Ali–Das–Dimitrov–Furtula, *Discrete Math. Lett.* 5 (2021) 68–93 (read up to Thm 3.36). Neither mentions the conjecture or a graph with $GA=ABC$.
- Web searches for "GA(G) = ABC(G)", "GA(G) ≠ ABC(G)" and related phrasings found nothing beyond the original paper.

Not read: full texts of the remaining citing papers, and the review's pages after Theorem 3.36.

The paper already notes that $GA-ABC$ changes sign along the wheels $W_n$ (positive for $n\le194$, negative from 195), so a sign change was known; what was missing was exact equality, which needs the radicals to cancel.

## Size

- Maximum degree $\le16$: the integer program is infeasible with $\le38$ vertices for every choice of a non-leaf degree $r\in\{2,\dots,16\}$ that the graph must contain, and optimal at 39 with $r=2$. So 39 is the smallest order with maximum degree $\le16$ (solver-certified, HiGHS; not checked independently; the program relaxes $m_{xy}\le n_xn_y$, which only lowers the bound).
- With a degree-2 vertex and maximum degree $\le20$, $\le25$, $\le30$: also infeasible with $\le38$ vertices.
- All 11,989,762 connected graphs with $3\le n\le10$: none has $GA=ABC$; the closest is `H???FB^` ($n=9$), $|GA-ABC|\approx0.00826$. This matches the authors' failed attempts on small graphs.

## Files

- `g39.g6`, `edges39.txt`: the 39-vertex counterexample.
- `g381.g6`: the 381-vertex example with maximum degree 10.
- `code/lp.py`, `code/tstar.py`: exact radical bookkeeping and feasibility.
- `code/milp.py`: the integer search.
- `code/build.py`: builds a connected simple graph from edge-type counts.
- `code/verify.py`: exact (sympy) and 120-digit (mpmath) check.
