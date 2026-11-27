#!/bin/bash
T=$1
for P in 1 2; do for gA in 2 3 4 5; do for gB in $(seq 1 $gA); do
  if [ $P = 1 ]; then A="5,6,7"; else A="3,4,5"; fi
  timeout 100 python3 joint2.py $gA $P $A $T 60 $gB 2>&1 | grep -E "status|gadget|  a " | head -8
done; done; done
echo "batch done"
