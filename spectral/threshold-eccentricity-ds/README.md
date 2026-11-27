# Threshold graphs and their eccentricity spectrum (Manna–Mandal–Tura threshold survey, arXiv 2610.22838, Open Problem 15.7)

Worked out Nov 26 2026, about 22:20–22:30 UTC. Not posted anywhere. Literature check was light (below). Minor result.

## The problem

Survey Open Problem 15.7, as a fetch tool quoted it: "Whether threshold graphs are determined by their eccentricity spectrum". The survey says it "does not appear to have been settled in the literature surveyed". "Determined" is meant among threshold graphs, as in the survey's Table 1 (its Theorem 12.2: no two non-isomorphic threshold graphs are adjacency-cospectral).

The survey's eccentricity matrix keeps $d(u,v)$ iff $d(u,v) = \max\{e(u),e(v)\}$; the standard one (Wang et al.; Zhao–You 2409.07198; Ashokan–Chithra) keeps it iff $d(u,v) = \min\{e(u),e(v)\}$. Both are treated. Threshold graphs are encoded by creation sequences $b_2\dots b_n$ (vertex 1 carries no bit; 0 = isolated, 1 = dominating); distinct sequences give non-isomorphic graphs, and the graph is connected iff $b_n = 1$.

## Results

**1. Survey definition: yes, with a short proof.** Two connected threshold graphs with the same (survey) eccentricity spectrum are isomorphic.

*Proof.* Let $G$ be connected threshold with $t \ge 1$ dominating vertices and $G = K_t \vee G'$. Then $G$ has diameter at most 2, the dominating vertices have eccentricity 1 and the others 2, so the survey's own Theorem 7.1 applies: $\varepsilon(G) = (J_t - I_t) \oplus 2A(H)$ with $H = \overline{G'}$, a threshold graph on $n - t$ vertices (induced subgraphs and complements of threshold graphs are threshold). Its spectrum is $\{t-1\} \cup \{(-1)^{(t-1)}\} \cup 2\,\mathrm{spec}\,A(H)$. Since $A(H)$ is an integer matrix with monic integer characteristic polynomial, $-\tfrac12$ is never an eigenvalue of $A(H)$ (rational root theorem). So the multiplicity of $-1$ in $\mathrm{spec}\,\varepsilon(G)$ is exactly $t - 1$, which recovers $t$; deleting one copy of $t-1$ and $t-1$ copies of $-1$ leaves $2\,\mathrm{spec}\,A(H)$. By Theorem 12.2 of the survey, $\mathrm{spec}\,A(H)$ determines the threshold graph $H$, and $G = K_t \vee \overline H$. ∎

**2. Standard definition: no cospectral pair to 22 vertices.** Every connected threshold graph on 3 to 22 vertices (all $2^{20} = 1{,}048{,}576$ at $n = 22$) has a standard eccentricity spectrum shared with no other. Under the survey definition the same holds to 20 vertices, as the proof predicts. No proof for the standard definition: there $\varepsilon = \begin{pmatrix} J_t - I_t & J \\ J & 2A(H)\end{pmatrix}$, and the main eigenvalues of $A(H)$ mix with the $K_t$ block through a secular equation, so the argument above does not go through.

**3. Side note on Open Problem 15.1.** Its second part asks whether threshold graphs are determined by their distance signless Laplacian spectrum. They are not, as the survey's own Table 1 already records: for every $n \ge 5$ there are exactly $2^{n-5}$ cospectral pairs among connected threshold graphs (to $n = 16$, `dq_out.txt`), the smallest being $K_2 \vee 3K_1$ and $K_1 \vee (K_3 \cup K_1)$ (sequences 0011 and 1101). For diameter 2, $D^Q = (2n-4)I + 2J - Q$.

## Checks

- `eccds.py`, `eccds_out.txt`: both definitions, $n = 3..18$, spectra hashed at $10^{-6}$.
- `eccds2.py`, `eccds_lib.py`, `eccds2_min.txt`, `eccds2_max.txt`: $n = 19..22$ (standard) and $19..20$ (survey), integer-rounded spectra with two rounding offsets so that a true coincidence cannot be split by a rounding boundary.
- `dq.py`, `dq_out.txt`: the $D^Q$ pairs.

## Literature check

Read through fetch tools: the survey's list of open problems (2610.22838), Zhao–You 2409.07198 (eccentricity eigenvalue $-1$ of large multiplicity; spectral determination of a few specific graphs, nothing on threshold graphs), and the abstracts of 1902.02608 and 2404.19537 (nothing on threshold graphs). Not read: Wang et al., "Spectral determinations and eccentricity matrix of graphs". The proof in part 1 is short and uses only the survey's own Theorems 7.1 and 12.2, so it may well be known.
