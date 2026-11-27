\\ A049473 second path (PARI): a(n)=round(n/sqrt(2)); s(M)=zetahurwitz(3,M+1). Check both parts for n<=N.
default(realprecision, 60);
N = 20000; bad1 = 0; badB = 0;
s(M) = zetahurwitz(3, M+1);
for(n=1, N, R = round(n/sqrt(2)); t = 1/n^2; if(!(s(R) < t && t < s(R-1)), bad1++; print("FAIL n=",n)));
print("part 1 failures for n<=", N, ": ", bad1);
\\ part 2: d(j) = a(j+1)-a(j); ones exactly at floor((k+1/2)sqrt 2), zeros at floor((k+1/2)(2+sqrt 2))
A1 = Set(vector(N, k, floor((k-1/2)*sqrt(2)))); A0 = Set(vector(N, k, floor((k-1/2)*(2+sqrt(2)))));
for(j=0, N, d = round((j+1)/sqrt(2)) - round(j/sqrt(2)); if(d==1, if(!setsearch(A1,j), badB++), if(d==0, if(!setsearch(A0,j), badB++), badB++)));
print("part 2 mismatches for j<=", N, ": ", badB, "   A001953 start ", A1[1..10], "  A001954 start ", A0[1..10]);
\\ smallest margins over Pell n: (s(R-1)-1/n^2)*n^6 -> 1/3
m=1; n=1; for(i=1,14, R=round(n/sqrt(2)); print1(precision((s(R-1)-1/n^2)*n^6, 10), " "); [m,n]=[3*m+4*n, 2*m+3*n]); print();
\q
