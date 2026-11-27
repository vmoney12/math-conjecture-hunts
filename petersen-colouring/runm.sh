#!/bin/bash
cd /home/user/work/pcol
for spec in "5 0" "5 2" "6 0" "5 4" "6 2" "5 6" "4 8"; do
  set -- $spec; m=$1; t=$2; N=$((m+t)); e=$(((4*m+3*t)/2))
  echo "== m=$m t=$t n=$((8*m+t)) $(date +%H:%M)"
  for d in $(seq 1 $m); do
    nauty-geng -c -d2 -D4 -q $N $((e-d)):$((e-d)) | nauty-multig -q -m2 -D4 -e$e:$e -T
  done | python3 skelm.py $m
done
echo "multi finished $(date +%H:%M)"
