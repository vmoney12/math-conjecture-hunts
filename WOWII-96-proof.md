# WOWII Conjecture 96 (Graffiti.pc): independent proof, checked in Lean (not new)

Nov 25, 2026.

## The statement

DeLaVina's *Written on the Wall II* (conjectures of the program Graffiti.pc) lists conjecture 96 with status "O" (open):

> If $G$ is a simple connected graph, then $\alpha(G) \le 1 + \min_v \mathrm{dist}_{\mathrm{even}}(v)\cdot\big(\max_v \lambda(v) - 1\big)$.

The notation:

- $\alpha(G)$ is the independence number of $G$.
- $\mathrm{dist}_{\mathrm{even}}(v)$ is the number of vertices at even distance from $v$, counting $v$ itself.
- $\lambda(v)$ is the independence number of the neighbourhood $N(v)$.

Google DeepMind's `formal-conjectures` repository has a Lean statement of it in `FormalConjectures/WrittenOnTheWallII/GraphConjecture96.lean`. That statement assumes a connected graph on at least 2 vertices, because the literal inequality fails on $K_1$. As of commit `9097e2f` (Nov 24, 2026) the file is tagged `@[category research open]`, and its proof is `sorry`.

## The proof (about half a page)

Write $m = \max_v \lambda(v)$. Fix a vertex $v$ that minimises $\mathrm{dist}_{\mathrm{even}}$, and let $E$ be the set of vertices at even distance from $v$, so $|E| = \min_v \mathrm{dist}_{\mathrm{even}}(v)$. Let $I$ be a maximum independent set.

**Charging map.** Send each $x \in I$ to a vertex $f(x) \in E$:

- If $d(v,x)$ is even, set $f(x) = x$.
- If $d(v,x)$ is odd, set $f(x)$ to be a neighbour of $x$ at distance $d(v,x)-1$ from $v$. This distance is even.

Then $|I| = \sum_{e \in E} |f^{-1}(e)|$. We bound each fibre.

1. **If $e \in I$:** the fibre is $\{e\}$. Any other $x$ in the fibre would be adjacent to $e$, and both lie in $I$.
2. **If $e \notin I$:** the fibre consists of neighbours of $e$ that lie one step further from $v$. It is independent, so it has at most $\lambda(e) \le m$ elements.
3. **The fibre over $e \neq v$ has at most $m-1$ elements.** Since $e \ne v$ has even distance, $d(v,e)\ge 2$.
   - In case 2, take a neighbour $u$ of $e$ one step closer to $v$. Then $u$ is not adjacent to any fibre element, because their distances from $v$ differ by 2. So the fibre plus $u$ is an independent subset of $N(e)$, and the fibre has at most $m-1$ elements.
   - In case 1, the fibre has size $1$, and we need $m \ge 2$. Take $u$ as before, and a neighbour $u'$ of $u$ one step closer to $v$. Then $u'$ and $e$ are non-adjacent neighbours of $u$, so $\lambda(u) \ge 2$.
4. **The fibre over $v$ has at most $m$ elements.** In case 1 it has size $1 \le m$; in case 2 it has at most $m$, as shown above.

Adding up:
$$\alpha(G) = |I| \le m + (|E|-1)(m-1) = 1 + |E|\,(m-1) = 1 + \min_v \mathrm{dist}_{\mathrm{even}}(v)\,(m-1).$$

The case $m = 1$ needs no separate treatment. If $m = 1$, step 3 shows that no vertex of $I$ other than $v$ lies in $E$.

## Lean check

The file `wowii-96/Conj96.lean` proves `formal-conjectures`' exact statement. It has no `sorry` and depends only on the standard axioms `propext`, `Classical.choice` and `Quot.sound`. The file `wowii-96/Check96.lean` restates the theorem word for word inside the original namespace, with the same variables and `open`, and closes it with the proof. That confirms the two statements agree.

- **Versions:** Lean 4.33.1, with Mathlib at rev `0df444a` (tag v4.33.1), as pinned by `formal-conjectures`.
- **Imports:** the files import only the two definition files they need, `FormalConjecturesForMathlib/.../VertexDistance` and `.../Independence`. The full `FormalConjecturesUtil` import pulls in all of Mathlib, which would mean building it from source here.
- **How to rerun:** put `Conj96.lean` under `Scratch/` in a `formal-conjectures` checkout, then run `lake env lean Scratch/Conj96.lean`.

## Prior work: this is not new

A check made after the proof was finished found that others got there first:

- **Written proof:** issue #7664 on google-deepmind/formal-conjectures, opened Oct 28, 2026, posts a written proof ("Local independence along breadth-first layers", J. J. Gebendorfer). It uses the same idea, charging odd-layer vertices to their BFS parents, and proves a slightly sharper per-root bound.
- **Lean proof:** a comment on that issue (Oct 30, 2026) points to a Lean 4 proof in the v3ai/openmath repository. I did not open that repository's Lean file.
- **Status:** the formal-conjectures file was still tagged `research open` at commit `9097e2f` (Nov 24, 2026), with no maintainer response on the issue.

So the file here is an independent second proof and Lean check, nothing more. Nothing has been posted or submitted anywhere.

## The other WOWII conjectures marked open

The other 8 that `formal-conjectures` marks open are 40, 61, 72, 84, 133, 189, 199 and 372. Public claims, as of Nov 25, 2026, which I read but did not check:

- **72:** a 31-vertex counterexample is reported in formal-conjectures PR #7666.
- **84:** a written proof (issue #7663) and a Lean formalization (ProblemHunter/wowii84-lean) are reported.
- **372:** a written resolution is reported (issue #7791, closed Nov 23).
- **40:** cozuya/wowii-conjecture-40 has partial results and checks to 11 vertices, and says it is not fully proved.
- **61, 133, 189, 199:** no resolution found.

My own searches found no counterexample to any of them:

- **All connected graphs up to 10 vertices:** checked every one exhaustively, 11,716,571 graphs at $n = 10$ alone.
- **Conjecture 372 on trees:** checked all trees up to 16 vertices.
- **Simulated annealing:** searched graphs with 11 to 14 vertices.
- **Structured families:** 1,191 graphs, including lexicographic blow-ups like the $C_5[K_4]$ that refuted WOWII 85, coronas, joins and products.
- **Strengthenings:** some natural stronger forms are false on small graphs. For 61, "forest number $\ge \alpha + \lceil \mathrm{diam}/3 \rceil$" fails. For 84, "a pendant vertex gives an induced *path* on $2\,\mathrm{rad}$ vertices" fails.

The search code is in `search/`.
