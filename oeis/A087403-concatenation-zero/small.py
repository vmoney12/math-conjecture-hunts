# For every n < 360 (n not 100), find the least j <= J with N_j = 10*(n written j times)+1 a probable prime.
import sys, gmpy2
sys.set_int_max_str_digits(0)
J = int(sys.argv[2]); N0 = int(sys.argv[1])
none = []
for n in range(1, N0):
    s = str(n); found = 0
    for j in range(1, J + 1):
        if gmpy2.is_prime(int(s * j + "1"), 15):
            found = j; break
    if not found: none.append(n)
print("n <", N0, ": no probable prime with j <=", J, "for", none)
