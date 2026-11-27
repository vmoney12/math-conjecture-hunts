\\ Check 1 (PARI): 10^k + 48247 has a divisor in {7, 11, 13, 37} for every k; period 6.
p = 48247; Q = [7, 11, 13, 37];
{
print("p prime: ", isprime(p), "; p mod 3 = ", p % 3, "; prime index n = ", primepi(p));
for(i=1, #Q, print("ord_10(", Q[i], ") = ", znorder(Mod(10, Q[i])), ", divides 6: ", 6 % znorder(Mod(10, Q[i])) == 0));
unc = 0;
for(k=0, 5, f = 0; for(i=1, #Q, if((10^k + p) % Q[i] == 0, f = Q[i]; break)); print("k = ", k, " mod 6: divisor ", f); if(!f, unc++));
print("uncovered classes: ", unc);
\\ direct check of actual numbers, k = 0..3000
bad = 0; for(k=0, 3000, N = 10^k + p; if(!(N % 7 == 0 || N % 11 == 0 || N % 13 == 0 || N % 37 == 0), bad++));
print("k = 0..3000 with no divisor in Q: ", bad);
}
\q
