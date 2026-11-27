\\ Second path for A302984, PARI: for each pair (z,w), test m = n - 2^z - 5*2^w with PARI's own
\\ binary-form solver qfbsolve(Qfb(1,0,2), m, 3) (flag 3: all solutions, primitive or not).
r2(m)= if(m==0, 1, #qfbsolve(Qfb(1,0,2), m, 3) > 0);
cnt(n)={my(t=0,a,b); a=1; while(a+5<=n, b=5; while(a+b<=n, t+=r2(n-a-b); b*=2); a*=2); t}
\\ exact count of (x,y,z,w) for small n, to compare with the OEIS DATA
full(n)={my(t=0,a,b,m); a=1; while(a+5<=n, b=5; while(a+b<=n, m=n-a-b; for(y=0,sqrtint(m\2), if(issquare(m-2*y^2), t++)); b*=2); a*=2); t}
print("first30: ", vector(30,k,full(k)));
{foreach([4375339279, 6285378879, 8525602079, 9731038079], n, print(n, " pairs that work for n-1, n, n+1: ", [cnt(n-1), cnt(n), cnt(n+1)]));}
