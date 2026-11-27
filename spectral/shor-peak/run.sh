#!/bin/bash
cd $(dirname $0)
for n in 19 20 21 22 23 24 25; do
  for r in 0 1 2 3; do ( nauty-gentreeg -q $n $r/4 | nauty-copyg -gq | ./shor > out_${n}_$r.txt ) & done
  wait
  echo "done $n $(date -u +%H:%M)" >> progress.txt
done
