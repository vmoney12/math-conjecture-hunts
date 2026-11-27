#!/bin/bash
# Graph search at the edge of the range: n = nmax(d) and nmax(d)-1, d = 9..22, 10 random starts at two temperatures.
for d in $(seq 9 22); do
 k=$(python3 -c "import math;print(int(math.floor(math.sqrt(($d-1)/2))))"); nmax=$((d-2+4*k))
 for n in $nmax $((nmax-1)); do
  for seed in 1 2 3 4 5 6 7 8 9 10; do for T in 1 3; do
   ./sa $n $d 500000 $seed $T r >> out/sa.txt
  done; done
 done
done
touch out/sadone
