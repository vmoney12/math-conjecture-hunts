# Upper bound on W(T) for a tree of order n and diameter <= d (via e_j <= min(n-2j+1, max(d-2, n-3j+2)), j>=2)
import sys
def Wbound(n,d):
    s=(n-1)*(n-1)
    for j in range(2,n//2+1):
        c=n-2*j+1
        if c<=0: break
        e=min(c,max(d-2,n-3*j+2)); e=max(e,0)
        s+=c*e
    return s
n=int(sys.argv[1]); WP=(n+1)*n*(n-1)//6
print("W(P_n)=",WP, "check bound(d=n-1)=",Wbound(n,n-1))
for d in range(n-1,n-16,-1): print(d, Wbound(n,d), WP-Wbound(n,d))
