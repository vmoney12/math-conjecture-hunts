# Trifference problem (ProofAtlas rank 441): new lower bounds at lengths 10 to 16, 20 and 21

## Problem

A code $C \subseteq \{0,1,2\}^n$ is *trifferent* if for every three distinct
codewords $x,y,z \in C$ there is a coordinate $i$ with
$\{x_i, y_i, z_i\} = \{0,1,2\}$. Let $T(n)$ be the largest size of a trifferent
code of length $n$. The ProofAtlas target is the rate
$R_3 = \limsup_{n\to\infty} \tfrac{1}{n}\log_2 T(n)$, which is still open
(best lower bound just above $\tfrac14\log_2\tfrac95$, Yuan and Zhu, arXiv 2611.11262;
upper bound below $\log_2 \tfrac32$). **Nothing here changes the bounds on $R_3$.**
The results below are about small lengths only.

## What was known in print (checked Nov 26, 2026)

- Exact values: $T(5)=10$, $T(6)=13$ (Della Fiore, Gnutti, Polak, arXiv 2201.06846),
  $T(7)=16$, $T(8)=20$, $T(9)=27$ (Kurz, *Examples and Counterexamples* 5 (2024) 100139, arXiv 2310.13563).
- For $n \ge 10$ the only printed lower bounds are
  $T(n) \ge T(n-1)+1$ (Kurz, Lemma 1 and Corollary 2) and linear codes:
  $T_L(n)=3^3$ for $9\le n\le 13$, $T(14)\ge 81$, $T(19)\ge 243$
  (Bishnoi, D'haeseleer, Gijswijt, Potukuchi, arXiv 2301.09457).
  Together these give $T(10)\ge 28$, $T(11)\ge 29$, $T(12)\ge 30$, $T(13)\ge 31$,
  $T(15)\ge 82$, $T(16)\ge 83$, $T(17)\ge 84$, $T(18)\ge 85$.
  Kurz lists as open whether $T(14)\ge 81$ and $T(19)\ge 243$ can be beaten.
- Upper bounds from $T(n) \le \lfloor 3T(n-1)/2 \rfloor$ (Kurz, (3)): $T(10)\le 40$, $T(11)\le 60$.
- Sources read: the five papers above plus Bhandari–Khetan (arXiv 2402.02390, 2510.04079),
  the generalized trifference paper (arXiv 2505.07706), the TU Delft thesis of M. van Donkelaar (2022),
  the trifference section of arXiv 2609.24555 (lengths 30 and up only), and Han, Sun, Ge,
  arXiv 2607.26376 (July 2026; asymptotic $T(n)\ge c\sqrt{n}\,(9/5)^{n/4}$ for large $n$ only,
  no constants and no small-length values). None gives a larger code at any length from 10 to 18.
- Lengths 20 to 23: the only printed lower bounds are the chain from $T(19)\ge 243$, i.e. $T(20)\ge 244$,
  $T(21)\ge 245$, $T(22)\ge 246$, $T(23)\ge 247$; the best linear codes have $3^5=243$ words for
  $19\le n\le 21$. Bishnoi et al. (Thm 1.7) give a $[24,6]_3$ minimal code, so $T(24)\ge 729$, and deleting
  coordinates from it (keeping two symbol classes each time) gives $T(23)\ge 486$ and $T(22)\ge 324$ at once,
  but at length 21 that route gives at most $243$ (three deleted coordinates keep at most a third of the words).

## New results

$$T(10) \ge 31,\quad T(11) \ge 35,\quad T(12) \ge 46,\quad T(13) \ge 60,\quad T(15) \ge 86,\quad T(16) \ge 93,\quad T(20) \ge 246,\quad T(21) \ge 253.$$

| $n$ | printed lower bound | easy bound from known codes | new |
|---|---|---|---|
| 10 | 28 | 28 | **31** |
| 11 | 29 | 29 | **35** |
| 12 | 30 | 36 | **46** |
| 13 | 31 | 54 | **60** |
| 14 | 81 | 81 | 81 (no gain) |
| 15 | 82 | 82 | **86** |
| 16 | 83 | 83 | **93** |
| 17 | 84 | 108 | 108 (no gain) |
| 19 | 243 | 243 | 243 (no gain) |
| 20 | 244 | 244 | **246** |
| 21 | 245 | 245 | **253** |

Explicit codes, one codeword per line: `T10_code_31.txt`, `T11_code_35.txt`, `T12_code_46.txt`,
`T13_code_60.txt`, `T15_code_86.txt`, `T16_code_93.txt`, `T20_code_246.txt` (and the earlier `T20_code_245.txt`), `T21_code_253.txt`.

The "easy bound" column: if every codeword of a trifferent code avoids symbol $s$ at coordinate $i$,
that coordinate separates no triple, so it can be deleted. Doing this to the $[14,4]_3$ minimal code
(keeping the two largest symbol classes) gives $T(13)\ge 54$ and $T(12)\ge 36$; doing it to the
$[19,5]_3$ code gives $T(18)\ge 162$ and $T(17)\ge 108$. I could not find these in print either,
but they are immediate, so they are not claimed. At lengths 15 and 16 the best trifferent subsets of projections of the $[19,5]_3$
code have only 81 words, so the best easy bound there is the chain $82$, $83$.

## How they were found

- Lengths 10, 11: tabu local search (`ls.c`) on $\{0,1,2\}^n$ minimising the number of
  non-separated triples, growing the target size whenever a valid code is reached.
- Lengths 12, 13, 15, 16: large-neighbourhood search. Start from a known code, fix part of it $F$,
  list every word $w$ such that no pair in $F$ together with $w$ is non-separated
  (`nbhd.c`, or the faster tiled `nbhdt.c`, which gives identical output), then re-optimise the rest
  inside that pool with $F$ held fixed (`fixls.c`, driven by `lns.py` / `lnsx.py`).
  The later version `lns3.py` sometimes accepts a code one word smaller, to get off plateaus, and in
  half of the rounds fixes the words with $w_j \ne s$ for a random coordinate $j$ and symbol $s$
  (so the whole class $w_j = s$ is rebuilt). `lns2.py` is the same without the structured rounds.
  - Length 12: delete coordinate 11 (counting from 0) of the 60-word length-13 code and keep the
    42 words that do not have symbol 0 there, then run `lns3.py` from that.
  - Length 13: start from the 54-word punctured code, random fixed fractions of 25–60%.
  - Length 15: start from the 60-word length-13 code with two extra coordinates, each a random
    linear function (mod 3) of the codeword (`ext.py`); this stays trifferent and leaves room to grow.
    `lnsx.py` reached 84 and `lns3.py` took it to 86.
  - Length 16: start from one of the three linear $[14,4]_3$ codes (`c14_class1.txt`, weight
    distribution $A_7=12$, $A_8=12$, $A_9=8$, $A_{10}=24$, $A_{11}=24$) with two such extra coordinates;
    `lnsx.py` reached 92 and `lns3.py` took it to 93.
  - Length 21: start from the $[19,5]_3$ code (`c19.txt`) extended twice by Kurz's plus-one step
    (give one word symbol 1 in a new coordinate, all others 0, and add that word again with symbol 2),
    which gives the printed 245. The neighbourhood search (`lns4.py`, later `lns5.py`, with the faster
    pool generator `nbhdd.c`, a depth-first search with unit propagation that gives the same pool as
    `nbhdt.c`) climbed from there to 249, 250 and, from a second such start, 253. The code has affine
    rank 10 over $\mathrm{GF}(3)$, so it is not linear. Starting instead from the linear code with two
    random linear coordinates stayed at 243.
  - Length 20: one of the 246-word length-21 codes from those fresh runs has a coordinate (19, counting
    from 0) where symbols 1 and 2 each occur once. Dropping the word with symbol 1 there leaves a code
    that uses only two symbols in that coordinate, so the coordinate can be deleted: 245 words of length 20
    (`puncbest.py` finds such deletions). Its structure: a 243-word length-19 code $A\cup B$, a last
    coordinate equal to 0 on $A$ ($|A|=165$) and 2 on $B$ ($|B|=78$), and two extra words with 1 there.
    This works because $X\cup A$ and $X\cup B$ are each trifferent for the two extra words $X$; Kurz's chain
    is the case $|B|=1$, $|X|=1$.
  - Length 20, 246 words: the same shape built directly on the linear $[19,5]_3$ code. `bip.c` searches
    for words $x$ whose "bad pairs" (pairs $a,a'$ of the code with $x,a,a'$ not separated) form a
    bipartite graph; such words are common. `fill2.py` colours the code by the two sides of one such
    graph, lists every word compatible with the coloured part (`nbhdd.c`), keeps those whose own bad
    pairs fit the same 2-colouring, and finds the largest compatible set exactly. The second word tried
    gave three extra words: $A$ has 162 words, $B$ has 81 (not a hyperplane coset), $|X|=3$, so
    $243+3=246$.
  - That 243-word length-19 part (`T19_code_243_nonlinear.txt`) has the same pairwise-distance
    distribution as the linear $[19,5]_3$ code but affine rank 6, so it is not equivalent to it (coordinate
    permutations and symbol relabellings keep the affine rank). It is a second, nonlinear 243-word code at
    length 19: a tie with the printed bound, not a gain, and no single word can be added to it.
- As a sanity check the same programs recover $T(5)=10$, $T(6)=13$, $T(7)=16$, $T(8)=20$ and
  $T(9)=27$ from random starts within seconds and never exceed those known maxima.

## Verification (two independent programs)

1. `verify.py`: for every one of the $\binom{|C|}{3}$ triples, checks set-wise that some coordinate
   has three distinct symbols.
2. `verify2.py`: numpy, uses the arithmetic test $(a-b)(b-c)(c-a) \ne 0$ for three distinct symbols.

Both report all seven new codes, and the nonlinear 81-word length-14 code below, trifferent,
and both reject a deliberately broken code (last rerun Nov 26, 12:25 UTC; length 21 checked Nov 26, 20:18 UTC;
length 20 (245 and 246) and the nonlinear length-19 code checked Nov 27, 00:35 and 00:40 UTC).
(The search program's own triple counter, a third method using bitmasks, also reports zero bad triples.)

```
python3 verify.py T10_code_31.txt    # 31 10 TRIFFERENT
python3 verify2.py T16_code_93.txt   # 93 16 OK
```

## Also tried, no improvement

- Length 14: all three inequivalent linear $[14,4]_3$ codes (Kurz says there are exactly three;
  rebuilt here by search over 14-point sets of $\mathrm{PG}(3,3)$, told apart by weight and
  line-intersection distributions) were used as starts for local search and for large-neighbourhood
  searches, including ones that keep cosets of a 3-dimensional subcode fixed. All top out at 81.
  Kurz's question stays open.
- Length 14, nonlinear codes: deleting coordinate 13 (counting from 0) of the 86-word length-15 code
  and dropping its 8 words with symbol 1 there gives a 78-word code of affine rank 6 (`punc.py`,
  `affrank.py`). The neighbourhood search from it reaches 81 at once, and two runs gave two different
  81-word codes. One is saved as `T14_code_81_nonlinear.txt` (verified by both programs). Their
  pairwise-distance distributions, $\{7{:}603,\ 8{:}129,\ 9{:}810,\ 10{:}612,\ 11{:}1086\}$ and
  $\{7{:}599,\ 8{:}131,\ 9{:}810,\ 10{:}616,\ 11{:}1084\}$ (`distd.py`), differ from those of the three
  linear codes ($\{567, 162, 810, 648, 1053\}$ for one, $\{486, 486, 324, 972, 972\}$ for the other two).
  The distance distribution does not change under permuting coordinates or relabelling symbols
  coordinate by coordinate, so these codes are not equivalent to any linear one (taking Kurz's count
  of three linear codes). So 81 is reached by nonlinear codes too, but none of them leads to 82.
- Exact neighbourhood checks (`exact2.c`, my own branch and bound, since no solver package was
  available; driven by `lnsE.py` and `lnsE2.py`, the latter also making sideways moves to other
  codes of the same size): fix a random part $F$ of a record code, then prove that no trifferent
  code containing $F$ is larger. Each check is exhaustive for its $F$; the $F$ are random, so this is
  evidence of local maximality, not a proof that the records are optimal. No check found a larger code.

  | $n$ | code size | checks proved | most words freed in a proved check |
  |---|---|---|---|
  | 10 | 31 | 252 | 19 |
  | 11 | 35 | 295 | 19 |
  | 12 | 46 | 371 | 26 |
  | 13 | 60 | 884 | 36 |
  | 14 | 81 (nonlinear) | 531 | 50 |
  | 15 | 86 | 804 | 45 |
  | 16 | 93 | 307 | 41 |

  At length 12 the 46-word code admitted no sideways move in 371 checks, and the search from another
  42-word puncture of the length-13 code only reached 43.
- Length 22: the same method reached 251 from the 249-word length-21 code plus one coordinate, which is
  below the 324 that deleting two coordinates of the $[24,6]_3$ code gives, so nothing is claimed there.
- Lengths 19, 20: neighbourhood search from the $[19,5]_3$ code (380 rounds) stays at 243, and from the
  244-word chain code (200 rounds) and a 241-word code cut from the length-21 record it stays at 243 to 244.
  The 245 at length 20 came instead from deleting a coordinate of a length-21 code, as above.
- Length 21, exact checks around the first 253-word code: 754 proved, up to 103 words freed, no 254.
- Length 20 beyond 246: of 800 starting words for the split construction, 35 give 246 and none 247.
  Splitting the linear code along an affine hyperplane never works (all 363 such splits admit no extra
  word). The 34 different 246-word codes on the linear base are tight: no single word extends any of
  them, re-colouring the base words that no extra word constrains admits nothing new, and an exact check
  of every "remove one word, add two" move finds none. Neighbourhood search from 246 (400 rounds) and
  158 exact checks (up to 120 words freed) found no 247.
- Length 19 from the nonlinear 243-word code: 400 rounds of neighbourhood search and 543 exact checks
  (up to 163 of the 243 words freed) found no 244, so Kurz's question stays open.
- The split construction at other lengths, on top of each record code: best 85 at length 15 (record 86),
  74 at 14 (81), 98 at 17 (108), and 252 at 21 from the 246-word code (253); no gain anywhere else.
- Length 17: neighbourhood search from the 108-word punctured $[19,5]_3$ code finds no larger code;
  from the $[14,4]_3$ code with three extra coordinates it climbs only to 92.
- Lengths 12, 13: plain local search from scratch stays below the punctured 36 and 54; the gains came
  only from the neighbourhood search above.
