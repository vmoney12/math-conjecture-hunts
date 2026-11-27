#!/bin/bash
for n in 15 16 17 18; do s=$(date +%s); nauty-geng -cq -D3 $n | ./gg > out/d3_$n.txt; echo "D3 n $n $(( $(date +%s)-s )) s" >> out/times.txt; done
for n in 12 13; do s=$(date +%s); nauty-geng -cq -D4 $n | ./gg > out/d4_$n.txt; echo "D4 n $n $(( $(date +%s)-s )) s" >> out/times.txt; done
touch out/d3done
