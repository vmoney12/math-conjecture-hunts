# Independent check: sieve primes to L, count reps directly.
import sys
L=int(sys.argv[1])
s=bytearray([1])*(L+1); s[0]=s[1]=0
for i in range(2,int(L**0.5)+1):
    if s[i]: s[i*i::i]=bytearray(len(range(i*i,L+1,i)))
def vals(form):
    out=[]; k=1 if form==1 else 0
    while True:
        v=2**k-k if form==1 else 2**k+k
        if v>L: break
        out.append(v); k+=1
    return out
for form in (1,2):
    v=vals(form); a=[0]*(L+1)
    for i in range(len(v)):
        for j in range(i,len(v)):
            t=v[i]+v[j]
            if t>L: break
            # add 1 to a[n] for n = p + t
            for n in range(t+2,L+1):
                pass
    # faster: for each pair sum t, a[n]+=s[n-t]
    a=[0]*(L+1)
    import itertools
    sums=[]
    for i in range(len(v)):
        for j in range(i,len(v)):
            if v[i]+v[j]<=L: sums.append(v[i]+v[j])
    import array
    acc=bytearray(L+1)
    cnt=[0]*(L+1)
    for t in sums:
        for n in range(t+2,L+1):
            if s[n-t]: cnt[n]+=1
    if form==1:
        print("form1 first40",cnt[1:41])
        print("form1 zeros n>3:",[n for n in range(4,L+1) if cnt[n]==0])
        print("form1 odd n with a(n)=1:",[n for n in range(5,L+1,2) if cnt[n]==1][:20])
        print("form1 even n with a(n)=1 (count):",sum(1 for n in range(4,L+1,2) if cnt[n]==1))
    else:
        print("form2 zeros n>3:",[n for n in range(4,L+1) if cnt[n]==0])
