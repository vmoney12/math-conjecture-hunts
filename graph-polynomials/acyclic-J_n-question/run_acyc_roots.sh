#!/bin/bash
cd /home/user/gp/src
for n in $(seq 3 10); do nauty-geng -cq $n | ./acyclic all 2>/dev/null | python3 acyc_roots.py > ../data/acyclic_roots/c$n.txt; echo "acyc roots $n done $(date -u +%H:%M)" >> ../data/acyclic_roots/progress.txt; done
