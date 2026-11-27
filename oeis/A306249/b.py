# A306249 independent: direct sets, both conjectures, n <= M
import sys
M=int(sys.argv[1])
def vals(c): 
    v=[];x=0
    while x*(c*x-1)<=M: v.append(x*(c*x-1)); x+=1
    return v
H,P,Q,R=vals(2),vals(3),vals(4),[0,4]
s2=set(a+b for a in H for b in P if a+b<=M)
s3=set(a+c for a in s2 for c in Q if a+c<=M)
s4=set(a+d for a in s3 for d in R if a+d<=M)
print("conj1 misses <= M:",[n for n in range(M+1) if n not in s4][:20])
A,B,C,D=vals(1),vals(2),vals(3),vals(4)
t2=set(a+b for a in A for b in B if a+b<=M)
t3=set(a+c for a in t2 for c in C if a+c<=M)
t4=set(a+d for a in t3 for d in D if a+d<=M)
print("conj2 misses <= M:",[n for n in range(M+1) if n not in t4][:20])
