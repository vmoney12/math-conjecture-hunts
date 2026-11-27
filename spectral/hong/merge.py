import re,sys
ok={};bad={};total=0
for f in sys.argv[1:]:
    for line in open(f):
        if line.startswith("graphs"): total+=int(line.split()[1])
        m=re.match(r"e=(\d+) ok=([\d.]+) \(\d+\) bad=([\d.]+)",line)
        if m:
            e=int(m.group(1)); o=float(m.group(2)); b=float(m.group(3))
            ok[e]=min(ok.get(e,1e18),o); bad[e]=min(bad.get(e,1e18),b)
print("graphs",total)
viol=[];gaps=[]
for e in sorted(ok):
    if ok[e]<1e17 and bad[e]<1e17: gaps.append((bad[e]-ok[e],e))
    if bad[e]<=ok[e]+1e-9: viol.append(e)
    print(e, "ok=%.10f bad=%.10f gap=%.3e"%(ok[e],bad[e],bad[e]-ok[e]) if bad[e]<1e17 and ok[e]<1e17 else (ok[e],bad[e]))
print("violations:",viol); print("min gap",min(gaps))
