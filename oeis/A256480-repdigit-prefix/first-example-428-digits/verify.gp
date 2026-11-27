default(parisizemax, 4000000000);
n = eval(readstr("n.txt")[1]);
Q = concat([3], eval(Str("[", strjoin(strsplit(readstr("moduli.txt")[1], " "), ","), "]")));
k = #Str(n); L = 720;
print("n digits ", k, "  n mod 10 = ", n % 10, "  gcd(n,10) = ", gcd(n,10));
{
bad = 0;
for(i=2, #Q, q = Q[i]; if(gcd(q,90) != 1 || Mod(10,q)^L != 1, bad++; print("not periodic: ", q)));
print("moduli ", #Q, ", periodicity failures ", bad, ", max modulus digits ", vecmax(apply(x->#Str(x), Q)));
unc = 0; cnt = vector(#Q);
for(d=1, 9, for(m=1, L,
   N = d*(10^m-1)/9*10^k + n; f = 0;
   for(i=1, #Q, if(N % Q[i] == 0 && N > Q[i], f = i; break));
   if(f, cnt[f]++, unc++; print("uncovered d=", d, " m=", m))));
print("uncovered cells: ", unc);
print("first-divisor counts: ", cnt);
}
\q
