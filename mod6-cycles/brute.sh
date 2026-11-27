#!/bin/bash
# max edges over ALL graphs on n vertices (not just 2-connected) avoiding the residues; checks the block-combining step
fl=$1; res=$2; tag=$3; shift 3
for n in "$@"; do
  for e in $(seq $(( 2*n )) -1 1); do
    c=$(nauty-geng -q$fl $n $e:$e | ./cl $res | head -1 | wc -l)
    if [ "$c" -gt 0 ]; then echo "$tag all-graphs n=$n ex=$e"; break; fi
  done
done
