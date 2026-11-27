B={"1":(1,0),"K2":(2,1),"2K1":(2,2),"K3":(3,2),"3K1":(3,4)}
def mo_cycle(seq):
    L=len(seq); w=[B[x][0] for x in seq]; s=[B[x][1] for x in seq]
    D=lambda a,b: min(abs(a-b),L-abs(a-b))
    T=[sum(w[j]*D(h,j) for j in range(L))+s[h] for h in range(L)]
    return sum(w[h]*w[(h+1)%L]*abs(T[h]-T[(h+1)%L]) for h in range(L)), sum(w), T
