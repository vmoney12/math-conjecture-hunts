import sys
for f in sys.argv[1:]:
    rows=[l.split() for l in open(f) if l.startswith('diam')]
    if not rows: print(f,"(empty / running)"); continue
    D=[(int(r[1]),int(r[3]),int(r[5]),int(r[8])) for r in rows]
    dmin=min(d for d,*_ in D); dmax=max(d for d,*_ in D)
    Wmin=min(r[2] for r in D); Wmax=max(r[3] for r in D)
    dWmin=[d for d,c,a,b in D if a==Wmin]; dWmax=[d for d,c,a,b in D if b==Wmax]
    tot=sum(c for _,c,_,_ in D)
    print(f, "graphs",tot,"diam",dmin,"-",dmax,"| minW",Wmin,"at diam",dWmin,"ok" if dWmin==[dmin] else "FAIL?","| maxW",Wmax,"at diam",dWmax,"ok" if dWmax==[dmax] else "FAIL?", "| disconnected!" if dmax==39 else "")
