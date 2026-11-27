#!/bin/bash
# scans all trees of order n (4 parts) for EU/ESO by domination and independence number
cd /home/user/ci/eudom
for n in "$@"; do
  s=$(date +%s)
  for r in 0 1 2 3; do (nauty-gentreeg -q -p $n $r/4 | ./ed $n > ed_${n}_p$r.txt) & done; wait
  echo "ed n=$n $(( $(date +%s)-s ))s $(TZ=America/New_York date +%H:%M)" >> status.log
done
