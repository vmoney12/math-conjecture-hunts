# A262945 second check: enumerate all (x, y, t) with t triangular or pentagonal (as a set), count per n
import sys, math
N=int(sys.argv[1])
tp=set()
k=0
while k*(k+1)//2<=N: tp.add(k*(k+1)//2); k+=1
k=0
while k*(3*k-1)//2<=N: tp.add(k*(3*k-1)//2); k+=1
tp=sorted(tp)
cnt=[0]*(N+1)
x=0
while x**4<=N:
    y=0
    while x**4+2*y*y<=N:
        s=x**4+2*y*y
        for t in tp:
            if s+t>N: break
            cnt[s+t]+=1
        y+=1
    x+=1
listed=[0,26,27,32,41,42,50,65,80,97,112,122,130,160,196,227,239,272,322,371,612,647,736,967,995,1007,1106,1127,1205,1237,1240,1262,1637,1657,1757,2912,2987,3062,3107,3524,3647,3902,5387,5587,5657,6047,6107,11462,13427,14717,15002,17132,20462,30082,35750]
print("a(0..40):",*cnt[:41])
print("zeros:",[n for n in range(N+1) if cnt[n]==0])
ones=[n for n in range(N+1) if cnt[n]==1]
print("ones count:",len(ones))
print("ones not on Sun's list:",[n for n in ones if n not in listed])
print("listed but a(n)!=1:",[n for n in listed if cnt[n]!=1])
