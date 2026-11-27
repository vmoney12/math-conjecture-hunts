# print graph6 of every indifference graph G(d) on n vertices (Hessenberg functions h: i<j adjacent iff j<=h[i])
import sys
n=int(sys.argv[1])
def g6(adj):
    bits=[]
    for j in range(1,n):
        for i in range(j): bits.append(1 if adj[i][j] else 0)
    while len(bits)%6: bits.append(0)
    s=chr(63+n)
    for q in range(0,len(bits),6):
        v=0
        for b in bits[q:q+6]: v=2*v+b
        s+=chr(63+v)
    return s
def rec(i,lo,h):
    if i==n:
        adj=[[0]*n for _ in range(n)]
        for a in range(n):
            for b in range(a+1,h[a]+1): adj[a][b]=adj[b][a]=1
        print(g6(adj)+" "+",".join(map(str,h))); return
    for v in range(max(lo,i),n): rec(i+1,v,h+[v])
rec(0,0,[])
