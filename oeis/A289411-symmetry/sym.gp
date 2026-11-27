s(j) = sign(sumdigits(5*j) - sumdigits(j));
a(n) = sum(j = 0, n, s(j));
{ for (k = 1, 4, my(m = 10^k/2 - 1, v = vector(10^k, n, 0), acc = 0);
    for (n = 0, 10^k - 1, acc += s(n); v[n+1] = acc);
    my(ok = 1); for (i = 0, m, if (v[m-i+1] != v[m+i+1], ok = 0));
    print("k=", k, " symmetric=", ok, " a(m)=", v[m+1])); }
print(vector(26, n, a(n-1)));
\q
