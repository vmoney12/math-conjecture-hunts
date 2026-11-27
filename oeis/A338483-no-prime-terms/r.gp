\\ A338483: a(n) = least m with exactly n smaller numbers j having d(j)=d(m).
\\ Prime p is a term iff #{m<p: d(m)=4} <= pi(p-1).
default(parisizemax, 2*10^9);
\\ 1) direct a(n) for n <= 300 by brute force
M=60000; cnt=vector(400,i,0); first=vector(301,i,0); found=0;
for(m=1,M, k=numdiv(m); c=cnt[k]; if(c<=300 && first[c+1]==0, first[c+1]=m); cnt[k]++);
\\ first[c+1] is the least m with exactly c smaller numbers of the same d -- but must be the least over all m, which is what "first time seen" gives.
print("a(1..20) = ", vector(20,n,first[n+1]));
print("prime terms among a(1..300): ", select(isprime, vector(300,n,first[n+1])));
\\ 2) C4(x) - pi(x) for x up to 10^7, and primes p with C4(p-1) <= pi(p-1)
X=10^7; c4=0; pc=0; bad=List(); mind=10^9; mindx=0;
for(x=1,X, if(isprime(x), if(c4<=pc, listput(bad,x)); pc++, if(numdiv(x)==4, c4++)); if(x>=1800 && c4-pc<mind, mind=c4-pc; mindx=x));
print("primes p <= 10^7 with C4(p-1) <= pi(p-1): ", Vec(bad));
print("min of C4(x)-pi(x) over 1800<=x<=10^7: ", mind, " at x=", mindx);
\\ 3) the analytic threshold: 1.34402 x/log x - 21 > 1.25506 x/log x
s=sum(i=1,6,1/prime(i)); print("sum 1/p, p<=13: ", s*1.);
t=2; while(!((s-1.25506)*t/log(t) > 21), t++); print("bound holds for x >= ", t, " (need x/13 >= 17 too)");
\q
