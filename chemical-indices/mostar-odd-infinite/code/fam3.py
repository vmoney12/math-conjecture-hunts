# Index-3 family: odd cycle of L = 6t+3 levels (t >= 2), m = 3t+1.
#  levels 0..6      : 1 K2 2K1 2K1 K2 1 K2
#  levels 7..m-1    : K3 if h = 1 (mod 3), else K1
#  levels m..m+7    : 2K1 2K1 K2 1 K2 2K1 2K1 K2
#  levels m+8..L-1  : K3 if h = 1 (mod 3), else K1
def seq3(t):
    L=6*t+3; m=3*t+1; s=[None]*L
    for h in range(L): s[h]="K3" if h%3==1 else "1"
    s[0:7]="1 K2 2K1 2K1 K2 1 K2".split()
    s[m:m+8]="2K1 2K1 K2 1 K2 2K1 2K1 K2".split()
    return s
if __name__=="__main__":
    from cyclib import mo_cycle
    for t in range(2,60):
        s=seq3(t); mo,n,T=mo_cycle(s); print(t,len(s),n,10*t+7,mo)
