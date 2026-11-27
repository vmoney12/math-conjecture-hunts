#!/bin/bash
for n in 5 6 7 8 9 10 11 12 13 14 15 16 17 18; do s=$(date +%s); nauty-geng -cq $n $n:$n | ./gg > out/uni_$n.txt; echo "uni n $n $(( $(date +%s)-s )) s" >> out/times.txt; done
touch out/unidone
