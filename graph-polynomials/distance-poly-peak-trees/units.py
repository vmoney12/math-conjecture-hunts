import sys, itertools
# center 0 joined to units: leaf (1 vertex), P2 leg (2), fork with k leaves (1+k vertices, k>=2)
# usage: units.py n maxk  -> all compositions; prints "E n a b c edges" with a=#leaves, b=#P2 legs, c=code of forks
n=int(sys.argv[1]); maxk=int(sys.argv[2])
sizes=[1,2]+[1+k for k in range(2,maxk+1)]
def comps(rem, i):
    if i==len(sizes)-1:
        if rem%sizes[i]==0: yield [rem//sizes[i]]
        return
    for c in range(rem//sizes[i]+1):
        for rest in comps(rem-c*sizes[i], i+1): yield [c]+rest
for cnt in comps(n-1, 0):
    # put leaves last in order so cnt[0]=leaves; sizes[0]=1
    E=[]; v=1
    for t,c in enumerate(cnt):
        for _ in range(c):
            if t==0: E.append((0,v)); v+=1
            elif t==1: E+=[(0,v),(v,v+1)]; v+=2
            else:
                k=t; r=v; E.append((0,r)); v+=1
                for _ in range(k): E.append((r,v)); v+=1
    if v!=n: continue
    code=int("".join(str(min(c,9)) for c in cnt[2:]) or "0")
    print("E",n,cnt[0],cnt[1],code," ".join(f"{a} {b}" for a,b in E))
