# Independent count of A272084 for n <= N by direct enumeration (exact integers), then compare with Sun's a(n) = 1 list.
from math import isqrt
N=13000
cnt=[0]*(N+1)
sqs=set(i*i for i in range(isqrt(4*N+5*N+20*N)+2))
for x in range(isqrt(N)+1):
    for y in range(isqrt(N-x*x)+1):
        b=x*x+y*y; A=4*x*x+5*y*y
        z=0
        while b+z*z+(z+1)**2<=N:
            w=z+1
            while b+z*z+w*w<=N:
                if A+20*z*w in sqs: cnt[b+z*z+w*w]+=1
                w+=1
            z+=1
def listed(n):
    m=n
    while m%2==0: m//=2
    if m in (1,3,7): return True
    m=n
    while m%4==0: m//=4
    return m in (21,30,38,62,70,77,142,217,237,302,382,406,453,670)
print("zeros:",[n for n in range(1,N+1) if cnt[n]==0])
print("a(n)=1 off the list:",[n for n in range(1,N+1) if cnt[n]==1 and not listed(n)])
print("listed but a(n)!=1:",[n for n in range(1,N+1) if listed(n) and cnt[n]!=1])
print("a(1..20):",cnt[1:21])
