import math
a = 0; first = None; firstneg = None
for k in range(1, 21001):
    f = 4**k // 3**k
    a += 1 if f & 1 else -1
    if k > 2300 and first is None and a <= math.log(k)**2: first = (k, a, math.log(k)**2)
    if k > 2300 and firstneg is None and a <= 0: firstneg = (k, a)
    if k in (91, 2300, 16954, 18956, 20000): print('a(%d) = %d' % (k, a))
print('first n > 2300 with a(n) <= log(n)^2:', first)
print('first n > 2300 with a(n) <= 0:', firstneg)
