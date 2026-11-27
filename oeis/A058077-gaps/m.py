import gmpy2, sympy
from gmpy2 import comb, mpz
def digits(x):
    d=gmpy2.num_digits(x,10)
    return d if x>=mpz(10)**(d-1) else d-1
ps=list(sympy.primerange(2,300000))
a=[None]+[comb(ps[i],ps[i-1]) for i in range(1,len(ps))]  # a[n]=C(p(n+1),p(n)), 1-indexed
assert [int(a[n]) for n in range(1,10)]==[3,10,21,330,78,2380,171,8855,475020]
viol=[];hyp=0
for n in range(2,len(ps)-1):
    if digits(a[n+1])==digits(a[n]) and a[n+1]>a[n]:
        hyp+=1
        if ps[n+1]-ps[n]!=ps[n]-ps[n-1]: viol.append(n)
print('exact check p(n+2)<300000: hypothesis',hyp,'violations',viol[:10])
