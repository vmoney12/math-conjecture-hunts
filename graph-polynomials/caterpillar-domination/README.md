# Legless caterpillars: domination polynomial log-concavity (search, held)

Du–Heilman–Panova (arXiv 2605.02193, Remark 3.4) prove that $D(T(a_1,\dots,a_k);x)=\prod_i\big(x^{a_i}+x(1+x)^{a_i}\big)$ is log-concave when every $a_i\ge1$, and write: "We believe that also legless (when some $a_i=0$) caterpillars have log-concave domination polynomials."

Result: every caterpillar on at most 35 vertices has a log-concave domination polynomial. That is all $2^{32}$ leg vectors with $a_1,a_k\ge1$ and $n=k+\sum a_i\le35$ (a vector and its reverse both counted). A hill-climb on the smallest ratio $d_j^2/(d_{j-1}d_{j+1})$ in the lower half of the sequence, up to about 190 vertices, found nothing below 1.

Method (`catdom.c`, `catdom_split.c`): spine transfer matrix with states $A$ (vertex in $S$), $B$ (out, dominated), $C$ (out, waiting for the next spine vertex). Adding $v_i$ with $a$ leaves gives $A'=x(1+x)^a(A+B+C)$; if $a\ge1$ then $B'=x^a(A+B)$, $C'=0$; if $a=0$ then $B'=A$, $C'=B$. $D=A+B$ at the end. The test uses exact 128-bit products. `brute.py` checks every caterpillar up to 9 vertices against brute force; `climb.py` is the hill-climb.
