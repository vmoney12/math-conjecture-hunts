#!/bin/bash
cd "$(dirname "$0")"
for k in 17 18 19 20 21 22; do
  s=$(date +%s)
  for r in 0 1 2 3; do (nauty-gentreeg -q $k $r/4 | nauty-copyg -gq | ./sust 1 > out${k}_$r.txt) & done; wait
  e=$(date +%s); echo "n=$k done in $((e-s))s" >> progress.txt
done
