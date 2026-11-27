# Independent check: plain Python sieve (no primesieve), count all (k,m) with n = pi(f(k)) + pi(g(m))
import sys
def sieve_pi(X):
    b = bytearray([1])*(X+1); b[0]=0; b[1]=0
    i=2
    while i*i<=X:
        if b[i]: b[i*i::i]=bytearray(len(range(i*i,X+1,i)))
        i+=1
    pi=[0]*(X+1); c=0
    for x in range(X+1):
        c+=b[x]; pi[x]=c
    return pi
F={'T':lambda k:k*(k+1)//2,'Q':lambda k:1+k*(k+1)//2,'O':lambda k:k*(k+1)}
f,g=sys.argv[1],sys.argv[2]; ns=[int(x) for x in sys.argv[3:]]
X=int(sys.argv[-1]) # not used
N=max(ns)
# find X with pi(X) > N
X=int(N*25)  # pi(25N) > N for N >= 100
pi=sieve_pi(X)
assert pi[X]>N
for n in ns:
    sols=[]; near=[]
    k=1
    while True:
        x=F[f](k)
        if x>X: raise SystemExit("X too small")
        a=pi[x]
        if a>n: break
        m=1
        while True:
            y=F[g](m)
            if y>X: raise SystemExit("X too small g")
            b=pi[y]
            if a+b>=n:
                while a+b==n:
                    sols.append((k,m)); m+=1; b=pi[F[g](m)]
                break
            m+=1
        k+=1
    print(f,g,"n=",n,"solutions:",len(sols),sols[:5],"kmax",k-1)
