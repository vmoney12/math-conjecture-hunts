exec(open('skel.py').read().split("tops={")[0])
sk=[('A','a1'),('A','a2'),('A','B'),('B','b1'),('B','b2'),('B','C'),('C','c1'),('C','c2')]
bad=[]; out=open('every_58_300.txt','w')
for n in range(50,301):
    v,L=opt(sk,{2,5},n); p=pathR(n)
    out.write('%d %s %d/%d path %d/%d beats %s\n'%(n,L,v.numerator,v.denominator,p.numerator,p.denominator,v<p))
    if n>=58 and not v<p: bad.append(n)
    if n<58 and v<p: bad.append(('below58',n))
out.close(); print('exceptions',bad)
