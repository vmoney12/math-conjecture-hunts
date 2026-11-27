\\ Second path for A303639 in PARI: for each pair c <= d, test m = n - binomial(2c+1,c) - binomial(2d+1,d)
\\ by direct search a = 0..sqrt(m/2) with issquare(m - a^2). No factoring involved.
T = select(t -> t <= 10^10, vector(25, c, binomial(2*(c-1)+1, c-1)));
s2(m) = {if(m < 0, return(0)); for(a = 0, sqrtint(m\2), if(issquare(m - a^2), return(1))); 0};
w(n) = {my(h = 0, t = 0); for(i = 1, #T, for(j = i, #T, my(m = n - T[i] - T[j]); if(m >= 0, t++; h += s2(m)))); [h, t]};
\\ sanity: first 30 terms by full count
cnt(n) = {my(r = 0); for(i = 1, #T, for(j = i, #T, my(m = n - T[i] - T[j]); if(m >= 0, for(a = 0, sqrtint(m\2), if(issquare(m - a^2), r++))))); r};
print("first30: ", vector(30, n, cnt(n)));
print("T: ", T);
my(n = 800322180, r = w(n)); print(n, "  pairs tried: ", r[2], "  pairs that work: ", r[1]);
foreach([800322179, 800322181], n, print("  neighbour ", n, ": ", w(n)[1]));
