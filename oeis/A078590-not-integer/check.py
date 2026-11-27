# A078590: a(1)=a(2)=1, a(n) = (2^a(n-1) + 1)/a(n-2). Separate code path: exact Python integers.
a = [None, 1, 1]
for n in range(3, 7):
    num = 2**a[n-1] + 1
    assert num % a[n-2] == 0
    a.append(num // a[n-2])
print("a(1..5) =", a[1:6]); print("a(6) =", a[6])
assert a[6] == 332572817028187686275682948600327513806149983112761
r = (pow(2, a[6], 171) + 1) % 171
print("(2^a(6) + 1) mod 171 =", r, "-> a(7) integral:", r == 0)
print("mod 9:", (pow(2, a[6], 9) + 1) % 9, " mod 19:", (pow(2, a[6], 19) + 1) % 19)
v3 = 0; x = a[6]
while x % 3 == 0: x //= 3; v3 += 1
print("v_3(a(6)) =", v3, " a(6) mod 18 =", a[6] % 18)
print("order of 2 mod 19:", next(k for k in range(1, 19) if pow(2, k, 19) == 1))
