#!/bin/bash
# build connected outerplanar graphs level by level: op_n.g6 (canonical, unique)
cd "$(dirname "$0")"

nauty-geng -cq 2 > op_2.g6
for n in $(seq 3 ${1:-12}); do
  p=$((n-1))
  s=$(date +%s)
  cat op_$p.g6 | nauty-addptg -q -j1:2 | nauty-addptg -q -c | nauty-planarg -q | nauty-delptg -q -l -v$n | LC_ALL=C sort -u -S 2G -T . > op_$n.g6
  echo "n=$n count=$(wc -l < op_$n.g6) $(( $(date +%s)-s ))s"
done
