import sys
def spider(legs):
    E=[]; c=1
    for L in legs:
        prev=0
        for _ in range(L): E.append((prev,c)); prev=c; c+=1
    return c,E
n=int(sys.argv[1]); a0=int(sys.argv[2]); w=int(sys.argv[3])
for a in range(max(1,a0-w),a0+w+1):
    if (n-1-a)%2: continue
    b=(n-1-a)//2
    N,E=spider([1]*a+[2]*b); assert N==n
    print("E",n,a,b,0," ".join(f"{u} {v}" for u,v in E))
