#!/bin/bash
# For each diameter d, every tree with n vertices: is the maximum Wiener index attained only by a double broom? n from d+2 to nmax(d)+2.
for d in $(seq 3 40); do
 k=$(python3 -c "import math;print(int(math.isqrt((($d-1)//1))) if False else int(math.floor(math.sqrt(($d-1)/2))))")
 nmax=$((d-2+4*k))
 for n in $(seq $((d+2)) $((nmax+2))); do s=$(date +%s)
  timeout 1800 nauty-gentreeg -pq -Z$d:$d $n | ./dbt $d | cut -c1-400 | sed "s/^/nmax $nmax | /" >> out/sweep.txt
  echo "d $d n $n $(( $(date +%s)-s )) s" >> out/times.txt
 done
done
touch out/done
