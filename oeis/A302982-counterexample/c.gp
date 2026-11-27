\\ Second path for A302982: loop over w, z, then x, and test whether (m - x^2)/5 is a perfect square.
cnt(n)={my(t=0,m,r,a,b); b=3; while(b<=n, a=1; while(a+b<=n, m=n-a-b;
   for(x=0,sqrtint(m), r=m-x^2; if(r%5==0 && issquare(r/5), t++)); a*=2); b*=2); t}
print("first30: ",vector(30,k,cnt(k)));
{foreach([558556427,640123571,683305451],n, print(n," ",[cnt(n-1),cnt(n),cnt(n+1)]));}
\\ Also show why: for each power pair, the remainder has a prime factor that x^2+5y^2 rules out
{n=558556427; bad=0; b=3; while(b<=n, a=1; while(a+b<=n, m=n-a-b; if(m%5==2||m%5==3, bad++); a*=2); b*=2); print("pairs where n - 2^z - 3*2^w is 2 or 3 mod 5: ",bad);}
