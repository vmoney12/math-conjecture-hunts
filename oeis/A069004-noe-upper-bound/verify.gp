\\ A069004: a(n) = #{1 <= s < n : n^2 + s^2 prime}. Noe (2007): pi(n) >= a(n) >= pi(n)/5 for n > 1.
\\ Checks the page's first terms, then a(n) and pi(n) for the counterexamples (isprime is a proof for these sizes).
a(n) = my(c = 0, n2 = n^2); for(s = 1, n - 1, if(isprime(n2 + s^2), c++)); c;
{ if(vector(25, n, a(n)) != [0,1,1,1,2,2,1,3,1,4,2,1,4,3,3,3,4,3,4,6,2,4,5,3,7], error("data mismatch"));
foreach([512720, 544765, 640900, 801125, 1185665], n,
  my(an = a(n), pn = primepi(n));
  print(n, " = ", factor(n), ":  a(n) = ", an, ",  pi(n) = ", pn, ",  a(n) > pi(n): ", an > pn)); }
\q
