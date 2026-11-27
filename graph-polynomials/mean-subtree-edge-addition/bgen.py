import sys
def bar(a,b,l):
    m=[a-1,1]+[1]*l+[1,b-1]; k=len(m)
    E=[(0,1)]+[(i,i+1) for i in range(1,l+2)]+[(l+2,l+3)]
    return f"{k} {' '.join(map(str,m))} {len(E)} {' '.join(f'{x} {y}' for x,y in E)}"
for spec in sys.argv[1:]:
    a,b,l=map(int,spec.split(','))
    print(bar(a,b,l))
