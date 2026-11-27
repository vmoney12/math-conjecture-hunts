# Milovanović–Milovanović–Ali–Matejić Conj 3.1: sum_v sqrt((d_v+1)^2+(n-1)^2) <= m sqrt((n-1)^2+4) + sqrt((n-1)^2+(m+1)^2) + (n-m-1) sqrt((n-1)^2+1)
# for every n-vertex graph with m edges, 6 <= m <= n-1; equality iff S_{m+1} is a component. LHS depends only on degrees.
import math, sys
def partitions(total, maxpart):
    # partitions of total into parts <= maxpart, nonincreasing
    def rec(t, mx, pre):
        if t==0: yield pre; return
        for p in range(min(t,mx),0,-1):
            yield from rec(t-p,p,pre+[p])
    yield from rec(total,maxpart,[])
def graphical(d):
    d=sorted(d,reverse=True); s=0; n=len(d)
    if sum(d)%2: return False
    for k in range(1,n+1):
        s+=d[k-1]; rhs=k*(k-1)+sum(min(x,k) for x in d[k:])
        if s>rhs: return False
    return True
if __name__=="__main__":
    M=int(sys.argv[1]); worst=[]
    for m in range(6,M+1):
        star=[m]+[1]*m
        best=(-1e18,None,None)
        cnt=0
        for d in partitions(2*m,m):
            if d==star or not graphical(d): continue
            cnt+=1
            k=len(d)
            for n in list(range(max(k,m+1),max(k,m+1)+40))+[3*m,10*m,100*m]:
                c=n-1
                lhs=sum(math.sqrt((x+1)**2+c*c) for x in d)+(n-k)*math.sqrt(1+c*c)
                rhs=m*math.sqrt(c*c+4)+math.sqrt(c*c+(m+1)**2)+(n-m-1)*math.sqrt(c*c+1)
                if lhs-rhs>best[0]: best=(lhs-rhs,n,tuple(d))
        print('m',m,'nonstar graphical sequences',cnt,'max LHS-RHS %.6e at n=%d'%(best[0],best[1]),'seq',best[2][:12],flush=True)
