import math,sys
f=lambda a,b: math.sqrt(a*a+b*b+a*b)
def formula(n,k):
    p=n-k; s=k-2
    if k==2: return 2*f(1,2)+(n-3)*f(2,2)
    if p==1: return k*f(1,k)
    D=2+s//p; r=s%p; lo=p-r
    if r==0: return k*f(1,D)+(p-1)*f(D,D), 'eq'
    if lo<=r*(D-1)+2:
        return lo*(D-1)*f(1,D)+(k-lo*(D-1))*f(1,D+1)+lo*f(D,D+1)+(r-1)*f(D+1,D+1),'A'
    return k*f(1,D)+(r*(D-1)+2)*f(D,D+1)+(r-1)*f(D+1,D+1)+(p-r*D-2)*f(D,D),'B'
bad=0;tot=0
for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
    for line in open(f'tk_{n}.txt'):
        fl=line.split(); k=int(fl[3]); mn=float(fl[5])
        if k<3 or k==n-1: continue
        c,reg=formula(n,k); tot+=1
        if abs(c-mn)>1e-9: bad+=1; print('MISMATCH',n,k,reg,mn,c)
print('checked',tot,'bad',bad)
