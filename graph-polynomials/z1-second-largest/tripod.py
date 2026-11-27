from zpy import zz, spider
import sys
# all tripods [P_a,P_b,P_c], a<=b<=c, a+b+c=n-1; find top two
for n in list(range(12,61)):
    vals=[]
    for a in range(1,n):
        for b in range(a,n):
            c=n-1-a-b
            if c<b: break
            vals.append((zz(spider([a,b,c]))[1],(a,b,c)))
    vals.sort(reverse=True)
    s=zz(spider([3,3,n-7]))[1]; t=zz(spider([2,2,n-5]))[1]
    print(n,"best tripod",vals[0],"next",vals[1],"| Z1[P3,P3,P_n-7]=",s,"Z1[P2,P2,P_n-5]=",t,"diff",t-s)
