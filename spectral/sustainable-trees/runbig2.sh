#!/bin/bash
cd "$(dirname "$0")"
while pgrep -f runbig.sh >/dev/null; do sleep 5; done
for k in 23 24; do
  s=$(date +%s)
  for r in 0 1 2 3; do (nauty-gentreeg -q $k $r/4 | nauty-copyg -gq | ./sust 1 > out${k}_$r.txt) & done; wait
  e=$(date +%s); echo "n=$k done in $((e-s))s" >> progress.txt
done
