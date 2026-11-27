\\ A110408: N_j(n) = rev(n) written j times, then n  (j >= 1).  Checks a(n) = 0 for n = 119 and the other
\\ non-palindromic 3-digit n < 1000 (last digit 1,3,7,9, 3 not dividing n) that share a factor with 1001.
rev(n) = fromdigits(Vecrev(digits(n)));
N(n, j) = my(d = #digits(n), x = 10^d, r = rev(n)); r * x * (x^j - 1) / (x - 1) + n;
{ \\ formula vs digit strings, and the page's terms for n = 17, 31
  for(j = 1, 5, if(N(119, j) != eval(concat(concat(vector(j, i, "911")), "119")), error("digits")));
  if(N(17, 3) != 71717117 || N(31, 3) != 13131331 || !isprime(71717117), error("page"));
  for(j = 1, 3000, my(M = N(119, j)); if(j % 2, if(M % 11, error("odd ", j)), if(M % 7, error("even ", j))));
  print("n = 119: 11 | N_j for odd j and 7 | N_j for even j, j = 1..3000");
  print("N_1 = ", factor(N(119, 1)), ",  N_2 = ", factor(N(119, 2)));
  L = List();
  forstep(n = 101, 999, 2, if(n % 5 == 0 || n % 3 == 0 || rev(n) == n || gcd(n, 1001) == 1, next);
    for(j = 1, 400, my(M = N(n, j)); if(j % 2, if(M % 11, error(n, " odd ", j)), if(gcd(M, gcd(n, 1001)) == 1, error(n, " even ", j))));
    listput(L, n));
  print(#L, " such n below 1000, each checked for j = 1..400; the first: ", vector(12, i, L[i])); }
\q
