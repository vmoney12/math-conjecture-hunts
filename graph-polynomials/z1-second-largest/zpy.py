def zz(par):  # par: list, par[i] = parent (1-indexed) of vertex i+1, root 0
    n=len(par); ch=[[] for _ in range(n)]
    for i in range(1,n): ch[par[i]-1].append(i)
    def mul(x,y): return (x[0]*y[0], x[0]*y[1]+x[1]*y[0])
    def add(x,y): return (x[0]+y[0],x[1]+y[1])
    def sh(x): return (0,x[0])
    f={}
    order=[0]; 
    for v in order: order.extend(ch[v])
    for v in reversed(order):
        F0,F1,F2=(1,0),(0,0),(0,0)
        for c in ch[v]:
            W0=add(add(f[c][0],f[c][1]),sh(f[c][2])); W1=add(f[c][0],sh(f[c][1]))
            F0,F1,F2=mul(F0,W0),add(mul(F1,W0),mul(F0,W1)),add(mul(F2,W0),mul(F1,W1))
        f[v]=(F0,F1,F2)
    T=add(add(f[0][0],f[0][1]),sh(f[0][2])); return T
def spider(legs):
    par=[0]; v=1
    for L in legs:
        prev=1
        for _ in range(L): par.append(prev); v+=1; prev=v
    return par
