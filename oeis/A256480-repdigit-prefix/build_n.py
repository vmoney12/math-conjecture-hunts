import re, sys
from sympy.ntheory.modular import crt
sol = [(int(a), int(b), int(c)) for a, b, c in re.findall(r'^p (\d+) ord (\d+) v (\d+)$', open(sys.argv[1]).read(), re.M)]
mods = [p for p, o, v in sol]
Mp = 30
for p in mods: Mp *= p
k = len(str(Mp)) + 1
res = [v * pow(10, k, p) * pow(9, -1, p) % p for p, o, v in sol]
r, _ = crt(mods + [30], res + [3])   # n = 3 mod 30: divisible by 3, ends in 3
n = 10**(k-1) + ((int(r) - 10**(k-1)) % Mp)
assert len(str(n)) == k and n % 3 == 0 and n % 10 == 3
open(sys.argv[2], 'w').write(str(n) + '\n')
open(sys.argv[2] + '.mods', 'w').write(' '.join(map(str, mods)) + '\n')
print('digits', k, 'n starts', str(n)[:20], 'ends', str(n)[-10:])
