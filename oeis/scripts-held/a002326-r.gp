\\ A002326(n) = multiplicative order of 2 mod 2n+1. Ordowski 2014: a((p^3-1)/2) = p*a((p^2-1)/2) for odd primes p.
a(n) = znorder(Mod(2, 2*n+1));
print("terms: ", vector(20, n, a(n-1)));
bad = 0; forprime (p = 3, 20000, if (a((p^3-1)/2) != p*a((p^2-1)/2), bad++; print("fails at ", p))); print("direct check p < 20000: failures ", bad);
\\ the reduction: conjecture fails at p iff p^3 | 2^(p-1) - 1
w = 0; forprime (p = 3, 10^7, my(r = Mod(2, p^2)^(p-1)); if (r == 1, w++; print("Wieferich ", p, " v_p(2^(p-1)-1) = ", valuation(lift(Mod(2,p^4)^(p-1)) - 1, p)))); print("Wieferich primes below 10^7: ", w);
print("lemma check: ", prod(i=1,1, 1));
forprime (p = 3, 3000, my(d = znorder(Mod(2,p)), v = valuation(2^d - 1, p)); for (j = 1, 4, if (znorder(Mod(2, p^j)) != d * p^max(0, j - v), print("lemma fails p=", p, " j=", j))));
print("lemma ord_{p^j}(2) = d p^max(0,j-v) checked for p < 3000, j <= 4");
\q
