# A391317: a(n) = least k > 0 with a subset of proper divisors of k summing to w_n (n-th weird number).
# Check the page's data and the bound a(n) <= 120*2^i in [w/2, w) (which forces a(n) < w and a(n) abundant).
from sympy import divisors
def sums_reach(divs, target):
    bits = 1
    mask = (1 << (target+1)) - 1
    for d in divs:
        if d <= target:
            bits |= (bits << d) & mask
    return (bits >> target) & 1
W=[]
k=1
while len(W)<45:
    k+=1
    d=divisors(k)[:-1]; s=sum(d)
    if s>k and not sums_reach(d,k): W.append(k)
print("weird:",W[:12],"...",W[-1])
page=[48,420,1680,2520,3120,3360,3780,4200,4200,4320,4620,4620,4680,5040,5040,5040,5040,5040,5040,6120,6300,6300,6300,6720,6720,6720,6720,6720,6720,6720,6720,7200,7560,7560,7560,7560,7560,7560,7560]
res=[]
for w in W:
    k=1
    while True:
        d=divisors(k)[:-1]
        if sum(d)>=w and sums_reach(d,w): break
        k+=1
    res.append(k)
print("a:",res)
print("matches page (first %d):"%len(page), res[:len(page)]==page)
from sympy import divisor_sigma
bad=[(w,a) for w,a in zip(W,res) if not (a<w and divisor_sigma(a)>2*a)]
print("any a(n) >= w or not abundant:",bad)
for w in W:
    if w<240: continue
    i=0
    while 120*2**(i+1) < w: i+=1
    kk=120*2**i
    assert w/2 <= kk < w and divisor_sigma(kk)-kk >= w
print("bound 120*2^i in [w/2,w) with sigma-k >= w holds for all w >= 240 listed")
