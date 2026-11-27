# Gregory–Hershkowitz–Kirkland maximum spread: small-n check

Worked out Nov 27 2026, about 01:00–01:30 UTC. Not posted anywhere. Held (and already proved for large $n$ by Breen–Riasanovsky–Tait–Urschel, 2021; that paper was not re-read here).

Conjecture: the graph on $n$ vertices maximising adjacency spread $\lambda_1 - \lambda_n$ is $K_{\lfloor 2n/3 \rfloor} \vee \overline{K_{\lceil n/3 \rceil}}$. `spr.cpp` computes the maximum spread over a graph6 stream; `conj.txt` holds the conjectured values for $n = 3$–$12$.

Exhaustive over all connected graphs on 4 to 10 vertices: the maximum equals the conjectured value every time, with a unique maximiser (for $n = 10$: spread 11.0, `I?~~~~~~w`).
