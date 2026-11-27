#!/bin/bash
# usage: run22.sh lane deadline_epoch ; processes slices lane, lane+3, ... of 256, skipping finished ones, stops starting new slices after deadline
lane=$1; dl=$2; cd /home/user/gp/verify/golden
for r in $(seq $lane 3 255); do
  [ -f s22/$r.out ] && continue
  [ $(date +%s) -ge $dl ] && break
  nice nauty-geng -cq -d3 -D3 22 $r/256 | nice /home/user/gp/src/flowgold > s22/$r.tmp && mv s22/$r.tmp s22/$r.out
done
