\\ A103311: g.f. x*(1-x)^2/(1-3x+4x^2-2x^3+x^4). Claim: |a(n)| is a Fibonacci number.
P = x^4 - 3*x^3 + 4*x^2 - 2*x + 1;
Q = x^10 + 11*x^5 - 1;
print("Q mod P = ", Q % P, "   Q/P = ", Q \ P);
print("factor P: ", factor(P));
N = 2000;
a = Vec(x*(1-x)^2/(1-3*x+4*x^2-2*x^3+x^4) + O(x^(N+1)));   \\ a[i] = a(i-1), a(0)=0 is dropped by Vec? check
a = concat([0], a); a = a[1..N+1];
u(n) = { if(n < 4, return([0,1,1,0][n+1])); my(k=(n-4)\5, j=(n-4)%5); (-1)^(k+1) * [fibonacci(5*k+3), fibonacci(5*k+5), fibonacci(5*k+6), fibonacci(5*k+6), 0][j+1]; }
bad = 0; for(n=0, N, if(a[n+1] != u(n), bad++));
print("first 15 a: ", a[1..15]);
print("mismatches between g.f. and block formula for n<=", N, ": ", bad);
\\ second path: recurrence directly, and Fibonacci check by perfect-square test 5m^2+-4
r = vector(N+1); r[1]=0; r[2]=1; r[3]=1; r[4]=0;
for(n=4, N, r[n+1] = 3*r[n] - 4*r[n-1] + 2*r[n-2] - r[n-3]);
isfib(m) = m=abs(m); m==0 || issquare(5*m^2+4) || issquare(5*m^2-4);
nf = 0; for(n=0, N, if(!isfib(r[n+1]), nf++));
print("recurrence == g.f.: ", r == a, " ; non-Fibonacci |a(n)| for n<=", N, ": ", nf);
\\ u satisfies u(n+10) = -11 u(n+5) + u(n) for n >= 4 and also at n=0..3?
bu = 0; for(n=0, N-10, if(u(n+10) != -11*u(n+5) + u(n), bu++)); print("u fails Q-recurrence at ", bu, " places");
\q
