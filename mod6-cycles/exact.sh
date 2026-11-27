#!/bin/bash
# exact max edges of 2-connected graphs avoiding the given residues; $1 = geng flags, $2 = residues, $3 = tag, $4.. = n list
fl=$1; res=$2; tag=$3; shift 3
for n in "$@"; do
  e=$(( n )) ; best=""
  # search downward from 1.5(n-1)+1 until something is found
  for e in $(seq $(( (3*(n-1))/2 + 1 )) -1 $n); do
    c=$(nauty-geng -C$fl -q $n $e:$e | ./cl2 $res | wc -l)
    if [ "$c" -gt 0 ]; then echo "$tag n=$n b=$e count=$c"; break; fi
  done
done
