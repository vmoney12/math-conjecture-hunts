\\ independent check: a(n) = -sum (-1)^floor((4/3)^k) by direct division, report first n > 2300 with a(n) <= log(n)^2
a = 0; first = 0;
for(k = 1, 20000, f = (4^k) \ (3^k); a += if(f % 2, 1, -1); if(k == 91, print("a(91) = ", a)); if(k > 2300 && !first && a <= log(k)^2, first = k; print("first n > 2300 with a(n) <= log(n)^2: n = ", k, ", a(n) = ", a, ", log(n)^2 = ", log(k)^2)));
print("a(20000) = ", a);
quit;
