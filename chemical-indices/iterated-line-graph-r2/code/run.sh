#!/bin/bash
cd /home/user/ci/r2; mkdir -p out
for n in $(seq 13 20); do s=$(date +%s); nauty-gentreeg -pq $n | nice ./r2 p > out/r2_$n.txt; echo "n $n secs $(( $(date +%s)-s ))" >> out/times.txt; done
for n in 21 22; do for r in 0 1 2 3; do (nauty-gentreeg -pq $n $r/4 | nice ./r2 p > out/r2_${n}_$r.txt) & done; wait; echo "n $n done $(date +%s)" >> out/times.txt; done
touch out/done
