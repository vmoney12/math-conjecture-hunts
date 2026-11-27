len(x) = if(x==0, 1, #digits(x));
g() = { my(a = vector(12)); a[1] = 0; a[2] = 1;
  for (n = 3, 12, my(x = a[n-1], y = a[n-2]); a[n] = abs(x*(10^len(y)-1) - y*(10^len(x)-1)));
  for (n = 3, 12, my(F = factor(a[n]), ok = 1); for (i = 1, #F~, if (F[i,1] > 3 && F[i,2] > 1, ok = 0)); print(n, " ", F, " form ok: ", ok)) };
g();
quit;
