import sys
TY={"1":(1,0),"K2":(2,1),"2K1":(2,2)}
def parse(tok):
    tok=tok.rstrip("v^")
    if tok in TY: return TY[tok]
    w,r=tok[1:].split("."); w=int(w); r=int(r); return (w,2*(w-1)-r)
TYB={"1":(1,0),"K2":(2,1),"2K1":(2,2),"K3":(3,2),"3K1":(3,4),"K4":(4,3),"C4":(4,4),"2K2":(4,5),"4K1":(4,6),"K5":(5,4),"C5":(5,6),"5K1":(5,8)}
def build(base,A,B,L):
    P=len(base); m=(L-1)//2
    lv=[TYB[base[(h+1)%P]] for h in range(L)]
    for i,t in enumerate(A): lv[i]=parse(t)
    for i,t in enumerate(B): lv[(m+i)%L]=parse(t)
    return lv
def mo(lv):
    L=len(lv); w=[a for a,b in lv]; s=[b for a,b in lv]
    D=lambda a,b: min(abs(a-b),L-abs(a-b))
    T=[sum(w[j]*D(h,j) for j in range(L))+s[h] for h in range(L)]
    return sum(w[h]*w[(h+1)%L]*abs(T[h]-T[(h+1)%L]) for h in range(L)), sum(w), T
if __name__=="__main__":
    base=sys.argv[1].split(); A=sys.argv[2].split(); B=sys.argv[3].split(); P=len(base)
    for L in range(P*3,P*60,P):
        if L%2==0: continue
        if L< 2*(len(A)+len(B))+2: continue
        M,n,T=mo(build(base,A,B,L)); print(L,n,M)
