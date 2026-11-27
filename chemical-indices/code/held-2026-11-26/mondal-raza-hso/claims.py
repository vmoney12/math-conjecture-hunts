from math import sqrt
s2,s5,s10,s13=sqrt(2),sqrt(5),sqrt(10),sqrt(13)
def tree(n):
    c=[("1 P_n",s2*(n-3)+2*s5,3),("2 T1",3*s13/2+3*s5+(n-7)*s2,7),("3 T2",s13+2*s5+s10+(n-6)*s2,7),
       ("4 T3",s13/2+s5+2*s10+(n-5)*s2,7),("5 T4",2*s13+4*s5+(n-9)*s2,10),("6 T5",3*s13/2+3*s5+s10+(n-8)*s2,10),
       ("7 T6",3*s13+4*s5+(n-11)*s2,11),("8 T7",s13+2*s5+2*s10+(n-7)*s2,11)]
    return c
def uni(n):
    return [("1 C_n",s2*n,3),("2 U1",3*s13/2+s5+(n-4)*s2,5),("3 U2",s13+s10+(n-3)*s2,5),("4 U3",2*s13+2*s5+(n-6)*s2,7),
            ("5 U4",3*s13/2+3*s5+(n-6)*s2,9),("6 U5",3*s13/2+s5+s10+(n-5)*s2,9),("7 U6",3*s13+2*s5+(n-8)*s2,9)]
def bi(n):
    return [("1 B1uB2",2*s13+(n-3)*s2,4),("2 B5",3*s13/2+s5+(n-3)*s2,6),("3 B3uB4",3*s13+(n-5)*s2,6),("4 B6",s13+2*s5+(n-3)*s2,8),
            ("5 B7",s13+s10+(n-2)*s2,8),("6 B8uB9",5*s13/2+s5+(n-5)*s2,8),("7 B10",s13/2+s10+s5+(n-2)*s2,8)]
import sys
kind=sys.argv[1]; n=int(sys.argv[2]); F={"tree":tree,"uni":uni,"bi":bi}[kind]
for name,v,nmin in F(n):
    if n>=nmin: print(f"  claim {name}: {v:.10f}")
