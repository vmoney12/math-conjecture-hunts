from mpmath import mp, mpf, findroot
mp.dps=60
def nrel_d(n,p):
    # derivative of sum_{k=1}^n (n-k+1) p^k (1-p)^(n-k)
    s=mpf(0)
    for k in range(1,n+1):
        a=n-k+1
        s+=a*(k*p**(k-1)*(1-p)**(n-k) - (n-k)*p**k*(1-p)**(n-k-1) if n-k>0 else k*p**(k-1))
    return s
def intervals(n,G=2000):
    xs=[mpf(i)/G for i in range(1,G)]
    vals=[nrel_d(n,x) for x in xs]
    roots=[]
    for i in range(len(xs)-1):
        if (vals[i]>=0)!=(vals[i+1]>=0):
            a,b=xs[i],xs[i+1]
            for _ in range(80):
                m=(a+b)/2
                if (nrel_d(n,m)>=0)==(vals[i]>=0): a=m
                else: b=m
            roots.append(((a+b)/2, 'down' if vals[i]>=0 else 'up'))
    return roots
for n in [6,8,10,12,15,20,25,30,40,50,60,80,100]:
    r=intervals(n, 1000 if n<60 else 600)
    s=None; L=[]
    for x,kind in r:
        if kind=='down': s=x
        elif s is not None: L.append((s,x,x-s)); s=None
    print(n, [(float(a),float(b),float(l)) for a,b,l in L])
