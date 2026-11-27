# Open problems and ciphers: what was tried (Nov 25, 2026)

A running list of every problem tried, with its outcome, is in `TALLY-open-problems.md`.

**Summary:** two new upper bounds, both computer-checked (not Lean):

- $f(6) \le 8{,}556$, against $10{,}522$ claimed and $14{,}032$ rebuildable from the literature. See `f6-power-of-two-cycles/`. (An earlier version of the same day gave 9,300.)
- $f(7) \le 15{,}447{,}030$, against about $54{,}754{,}552$ from Henry's formula. See `f7-power-of-two-cycles/`.

Here $f(k)$ is the fewest vertices of a cubic graph with no cycle of length $4, 8, \dots, 2^k$ (Erdős–Gyárfás, Erdős #64).

One proof (WOWII 96) was also finished and checked in Lean, but it duplicates work posted about a month earlier.

## 1. Graffiti.pc "Written on the Wall II" conjectures

**WOWII 96:** $\alpha(G) \le 1 + \min_v \mathrm{dist}_{\mathrm{even}}(v)\,(\max_v \lambda(v) - 1)$.

- I proved it, and Lean 4 checks the proof against the exact statement in google-deepmind/formal-conjectures.
- It is not new. A written proof was posted on Oct 28, 2026 (formal-conjectures issue #7664), and a Lean proof was claimed on Oct 30.
- Details are in `WOWII-96-proof.md`, with the Lean files in `wowii-96/`.

**The other eight conjectures listed as open:**

- **Searches:** I found no counterexample in any of them:
  - every connected graph up to 10 vertices;
  - trees up to 16 vertices;
  - random search up to 14 vertices;
  - 1,191 structured graphs.
- **Others' public claims:** 72 is reportedly refuted, and 84 and 372 are reportedly proved. Several groups are working through this list right now.
- **Code:** in `search/`.

## 2. D'Agapeyeff cipher (1939, unsolved)

I took the 395 digits as 196 coordinate pairs (18 distinct symbols) and ran an English quadgram solver on them.

- **Calibration:** the solver decodes a test English text of the same length under simple substitution, scoring about −4.0 per letter. Random text scores about −5.3.
- **Hypotheses tested:** none scored above random.
  - plain substitution;
  - substitution after dropping every 2nd to 6th symbol as nulls;
  - substitution after reading 14×14 and other grids by columns, diagonals, spirals and back-and-forth routes;
  - substitution after columnar transposition with widths 2 to 24.
- **Code:** in `dagapeyeff/`.

## 3. Cubic graphs with no power-of-two cycles

- **Method:** both bounds start by replacing each vertex of a high-girth sextet graph ($S(31)$ for $f(6)$, $S(367)$ for $f(7)$) by Garcia's 15-vertex gadget. The base has girth just below $2^{k-2}$, and a chosen orientation keeps every short base cycle from expanding to length $2^k$. For $f(6)$, 93 of the 620 gadgets are then swapped for a 7-vertex gadget, which saves 8 vertices each.
- **Code and checks:** each folder has the code, the certificate and a separate checker.
- **Chain idea:** a search for a two-terminal block with no power-of-two cycles, which would make $f(k)$ grow like $2^k$, found none up to 20 vertices.


## 4. Most edges with no cycle of length 3 or 4 mod 6

- **Source:** arXiv 2608.06698 (Oct 27, 2026) says the exact values of $\mathrm{ex}(n, \mathcal{C}_{3,4 \bmod 6})$ and $\mathrm{ex}(n, \mathcal{C}_{0,4 \bmod 6})$ are not known, and gives lower bounds only.
- **Found:** exact values for $n \le 16$, and a construction (the wheel $W_5$ with subdivided spokes, glued in a chain) with $\tfrac32(n-1)$ edges for $n \equiv 1 \pmod{10}$, beating the stated $3\lfloor (n-2)/2 \rfloor$ by 3. For residues 0 and 4 the paper's triangle cactus is optimal up to 16 vertices. See `mod6-cycles/`.

## 5. Three cycles with lengths in arithmetic progression

- **Source:** arXiv 2511.03085 asks whether the Petersen graph is the only extra exception, at minimum degree 3, to its theorem that 2-connected graphs of minimum degree $k \ge 4$ contain $k$ cycles whose lengths form a progression with difference 1 or 2.
- **Found so far:** no other exception up to 14 vertices, among cubic graphs up to 20, or among girth-5 graphs up to 16. A pruned version of nauty's generator made this about 100 times faster. See `admissible-cycles/`.
