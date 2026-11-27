#!/bin/bash
# $1 = list of n
for n in $1; do for m in $(seq $((n+4)) $((2*n-5))); do ./anne $n $m 10 40000 $((n*100+m)); done; done
