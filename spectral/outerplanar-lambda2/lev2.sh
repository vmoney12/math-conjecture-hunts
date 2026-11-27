#!/bin/bash
cd "$(dirname "$0")"
for n in $(seq $1 $2); do
  p=$((n-1)); s=$(date +%s)
  cat op_$p.g6 | nauty-addptg -q -j1:2 | nauty-addptg -q -c | nauty-planarg -q | nauty-delptg -q -l -v$n | LC_ALL=C sort -u -S 3G -T . > op_$n.g6.tmp && mv op_$n.g6.tmp op_$n.g6
  echo "n=$n count=$(wc -l < op_$n.g6) $(( $(date +%s)-s ))s" >> lev.log
done
