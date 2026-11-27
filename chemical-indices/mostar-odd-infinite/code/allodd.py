# Explicit family: every odd p >= 7 is the Mostar index of infinitely many graphs.
# Levels 0..L-1 on a cycle (L = 2 mod 4), consecutive levels completely joined.
# Base: K2 on even levels, K1 on odd levels. Level 0 -> K1, level L-1 -> K2;
# if p = 3 mod 4, level L-2 -> 2K1; then k = (p-9)//4 or (p-7)//4 extra levels 2,4,...,2k -> 2K1.
import sys, networkx as nx
sys.path.insert(0,"."); from build import build, mostar_def
def seq_for(p,L):
    assert p%2==1 and p>=7 and L%4==2
    k=(p-7)//4 if p%4==3 else (p-9)//4
    m=L//2; assert m>=2*k+3, "cycle too short"
    seq=["K2" if h%2==0 else "1" for h in range(L)]
    seq[0]="1"; seq[L-1]="K2"
    if p%4==3: seq[L-2]="2K1"
    for q in range(2,2*k+1,2): seq[q]="2K1"
    return seq
def smallest_L(p):
    k=(p-7)//4 if p%4==3 else (p-9)//4
    L=6
    while L//2<2*k+3: L+=4
    return L
if __name__=="__main__":
    P=int(sys.argv[1]); out=open(sys.argv[2],"w"); bad=0; tot=0
    for p in range(7,P+1,2):
        L0=smallest_L(p)
        for L in (L0,L0+4,L0+8,L0+20):
            G=build(seq_for(p,L)); mo=mostar_def(G); tot+=1
            ok= mo==p; bad+= not ok
            out.write(f"p={p} L={L} n={G.number_of_nodes()} m={G.number_of_edges()} Mo={mo} {'OK' if ok else 'FAIL'} {nx.to_graph6_bytes(G,header=False).decode().strip()}\n")
    print("graphs",tot,"failures",bad)
