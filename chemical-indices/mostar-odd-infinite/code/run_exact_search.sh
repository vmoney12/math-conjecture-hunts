#!/bin/bash
# all balanced bases, target $1, max level size $2
while read -r b; do echo "== base: $b"; timeout 300 python3 exact_two_step_search.py "$b" $1 $2 | grep -v "found False"; done < bases.txt
