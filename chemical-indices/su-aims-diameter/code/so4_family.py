# Su, AIMS Math 11(2) (2026) 4985-5005, Thm 3.2 / Thm 4.3, fourth Sombor index f = (pi/2)*((x^2+y^2)/(x+y))^2.
# Claim: over unicyclic graphs with n >= 5 vertices and diameter 3, the maximum is C*_n = C_n(n-4,1,0) (triangle).
# Alternative H_n: 4-cycle a-b-c-d-a with n-4 pendant vertices at a (diameter 3). Exact check: both values are (pi/2)*rational.
from fractions import Fraction as Fr
import networkx as nx, mpmath as mp
mp.mp.dps=50
q2=lambda x,y: Fr(x*x+y*y,x+y)**2          # f/(pi/2)
def val(G): return sum(q2(G.degree(u),G.degree(v)) for u,v in G.edges())
def Cstar(n):
    G=nx.cycle_graph(3); c=3
    for _ in range(n-4): G.add_edge(0,c); c+=1
    G.add_edge(1,c); return G
def H(n):
    G=nx.cycle_graph(4); c=4
    for _ in range(n-4): G.add_edge(0,c); c+=1
    return G
first=None
for n in range(5,2001):
    A,B=Cstar(n),H(n)
    for G in (A,B): assert G.number_of_nodes()==n and G.number_of_edges()==n and nx.is_connected(G) and nx.diameter(G)==3
    # closed formula from the paper for C*_n, as a check of the build
    D=n-2; formula=(n-4)*q2(1,D)+q2(2,D)+q2(3,D)+q2(2,3)+q2(1,3)
    assert val(A)==formula
    gap=val(B)-val(A)
    if n<=16 or n in (50,100,1000,2000): print(n, 'H_n - C*_n = (pi/2) *',gap,'=',mp.nstr(mp.pi/2*mp.mpf(gap.numerator)/gap.denominator,12))
    if gap>0 and first is None: first=n
    if n>=13: assert gap>0
print('H_n beats C*_n for every n from',first,'to 2000; never before',first)
nx.write_graph6(H(13),'so4_H13.g6',header=False); nx.write_graph6(Cstar(13),'so4_Cstar13.g6',header=False)
# hypothesis (i) of Thm 3.2 on integer degrees: f strictly increasing in x
print('hypothesis (i) fails on integers, e.g. f(1,4) vs f(2,4):',q2(1,4),'>',q2(2,4), q2(1,4)>q2(2,4))
