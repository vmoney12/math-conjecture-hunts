#!/bin/bash
# Conj 4.1 / 4.2 (Dimitrov-Ikica-Skrekovski): connected graphs with max degree <= D
for n in 6 7 8 9 10 11 12 13 14; do s=$(date +%s); nauty-geng -cq -D3 $n | ./gg > out/d3_$n.txt; echo "D3 n $n $(( $(date +%s)-s )) s" >> out/times.txt; done
for n in 6 7 8 9 10 11; do s=$(date +%s); nauty-geng -cq -D4 $n | ./gg > out/d4_$n.txt; echo "D4 n $n $(( $(date +%s)-s )) s" >> out/times.txt; done
touch out/ddone
