# exact closed form for W(L(D(a,b,l))): K_a, K_b, path with l edges joining u in K_a to v in K_b; n = a+b+l-1
from math import comb
def clique_part(a):
    N=comb(a,2); T=comb(N,2); S=a*comb(a-1,2); return S+2*(T-S)
def WLd(a,b,l):
    a1,a0=a-1,comb(a-1,2); b1,b0=b-1,comb(b-1,2)
    W=clique_part(a)+clique_part(b)
    for j in range(1,l+1):
        W+=a1*j+a0*(j+1)            # A edges vs path edge e_j
        W+=b1*(l-j+1)+b0*(l-j+2)    # B edges vs e_j
    W+=sum(j-i for i in range(1,l+1) for j in range(i+1,l+1))
    W+=a1*b1*(l+1)+(a1*b0+a0*b1)*(l+2)+a0*b0*(l+3)
    return W
def kn(n):
    N=comb(n,2); E=N*(n-2); return E+2*(comb(N,2)-E)
if __name__=='__main__':
    import sys
    # check against networkx BFS
    import networkx as nx
    from dumb import dumbbell, WL
    for a in range(1,7):
        for b in range(a,7):
            for l in range(1,6):
                G=dumbbell(a,b,l)
                if G.number_of_edges()<2: continue
                assert WL(G)==WLd(a,b,l),(a,b,l,WL(G),WLd(a,b,l))
    print('closed form matches BFS on 1<=a<=b<=6, 1<=l<=5')
    prev=None
    for n in range(3,int(sys.argv[1])+1):
        best=max((WLd(a,n-a-l+1,l),a,n-a-l+1,l) for l in range(1,n) for a in range(1,n) if n-a-l+1>=a)
        win='K_n' if kn(n)>best[0] else ('tie' if kn(n)==best[0] else 'dumbbell')
        if win!=prev or n%25==0: print(n,'K_n',kn(n),'best dumbbell',best,win)
        prev=win
