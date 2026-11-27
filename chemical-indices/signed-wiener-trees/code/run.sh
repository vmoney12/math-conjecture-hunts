#!/bin/bash
cd /home/user/ci/sw
for n in $(seq 13 21); do LB=$(./dsmax.sh $n 2>/dev/null | awk '{print $2}'); s=$(date +%s)
  for r in 0 1 2 3; do (nauty-gentreeg -pq $n $r/4 | ./sw $LB > out/sw_${n}_$r.txt) & done; wait
  echo "n $n LB $LB secs $(( $(date +%s)-s ))" >> out/times.txt; done
touch out/done
