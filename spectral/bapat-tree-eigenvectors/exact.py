import sympy as sp
# Star K_{1,3}: centre 1, leaves 0,2,3. Conj 1 counterexample A, Conj 2 counterexample A' = 2J - A.
h=sp.Rational(1,2)
A=sp.Matrix([[0,1,h,0],[1,0,1,2],[h,1,0,0],[0,2,0,0]])
edges=[(0,1),(1,2),(1,3)]
d=[[0,1,2,2],[1,0,1,1],[2,1,0,2],[2,1,2,0]]
def L(M): return sp.diag(*[sum(M[i,j] for j in range(4) if j!=i) for i in range(4)]) - sp.Matrix(4,4,lambda i,j: M[i,j] if i!=j else 0)
def cond(M,sgn):
    for i in range(4):
        for j,k in edges+[(b,a) for a,b in edges]:
            if len({i,j,k})==3 and d[i][j]>d[i][k] and sgn*(M[i,j]-M[i,k])>0: return False
    return True
x=sp.symbols('x')
for name,M,sgn,which in (('A (Conj 1)',A,1,'lambda2'),('2J-A (Conj 2)',2*sp.ones(4,4)-A,-1,'lambda_n')):
    M=sp.Matrix(4,4,lambda i,j: M[i,j] if i!=j else 0)
    print(name,'hypothesis holds:',cond(M,sgn),' entries',M.tolist())
    LM=L(M); print('  charpoly',sp.factor(LM.charpoly(x).as_expr()))
    ev=LM.eigenvects()
    for val,mult,vecs in sorted(ev,key=lambda t: float(t[0])):
        print('  eig',val,'=',sp.N(val,8),'mult',mult,'vec',[sp.nsimplify(sp.simplify(c)) for c in vecs[0]], [sp.N(c,6) for c in vecs[0]])
