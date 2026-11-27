\\ A078590: a(1) = a(2) = 1, a(n) = (2^a(n-1) + 1)/a(n-2). Check that a(7) is not an integer.
a = vector(6); a[1] = 1; a[2] = 1;
for (n = 3, 6, my(t = 2^a[n-1] + 1); if (t % a[n-2], error("a(", n, ") not integral")); a[n] = t / a[n-2]);
print("a(1..5) = ", a[1..5]);
print("a(6) = ", a[6]);
print("factor(a(6)) = ", factor(a[6]));
print("(2^a(6) + 1) mod 171 = ", lift(Mod(2, 171)^a[6] + 1));
print("(2^a(6) + 1) mod 19 = ", lift(Mod(2, 19)^a[6] + 1), ", mod 9 = ", lift(Mod(2, 9)^a[6] + 1));
print("v_3(2^171 + 1) = ", valuation(2^171 + 1, 3), ", v_3(a(6)) = ", valuation(a[6], 3), ", znorder(2 mod 19) = ", znorder(Mod(2, 19)));
\q
