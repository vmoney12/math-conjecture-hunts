#!/bin/bash
T=$1
for gs in 2 3 4 5 6 7 8; do for gA in $(seq 1 $((gs-1))); do gB=$((gs-gA)); [ $gB -gt $gA ] && continue
 for P in 1 2; do for d in 0 1; do
  if [ $P = 1 ]; then A="5,6,7"; else A="3,4,5"; fi
  timeout 130 python3 joint3.py $gA $P $A $T 90 $gB $d 2>&1 | grep -E "status|gadget|  a " | head -9
 done; done; done; done
echo "batch done"
