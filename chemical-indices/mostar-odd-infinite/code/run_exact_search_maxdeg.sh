#!/bin/bash
while read -r b; do echo "== base: $b"; timeout 300 python3 exact_two_step_search_maxdeg.py "$b" $1 $2 $3 | grep -v "found False"; done < bases.txt
