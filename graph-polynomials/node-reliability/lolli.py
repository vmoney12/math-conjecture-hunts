from mpmath import mp, mpf, diff
mp.dps=50
def nrel(m,L,p):
    q=1-p
    s=(1-q**m)*q**L
    s+=sum(p*p**j*q**(L-j) for j in range(1,L+1))
    s+=q**m*sum((L-k+1)*p**k*q**(L-k) for k in range(1,L+1))
    return s
def dec_intervals(f,G=800):
    xs=[mpf(i)/G for i in range(1,G)]
    d=lambda x: diff(f,x)
    vals=[d(x) for x in xs]
    out=[];s=None
    for i in range(len(xs)-1):
        if (vals[i]>=0)!=(vals[i+1]>=0):
            a,b=xs[i],xs[i+1]
            for _ in range(60):
                mm=(a+b)/2
                if (d(mm)>=0)==(vals[i]>=0): a=mm
                else: b=mm
            r=(a+b)/2
            if vals[i]>=0: s=r
            elif s is not None: out.append((float(s),float(r),float(r-s))); s=None
    return out
import sys
# sanity: m=1 gives path P_{L+1}
print('P10 via lollipop m=1,L=9', dec_intervals(lambda p: nrel(1,9,p)))
best=[]
for m in [2,3,5,10,20,40]:
    for L in [5,10,20,40,80]:
        iv=dec_intervals(lambda p: nrel(m,L,p),400)
        mx=max([x[2] for x in iv],default=0)
        best.append((mx,m,L,iv))
        print(m,L,round(mx,5),[(round(a,4),round(b,4)) for a,b,_ in iv],flush=True)
