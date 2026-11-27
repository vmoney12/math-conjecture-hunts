#!/bin/bash
# usage: cmp.sh kind n file
kind=$1; n=$2; f=$3
./rank hso 10 min < $f > /tmp/r_$kind$n.txt
python3 - "$kind" "$n" /tmp/r_$kind$n.txt <<'PY'
import sys,subprocess
kind,n,rf=sys.argv[1],int(sys.argv[2]),sys.argv[3]
lines=open(rf).read().split("\n")
vals=[float(l.split()[1]) for l in lines[1:] if l.strip()]
cl=subprocess.run(["python3","claims.py",kind,str(n)],capture_output=True,text=True).stdout.split("\n")
cl=[(l.split(":")[0].replace("claim","").strip(),float(l.split(":")[1])) for l in cl if l.strip()]
bad=[]
for i,(name,v) in enumerate(cl):
    if i>=len(vals) or abs(vals[i]-v)>1e-8: bad.append((name,v,vals[i] if i<len(vals) else None))
print(lines[0], "claims checked:",len(cl), "mismatch:" , bad if bad else "none")
PY
