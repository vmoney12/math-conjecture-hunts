# Independent check for A263020: a(n) = #{(k,m): k,m>0, n = pi(k(k+1)/2) + pi(m(3m-1)/2)}. Own sieve; full a(n) array for n <= N.
import math
N=1_000_000
X=15_700_000
half=X//2; s=bytearray([1])*half; s[0]=0
for i in range(1,(math.isqrt(X)-1)//2+1):
    if s[i]:
        p=2*i+1; st=p*p//2; s[st::p]=bytes(len(range(st,half,p)))
# prefix pi over odd indices via cumulative counting at sorted points
def pis(points):
    out={}; c=0; idx=0
    for x in sorted(set(points)):
        if x<2: out[x]=0; continue
        j=(x-1)//2; c+=s[idx:j+1].count(1); idx=j+1; out[x]=c+1
    return out
Ts=[k*(k+1)//2 for k in range(1,5600)]; Ps=[m*(3*m-1)//2 for m in range(1,3230)]
assert Ts[-1]<X and Ps[-1]<X
pi=pis(Ts+Ps); assert pi[Ts[-1]]>N and pi[Ps[-1]]>N
assert pi[10**6]==78498 if 10**6 in pi else True
A=[pi[t] for t in Ts if pi[t]<=N]; B=[pi[p] for p in Ps if pi[p]<=N]
cnt=[0]*(N+1)
for a in A:
    for b in B:
        if a+b>N: break
        cnt[a+b]+=1
print("first30",cnt[1:31])
ones=[n for n in range(2,N+1) if cnt[n]==1]; zeros=[n for n in range(2,N+1) if cnt[n]==0]
print("ones",ones); print("zeros",zeros)
# show the unique pairs for the ones above 99868
Tk={}; 
for k,t in enumerate(Ts,1): Tk.setdefault(pi[t],[]).append(k)
Pm={}
for m,p in enumerate(Ps,1): Pm.setdefault(pi[p],[]).append(m)
for n in [x for x in ones if x>99868]:
    prs=[(k,m) for a,ks in Tk.items() if a<=n for k in ks for m in Pm.get(n-a,[])]
    (k,m),=prs
    T=k*(k+1)//2; P=m*(3*m-1)//2
    print(f"a({n}) = 1: k={k}, m={m}: pi({T}) + pi({P}) = {pi[T]} + {pi[P]}")
