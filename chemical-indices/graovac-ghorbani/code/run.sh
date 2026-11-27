#!/bin/bash
# Conj 5.1 (Pacheco-de Lima-Oliveira): connected bicyclic graphs n = 9..18
for n in 9 10 11 12 13 14 15 16 17 18; do s=$(date +%s); nauty-geng -cq $n $((n+1)):$((n+1)) | ./gg > out/bic_$n.txt; echo "bic n $n $(( $(date +%s)-s )) s" >> out/times.txt; done
touch out/bicdone
