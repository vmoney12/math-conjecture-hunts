#!/bin/bash
for n in 13 14 15; do s=$(date +%s); (for m in $(seq $n $((n+4))); do nauty-geng -Cq $n $m:$m; done) | ./top > top_$n.txt; echo "n $n $(( $(date +%s)-s )) s" >> times.txt; done
touch done
