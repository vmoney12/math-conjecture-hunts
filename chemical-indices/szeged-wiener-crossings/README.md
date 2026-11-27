# A graph with at least five values of α in (0,1) where Sz^α = W^α: progress on the Wiener survey's Problem 63 (previous record three)

Nov 26, 2026 (about 12:45 AM ET). Certified with interval arithmetic on an exact closed form, checked by a second code path. Nothing has been posted or submitted anywhere.

**Status: looks still open in print.** The 2023 survey poses the question as open and says only three values are known. The three come from Cambie–Haslegrave's graph $G_{520,82}$. No later paper found (see the last section).

## The question

For a connected graph $G$ on $N$ vertices and real $\alpha$,
$$W^\alpha(G)=\sum_{\{u,v\}}d(u,v)^\alpha,\qquad Sz^\alpha(G)=\sum_{uv\in E}\big(n_u(uv)\,n_v(uv)\big)^\alpha,$$
where $n_u(uv)$ counts the vertices strictly closer to $u$ than to $v$. Put $h(\alpha)=Sz^\alpha-W^\alpha$. Then $h(0)=|E|-\binom N2<0$ for non-complete $G$. If $G$ has a non-complete block, then $h(1)=Sz-W>0$, and $h(\alpha)>0$ for every $\alpha>1$ (Cambie–Haslegrave, Thm 2.6). So all the zeros sit in $(0,1)$.

Knor, Škrekovski et al., "Selected topics on Wiener index" (arXiv 2303.11405, 2023):

- **Conjecture 61:** for every non-complete $G$ there is a single $\alpha_G\in(0,1]$ with $h<0$ below it and $h>0$ above it.
- **Problem 63:** for graphs with a non-complete block, is the number of $\alpha$ with $Sz^\alpha=W^\alpha$ bounded, and what is its maximum? The survey says three values are known.

(Wording read through a fetch tool, so this is a paraphrase; check against the PDF before quoting.)

Cambie and Haslegrave (arXiv 2108.04157; Appl. Math. Comput. 431 (2022) 127320) refuted Conjecture 61. Their graph $G_{k,\ell}$ is $K_k$ minus a Hamiltonian cycle, with every vertex joined to the end $u_1$ of a path $u_1\cdots u_{\ell+1}$. They prove at least 3 zeros for a range of $(k,\ell)$, and their explicit example $G_{520,82}$ ($N=603$) has three. They pose no further question and give no upper bound.

## Result

**Theorem (computer-certified).** The graph $G^\ast$ below, on
$$N=9{,}808{,}063{,}171{,}314{,}258{,}103{,}622{,}544{,}746{,}011{,}336{,}111{,}345\approx9.8\times10^{39}$$
vertices, has a non-complete block, and $h(\alpha)=Sz^\alpha(G^\ast)-W^\alpha(G^\ast)$ changes sign at least five times on $(0,1)$. So $Sz^\alpha=W^\alpha$ for at least five values of $\alpha$, against the three known before.

**The graph.** It is Cambie–Haslegrave's $G_{k,M}$ with a second, different gadget hung further along the path:

- **Path:** $v_0v_1\cdots v_M$ with $M=452{,}014{,}454{,}960{,}684{,}759{,}774{,}448$.
- **Module A:** $K_k$ minus a Hamiltonian cycle, $k=9{,}808{,}035{,}516{,}924{,}511{,}672{,}450{,}855{,}599{,}381{,}145{,}452{,}544$. Every vertex of A is joined to $v_0$.
- **Module B:** the complete multipartite graph with $r$ parts of size $t$, $r=26{,}011{,}999{,}094{,}376{,}013{,}062{,}209{,}536$ and $t=1{,}063{,}139{,}732$. Every vertex of B is joined to $v_p$, $p=10{,}533{,}467{,}376$.

$A\cup\{v_0\}$ is a 2-connected, non-complete block.

**Certification** (`results/certify_5_crossings.txt`; $h(0)$ and $h(1)$ are exact integers, the rest are rigorous 256-bit interval enclosures):

| α | enclosure of h(α) | sign |
|---|---|---|
| 0 | $\lvert E\rvert-\binom N2$ (exact) | − |
| 0.3 | $[4.46095,\ 4.46095]\times10^{79}$ | + |
| 0.65 | $[-5.33526,\ -5.33522]\times10^{80}$ | − |
| 0.85 | $[4.50624,\ 4.50884]\times10^{83}$ | + |
| 0.97 | $[-6.32968,\ -6.30923]\times10^{85}$ | − |
| 1 | $Sz-W$ (exact) | + |

Five sign changes, so at least five zeros in $(0,1)$. These are not rounding effects: $|h|/(Sz^\alpha+W^\alpha)$ is about 0.32, 0.40, 0.36 and 0.19 at the four interior points.

**Where the zeros are** (float evaluator, `results/float_check.txt`): about $\alpha\approx2.5\times10^{-6}$, $0.564$, $0.731$, $0.930$ and $0.993$. On an 800-point grid in $[0.005,0.999]$, plus 400 log-spaced points in $[10^{-6},10^{-2}]$, there are exactly these five.

## The closed form

$h(\alpha)=\sum_b c_b\,b^\alpha$ with integer $c_b$, read off from these pieces.

**$Sz^\alpha$ terms:**
- In A: $\frac{k(k-3)}2-k$ edges with product 9, and $k$ edges with product 4.
- In B: $\binom r2t^2$ edges with product $t^2$.
- Hub edges into A: $k$ edges with product $N-k+2$.
- Hub edges into B: $rt$ edges with product $N-rt+t-1$.
- Path edge $v_jv_{j+1}$: product $L_j(N-L_j)$, where $L_j=j+1+k+[\,j\ge p\,]\,rt$.

**$W^\alpha$ terms:**
- All $|E|$ adjacent pairs, at distance 1.
- Non-adjacent pairs inside a module, at distance 2: $k$ in A and $r\binom t2$ in B.
- A–B pairs: $k\cdot rt$ at distance $p+2$.
- Module–path pairs: a module of size $s$ hung at $v_q$ has $s$ pairs at distance $|q-j|+1$ for each $j\ne q$.
- Path–path pairs: $M+1-d$ pairs at distance $d$.

The long sums over the path, about $4.5\times10^{23}$ terms, are not summed term by term. `code/verify.py` splits each into pieces on which the base changes by a factor of at most $1+10^{-3}$. On each piece it encloses the sum between the count times the smallest and the largest power. Each summand is monotone or concave in $j$, so those extremes are at the ends of the piece or at the vertex. Everything is done in mpmath interval arithmetic, and the endpoint values are exact integer sums.

## How it was found

The terms of $h$ group into a handful of families whose sizes and bases are powers of $N$. The family that dominates $h$ changes with $\alpha$, and so does the sign of $h$. With two modules on a path, the dominant term can alternate

deficit (−), A's internal edges (+), A–B pairs (−), B's internal edges (+), A–path pairs (−), path edges (+)

which gives five sign changes. Cambie–Haslegrave's single module gives three.

`code/env.py` solves for exponents that make each family win on its own window. The best margin there is 0.027 in log-scale, which forces $N$ near $10^{40}$. `code/de5.py` then ran differential evolution on the actual parameters, with the float evaluator `code/approx.py`.

## Checks

- **Exact formula against brute force.** `code/gen.py` and `code/chain.py` compare the closed form with networkx BFS distances and directly counted $n_u,n_v$. They agree on 65 random small graphs of this family (`results/selftest_exact_formula.txt`, "ok 40", and `results/selftest_chain.txt`, 25 OK).
- **Interval evaluator against exact sums.** At small size it agrees on 18 of 18 (`results/selftest_interval.txt`). At mid size (path up to $2\times10^5$ vertices, modules up to $10^6$ vertices, the same $\varepsilon=10^{-3}$ pieces) the enclosure contains the 60-digit exact value 24 of 24 times (`results/selftest_interval_mid.txt`).
- **Second code path on $G^\ast$ itself.** The float evaluator `code/approx.py` uses exact sums on short runs, Euler–Maclaurin and Gauss–Legendre quadrature on long ones, and none of the interval code. Its values lie inside the four enclosures (`results/float_check.txt`).
- **Reproduction.** `code/szw.py` reproduces Cambie–Haslegrave's $G_{520,82}$ by brute force: $N=603$, three zeros at 0.3715, 0.5593 and 0.7547 (`results/reproduce_G_520_82.txt`).

## Limits

- **Rigour.** The proof relies on mpmath's interval arithmetic (outward rounding) and on the closed form. The closed form is checked on small members of the family, not derived by hand here, but each piece is elementary.
- **Size.** $N\approx10^{40}$ is far from minimal. Differential evolution at $N\approx10^{12}$ found only three sign changes (`results/de_12.txt`). The exponent analysis says this design needs very large $N$.
- **Bounded or not.** Seven crossings with three modules: the same exponent analysis (`code/envk.py`) found no feasible design with one more multipartite module. So whether the number of zeros is bounded is still open; this only raises the known maximum from 3 to at least 5.

## Is it still open?

Checked Nov 25 and again Nov 26, 2026 (about 12:30 AM ET):

- The 2023 survey (arXiv 2303.11405) poses Problem 63 as open, with three values known.
- Cambie–Haslegrave (arXiv 2108.04157 v2) prove "at least 3" zeros for their family and pose nothing further.
- Web searches on variable Szeged and Wiener indices, number of crossings, and follow-ups to Cambie–Haslegrave found nothing newer on this question.
- Not read: every paper citing Cambie–Haslegrave.
