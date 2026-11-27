#!/bin/bash
# usage: runfp.sh n mod lane deadline_epoch
n=$1; mod=$2; lane=$3; dl=$4; d=/home/user/gp/data/fp$n
for r in $(seq $lane 3 $((mod-1))); do
  [ -f $d/$r.out ] && continue
  [ $(date +%s) -ge $dl ] && break
  nice nauty-geng -cq -d3 -D3 $n $r/$mod | nice /home/user/gp/src/flowpoly > $d/$r.tmp && mv $d/$r.tmp $d/$r.out
done
