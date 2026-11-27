# Siegl (arXiv 2509.02841) Conj 1.3: for (3+1)-free P, #strongST_P(lam) <= c^P_lam (e-coefficient of X_inc(P)).
# P-tableau (English): columns strict P-chains top to bottom; rows: never T[i][j] >_P T[i][j+1].
# Strong: for adjacent columns, every connected component of inc(P) on their union has
# (#right-column entries) <= (#left-column entries).
import sys, itertools
from math import factorial
def parse_d6(s):
    s=s.strip(); assert s[0]=='&'; n=ord(s[1])-63; bits=[]
    for ch in s[2:]:
        v=ord(ch)-63
        for k in range(5,-1,-1): bits.append(v>>k&1)
    lt=[[False]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if bits[i*n+j]: lt[i][j]=True
    for k in range(n):
        for i in range(n):
            if lt[i][k]:
                for j in range(n):
                    if lt[k][j]: lt[i][j]=True
    return n,lt
def is31free(n,lt):
    inc=lambda a,b: a!=b and not lt[a][b] and not lt[b][a]
    for a,b,c in itertools.permutations(range(n),3):
        if lt[a][b] and lt[b][c]:
            for d in range(n):
                if d not in (a,b,c) and inc(d,a) and inc(d,b) and inc(d,c): return False
    return True
def is22free(n,lt):
    for a,b,c,d in itertools.permutations(range(n),4):
        if lt[a][b] and lt[c][d] and not (lt[a][d] or lt[d][a] or lt[c][b] or lt[b][c] or lt[a][c] or lt[c][a] or lt[b][d] or lt[d][b]): return False
    return True
def g6_inc(n,lt):
    bits=[]
    for j in range(1,n):
        for i in range(j): bits.append(0 if (lt[i][j] or lt[j][i]) else 1)
    while len(bits)%6: bits.append(0)
    s=chr(63+n)
    for q in range(0,len(bits),6):
        v=0
        for b in bits[q:q+6]: v=2*v+b
        s+=chr(63+v)
    return s
def partitions(n,mx=None):
    if mx is None: mx=n
    if n==0: yield (); return
    for k in range(min(n,mx),0,-1):
        for r in partitions(n-k,k): yield (k,)+r
def conj(lam): return tuple(sum(1 for x in lam if x>j) for j in range(lam[0])) if lam else ()
def strong_ok(n,lt,L,R):
    inc=lambda a,b: not lt[a][b] and not lt[b][a]
    elems=L+R; side={x:0 for x in L}; side.update({x:1 for x in R})
    seen=set()
    for s0 in elems:
        if s0 in seen: continue
        comp=[s0]; seen.add(s0); st=[s0]
        while st:
            u=st.pop()
            for v in elems:
                if v not in seen and side[v]!=side[u] and inc(u,v): seen.add(v); comp.append(v); st.append(v)
        if sum(side[x] for x in comp)>sum(1-side[x] for x in comp): return False
    return True
def count(n,lt,lam):
    cols=conj(lam)  # column lengths
    total=[0,0]  # [all standard P-tableaux, strong ones]
    used=[False]*n; T=[]  # T: list of columns
    def fillcol(j,col,isstrongsofar):
        i=len(col)
        if i==cols[j]:
            ok=isstrongsofar and (j==0 or strong_ok(n,lt,T[j-1],col))
            T.append(col[:])
            if j+1==len(cols):
                total[0]+=1; total[1]+=ok
            else: fillcol(j+1,[],ok)
            T.pop(); return
        for x in range(n):
            if used[x]: continue
            if i>0 and not lt[col[i-1]][x]: continue
            if j>0 and lt[x][T[j-1][i]]: continue   # row: left entry must not be >_P x
            used[x]=True; col.append(x); fillcol(j,col,isstrongsofar); col.pop(); used[x]=False
    fillcol(0,[],True)
    return total
if __name__=='__main__':
    # worked example: P_m, m=(0,0,1,1,3,4,5): i<j iff i<=m(j)
    m=[0,0,1,1,3,4,5]; n=7
    lt=[[ (i+1)<=m[j] for j in range(n)] for i in range(n)]
    print('example (3,2,2): [all P-tableaux, strong] =',count(n,lt,(3,2,2)))
