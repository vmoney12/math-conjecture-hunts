default(parisizemax, 2000000000);
fn = "n.txt";
n = eval(readstr(fn)[1]);
Q = eval(Str("[", strjoin(strsplit(readstr("moduli.txt")[1], " "), ","), "]"));
k = #Str(n); L = 24;
{
print("n digits ", k, "; n mod 3 = ", n % 3, "; n mod 11 = ", n % 11);
bad = 0;
for(i=1, #Q, q = Q[i]; if(q != 3 && (gcd(q,90) != 1 || Mod(10,q)^L != 1), bad++; print("not periodic: ", q)));
print("periodicity failures ", bad, "; all moduli prime: ", vecmin(apply(isprime, Q)));
unc = 0; cnt = vector(#Q);
for(d=1, 9, for(m=1, L,
   R = (10^m-1)/9; N = d*R*10^(k+m) + n*10^m + d*R; f = 0;
   if(d % 2 == 0 || d == 5, next);
   for(i=1, #Q, if(N % Q[i] == 0 && N > Q[i], f = i; break));
   if(f, cnt[f]++, unc++; print("uncovered d=", d, " m=", m))));
print("uncovered cells (d in 1,3,7,9; m = 1..L): ", unc);
print("first-divisor counts: ", cnt);
}
\q
