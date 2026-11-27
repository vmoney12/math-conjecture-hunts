# Three cycles with lengths in arithmetic progression, minimum degree 3

Nov 25, 2026 (evening, US Eastern). Computer-checked, not checked in Lean. Nothing has been posted or submitted anywhere.

## The question

Bai, Grzesik, Li and Prorok, arXiv 2511.03085 ("Cycle lengths in graphs of given minimum degree"), call $k$ cycles *admissible* if their lengths form an arithmetic progression with common difference 1 or 2.

- **Their Theorem 1.3:** every 2-connected graph with minimum degree at least $k \ge 4$ contains $k$ admissible cycles, unless $G = K_{k+1}$ or $K_{k,n-k}$.
- **At $k = 3$:** the theorem fails, and they write: "We do not know whether there are additional counterexamples other than the Petersen graph for $k = 3$ when considering Theorem 1.3."

So the question is which 2-connected graphs with minimum degree at least 3 have no three cycle lengths $\ell, \ell+d, \ell+2d$ with $d \in \{1, 2\}$. The analogues of the $k \ge 4$ exceptions, $K_4$ and $K_{3,m}$, also qualify. $K_4$ has cycle lengths $\{3, 4\}$, $K_{3,m}$ has $\{4, 6\}$, and the Petersen graph has $\{5, 6, 8, 9\}$.

## Result

**Up to 15 vertices, the only such graphs are $K_4$, $K_{3,m}$ and the Petersen graph.** (15 vertices added Nov 26, 6:10 AM.) No other graph exists in these classes either:

- every 2-connected cubic graph with 12 to 20 vertices (542,119 graphs; smaller ones are covered by the exhaustive run);
- every 2-connected graph with minimum degree 3 and girth at least 5 with at most 16 vertices;
- the 68 named cubic graphs in `named.g6`. These include the generalized Petersen graphs $GP(n, k)$ for $n \le 15$, Heawood, Pappus, Desargues, Möbius–Kantor, McGee, Tutte–Coxeter, Dyck, Nauru and the dodecahedron.

So any further exception has at least 16 vertices. If it is cubic it has at least 28, and if it has girth at least 5 it has at least 21.

This is evidence, not an answer: the question is about all orders.

## How it was checked

- **`adm.c`:** reads graph6 and tests cycle lengths in increasing order, with a depth-bounded search for each length. It stops as soon as three found lengths form a progression with difference 1 or 2, and prints only graphs with no such triple.
- **Exhaustive up to 11 vertices:** `nauty-geng -C -d3 n | ./adm` covers every 2-connected graph with minimum degree 3. At 11 vertices that is 577,050,233 graphs.
- **12 to 15 vertices, pruned:** having no such triple is inherited by subgraphs, so geng can discard any partial graph that already has one. `approne.c` is that prune hook, compiled into nauty 2.8.8's `geng` as `-DPRUNE=approne` (nauty source from the pynauty 2.8.8.1 package). It reuses the parent's cycle lengths and adds the cycles through the new vertex.
  - **Agreement:** at 4 to 11 vertices the pruned generator gives exactly the same graphs as the unpruned run.
  - **Speed:** 11 vertices take 1 s instead of about 10 minutes.
- **Cubic and girth-5 classes:** `runadm.sh` runs them; the counts are in `class-counts.txt`.
- **Found graphs:** `found.txt`.

Build the pruned generator, from nauty's source directory after `./configure`:

```
gcc -O3 -o gengp -DMAXN=WORDSIZE -DWORDSIZE=32 -DPRUNE=approne geng.c approne.c gtools.c nauty.c nautil.c naugraph.c schreier.c naurng.c -I.
./gengp -C -d3 -q 14 | ./adm
```

15 vertices ran in 12 resumable parts (`p15parts.sh`, `./gengp -C -d3 -q 15 r/12 | ./adm`). The only graph printed is $K_{3,12}$, in `p15.txt`.

Nov 26, 7:05 AM: the pruned generator also covers 2-connected cubic graphs on 22, 24 and 26 vertices (26 took 2.7 hours) (`./gengp -C -d3 -D3 n | ./adm`) and girth-5 graphs with minimum degree 3 on 17 to 20 vertices (`./gengp -C -d3 -tf n | ./adm`). None qualifies. The same commands find $K_4$, $K_{3,3}$ and the Petersen graph at 4, 6 and 10 vertices, as they should.
