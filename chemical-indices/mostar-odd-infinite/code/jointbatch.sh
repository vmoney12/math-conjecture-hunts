#!/bin/bash
# $1 = target
T=$1
for P in 1 2 3; do for g in 5 6 7 8 9; do for s in 1 2; do
  a0=$(( (16 - g + P - 1) / P )); A="$a0,$((a0+s)),$((a0+2*s))"
  timeout 150 python3 jointmilp.py $g $P $A $T 90 2>&1 | grep -E "status|gadget|  a " 
done; done; done
echo "batch done"
