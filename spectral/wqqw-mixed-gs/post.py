import sys, subprocess, collections
def dec(s):
    n=ord(s[1])-63; bits=[]
    for ch in s[2:]:
        v=ord(ch)-63; bits += [(v>>b)&1 for b in range(5,-1,-1)]
    a=[[bits[i*n+j] for j in range(n)] for i in range(n)]
    return n,a
def enc(n,a):
    bits=[a[i][j] for i in range(n) for j in range(n)]
    while len(bits)%6: bits.append(0)
    return '&'+chr(n+63)+''.join(chr(63+int(''.join(map(str,bits[k:k+6])),2)) for k in range(0,len(bits),6))
def canon(lst):
    r=subprocess.run(['nauty-labelg','-q'],input='\n'.join(lst)+'\n',capture_output=True,text=True)
    out=r.stdout.split('\n')[:len(lst)]
    assert len(out)==len(lst)
    return out
def normfree(d):
    p=3; x=d
    while p*p<=x:
        if x%p==0:
            if p%4!=3: return False
            x//=p
        p+=2
    return x==1 or x%4==3
fn=sys.argv[1]
rows=[l.split() for l in open(fn)]
g6=[r[0] for r in rows]
conv=[]
for s in g6:
    n,a=dec(s); conv.append(enc(n,[[a[j][i] for j in range(n)] for i in range(n)]))
c1=canon(g6); c2=canon(conv)
sc=[c1[k]==c2[k] for k in range(len(rows))]
groups=collections.defaultdict(list)
for k,r in enumerate(rows): groups[(r[4],r[5])].append(k)
nsq=sum(sc); nnf=sum(1 for k in range(len(rows)) if sc[k] and normfree(int(rows[k][1])))
print(f"{fn}: passed={len(rows)} self-converse&squarefree={nsq} of which norm-free={nnf}")
viol=0
for key,mem in groups.items():
    if len(mem)<2: continue
    for k in mem:
        if not sc[k]: continue
        d=int(rows[k][1]); others=[j for j in mem if j!=k]
        sc_mates=[j for j in others if sc[j]]
        if sc_mates:
            viol+=1; print("RHDGS-VIOL",rows[k][0],d,"mates:",[rows[j][0] for j in sc_mates])
        if normfree(d) and others:
            viol+=1; print("SHDGS-VIOL",rows[k][0],d,"mates:",[rows[j][0] for j in others])
print("violations",viol, "groups>1:",sum(1 for m in groups.values() if len(m)>1))
