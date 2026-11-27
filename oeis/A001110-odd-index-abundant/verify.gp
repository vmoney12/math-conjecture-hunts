\\ A001110(n) = s_n^2, s_n = A001109(n): s_0 = 0, s_1 = 1, s_{k+1} = 6 s_k - s_{k-1}.
\\ Lower bound for sigma(a(n))/a(n) from the primes p < B dividing s_n (exact rational arithmetic).
default(parisizemax, 2000000000);
s(n) = ([6, -1; 1, 0]^(n-1))[1, 1];
{
if(vector(5, k, s(k)^2) != [1, 36, 1225, 41616, 1413721], error("recurrence"));
n = 51975; B = 200000;
sn = s(n); lb = 1; used = 0;
forprime(p = 2, B, e = valuation(sn, p); if(e > 0, E = 2*e; lb *= (p^(E+1) - 1)/((p - 1)*p^E); used++));
print("n = ", n, ", a(n) has ", #digits(sn^2), " digits, odd: ", sn % 2 == 1);
print(used, " primes below ", B, " divide a(n); sigma(a(n))/a(n) >= ", lb*1., "  (> 2: ", lb > 2, ")");
\\ also the rank criterion: p | s_n iff r(p) | 2n, with r(p) the least k with p | Pell(k)
bad = 0;
forprime(p = 3, 20000, a = 0; b = 1; r = 1; while(b % p, t = (2*b + a) % p; a = b; b = t; r++); if((sn % p == 0) != ((2*n) % r == 0), bad++));
print("rank criterion vs direct division, primes 3..20000: mismatches = ", bad);
}
\q
