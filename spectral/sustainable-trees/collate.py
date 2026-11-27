import glob,re,collections
rows={}
for n in range(4,30):
    files=sorted(glob.glob(f'out{n}_*.txt')) or ([f'out{n}.txt'] if glob.os.path.exists(f'out{n}.txt') else [])
    if not files: continue
    tot=sus=0; D=collections.defaultdict(lambda:[0,0]); S=[]
    for f in files:
        for line in open(f):
            if line.startswith('S '): S.append(line.split()[1])
            m=re.match(r'n=(\d+) trees=(\d+) sustainable=(\d+)',line)
            if m: tot+=int(m.group(2)); sus+=int(m.group(3))
            m=re.match(r'\s+Delta=(\d+) total=(\d+) sus=(\d+)',line)
            if m: D[int(m.group(1))][0]+=int(m.group(2)); D[int(m.group(1))][1]+=int(m.group(3))
    big=sum(v[1] for d,v in D.items() if 2*d>=n+2)
    half=D[n//2][1] if n%2==0 else None
    rows[n]=(tot,sus,sus/tot,big,half,S)
    print(f"n={n:2d} t_n={tot:>10d} s_n={sus:>10d} alpha={sus/tot:.6f} sus_with_Delta>=n/2+1={big} sus_with_Delta=n/2={half} {S}")
