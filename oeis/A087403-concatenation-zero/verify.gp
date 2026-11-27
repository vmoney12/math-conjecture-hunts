\\ A087403: N_j(n) = 10 * (n written j times) + 1, j >= 1.  a(n) = 0 means every N_j(n) is composite.
\\ Checks a(360) = 0, a(1010) = 0 and a(104040) = 0 for j <= 2000, plus the identities behind the proofs.
N(n, j) = my(x = 10^#digits(n)); 10 * n * (x^j - 1) / (x - 1) + 1;
{ \\ the formula matches the page's first terms: a(1) = 11, a(2) = 2221, a(3) = 31, a(10) = 101
  if(N(2, 3) != 2221 || N(1, 1) != 11 || N(10, 1) != 101 || !isprime(2221), error("formula"));
  for(j = 1, 6, if(N(360, j) != eval(concat(concat(vector(j, i, "360")), "1")), error("digits")));
  \\ n = 360: 999 N_j = 3600 * 1000^j - 2601; odd j: 13 | N_j; even j: difference of squares
  if(Mod(1000, 13) != -1 || (3600 + 2601) % 13, error("13"));
  for(j = 1, 2000, my(M = N(360, j));
    if(999 * M != 3600 * 1000^j - 2601, error("360 identity ", j));
    if(j % 2, if(M % 13 || M == 13, error("360 odd ", j)),
      my(A = 60 * 1000^(j/2) - 51, B = 60 * 1000^(j/2) + 51);
      if(A * B != 999 * M || A <= 999, error("360 even ", j))));
  print("a(360) = 0: checked j = 1..2000. N_1 = ", factor(N(360,1)), ", N_2 = ", factor(N(360,2)));
  \\ n = 1010: N_j = (10^(4j+2) - 1)/99 = R(2j+1) * (10^(2j+1) + 1)/11
  for(j = 1, 2000, my(M = N(1010, j), R = (10^(2*j+1) - 1)/9, S = (10^(2*j+1) + 1)/11);
    if(M != R * S || R < 2 || S < 2, error("1010 ", j)));
  print("a(1010) = 0: checked j = 1..2000. N_1 = ", factor(N(1010,1)));
  \\ n = 104040: 999999 N_j = (1020 * 1000^j - 201)(1020 * 1000^j + 201)
  for(j = 1, 2000, my(M = N(104040, j), A = 1020 * 1000^j - 201, B = 1020 * 1000^j + 201);
    if(999999 * M != A * B || A <= 999999, error("104040 ", j)));
  print("a(104040) = 0: checked j = 1..2000. N_1 = ", factor(N(104040,1))); }
\q
