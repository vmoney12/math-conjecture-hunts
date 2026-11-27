# Maximum Euler–Sombor index of chemical unicyclic graphs (Das–Bera open item): ALREADY SOLVED in print, our independent check agrees

Nov 26, 2026, about 1:55 AM ET.

Das–Bera (arXiv 2507.17246) list "characterizing the maximal chemical unicyclic graphs for the EUS index" as open. A later paper, "Proof of an open problem on the maximization of the Euler–Sombor index in chemical unicyclic graphs" (Chaos, Solitons & Fractals, ScienceDirect S0960077925017333), answers it, so this is already known.

Our own short argument and check, for the record. With $\mathrm{EUS}=\sum_{uv}\sqrt{d_u^2+d_v^2+d_ud_v}$, write $\sqrt{i^2+ij+j^2}=\tfrac{\sqrt3}{2}(i+j)+\delta(i,j)$ with $\delta\ge0$ and $\delta(i,i)=0$. For a chemical unicyclic graph, $M_1=4n+2n_3+6n_4$, so
$$\mathrm{EUS}=\tfrac{\sqrt3}{2}(4n+2n_3+6n_4)+\sum_e\delta(e)\le n(2\sqrt3+2\delta_{24})+a\,n_4+b\,n_3,$$
with $a=3\sqrt3+2\delta_{14}-6\delta_{24}\approx5.129$ and $b=\sqrt3+\delta_{14}-4\delta_{24}+3\delta_{34}\approx1.665$ (pendant edges bounded by $\delta_{14}$, other unequal-degree edges charged to their degree-2 or degree-3 end). Since $2n_3+3n_4\le n$ and $a>1.5b$, the maximum is:
- $n=3k$: $k(2\sqrt{21}+4\sqrt3)$, exactly the graphs with all degrees 1 or 4;
- $n=3k+1$: $2k\sqrt{21}+4\sqrt7+4\sqrt3(k-1)$, degrees 1 and 4 plus one degree-2 vertex with both neighbours of degree 4;
- $n=3k+2$, $k\ge3$: $(2k+1)\sqrt{21}+3\sqrt{37}+4\sqrt3(k-2)$, degrees 1 and 4 plus one degree-3 vertex with three degree-4 neighbours.

`check_9_18.txt`: every chemical unicyclic graph $9\le n\le18$ (1,158,502 at $n=18$); the maximum equals the formula and the maximisers are exactly the graphs described.
