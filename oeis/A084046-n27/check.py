# A084046 n = 27: independent check in Python (sympy + gmpy2), separate from v.gp
import sys, gmpy2, sympy
x = sympy.symbols('x')
print("sympy factor_list(x^27 - 27):", sympy.factor_list(x**27 - 27))
M = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
bad = 0
for m in range(2, M + 1):
    v = m**27 - 27
    f = m**9 - 3
    q, r = divmod(v, f)
    if r != 0 or q != m**18 + 3*m**9 + 9 or f <= 1 or q <= 1:
        bad += 1
print(f"m^27 - 27 = (m^9 - 3)(m^18 + 3m^9 + 9) with both factors > 1, for 2 <= m <= {M}: failures = {bad}")
print("m <= 1 gives m^27 - 27 <= -26, not a prime")
# page terms for n <= 17 (zeros at 4 and 16), recomputed with gmpy2
page = [2,2,5,0,1019,15619,2799359999993,6553,503,16679880978191,8293509467471861,244140613,8179,
        152736582765019941952958691637187,5097655355238390956017,0,18909044154723310956357640154206945542127]
def least(n, lim=5000):
    for m in range(2, lim):
        v = m**n - n
        if v > 1 and gmpy2.is_prime(v, 30):
            return v
    return 0
mism = [n for n in range(1, 18) if n not in (4, 16) and least(n) != page[n-1]]
print("page terms n <= 17 recomputed, mismatches:", mism)
