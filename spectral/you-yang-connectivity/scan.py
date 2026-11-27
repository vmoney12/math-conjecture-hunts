import numpy as np
def b(n,k,al):
    r=np.sqrt((k-2*n)**2+16*(k-n+1))
    return k*(n-2.)**al+(n-k-2)*(n-3.)**al+(n-2+k/2+r/2)**al+(n-2+k/2-r/2)**al
def Kst(s,t,al): return (s+t)**al+(s-1)*t**al+(t-1)*s**al
als=np.concatenate([-np.logspace(-4,0,41)])
for n in range(4,41):
    out=[]
    for k in range(1,n-1):
        worst=None
        for al in als:
            best=min(Kst(s,n-s,al) for s in range(1,k+1))
            if best<b(n,k,al)-1e-12: worst=al if worst is None else min(worst,al)
        out.append(f"k{k}:{'-' if worst is None else f'{worst:.4f}'}")
    print(n,' '.join(out))
