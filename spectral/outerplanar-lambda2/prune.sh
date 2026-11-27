#!/bin/bash
# usage: prune.sh N startlevel startfile   ; thresholds computed from target lambda2 of conjectured graph at N (minus 1e-7)
cd "$(dirname "$0")"
N=$1; L=$2; F=$3
T=$(python3 -c "
import networkx as nx, numpy as np
q=$N//2
def fan(q,off):
    G=nx.Graph(); G.add_node(off)
    for i in range(1,q): G.add_edge(off,off+i)
    for i in range(1,q-1): G.add_edge(off+i,off+i+1)
    return G
G=nx.union(fan(q,0),fan(q,q)); G.add_edge(1,q+1)
print(np.linalg.eigvalsh(nx.to_numpy_array(G,nodelist=sorted(G)))[-2]-1e-7)")
declare -A TH; t=$T
for m in $(seq $N -1 $L); do TH[$m]=$t; t=$(python3 -c "t=$t; print(t-2/t if t>0 else -99)"); done
echo "N=$N target=$T thresholds: $(for m in $(seq $L $N); do echo -n "$m:${TH[$m]} "; done)" >> prune_$N.log
cur=pr${N}_$L.g6; ./lfilt ${TH[$L]} < $F > $cur; echo "level $L kept $(wc -l < $cur)" >> prune_$N.log
for n in $(seq $((L+1)) $N); do
  s=$(date +%s)
  if [ $n -lt $N ]; then
    cat $cur | nauty-addptg -q -j1:2 | nauty-addptg -q -c | nauty-planarg -q | nauty-delptg -q -l -v$n | ./lfilt ${TH[$n]} | LC_ALL=C sort -u -S 3G -T . > pr${N}_$n.g6
    cur=pr${N}_$n.g6; echo "level $n kept $(wc -l < $cur) $(( $(date +%s)-s ))s" >> prune_$N.log
  else
    cat $cur | nauty-addptg -q -j1:2 | nauty-addptg -q -c | nauty-planarg -q | nauty-delptg -q -l -v$n | ./lfilt ${TH[$n]} | LC_ALL=C sort -u > pr${N}_final.g6
    echo "final level $n: graphs with lambda2 >= target: $(wc -l < pr${N}_final.g6) $(( $(date +%s)-s ))s" >> prune_$N.log
    ./lam2 10 < pr${N}_final.g6 >> prune_$N.log
  fi
done
echo done >> prune_$N.log
