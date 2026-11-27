import sys
# spiders with a legs of length 1, b of length 2, t of length 3: "E n a b t edges"
def spider(legs):
    E=[]; c=1
    for L in legs:
        prev=0
        for _ in range(L): E.append((prev,c)); prev=c; c+=1
    return c,E
n=int(sys.argv[1]); maxt=int(sys.argv[2]) if len(sys.argv)>2 else 10**9
for t in range(0,min(maxt,(n-1)//3)+1):
    for b in range(0,(n-1-3*t)//2+1):
        a=n-1-2*b-3*t
        if a+b+t<1: continue
        N,E=spider([1]*a+[2]*b+[3]*t); assert N==n
        print("E",n,a,b,t," ".join(f"{u} {v}" for u,v in E))
