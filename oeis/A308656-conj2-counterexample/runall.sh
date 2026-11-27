#!/bin/bash
N=$1
for spec in "9 4 1 1 3 1 2" "9 5 2 1 3 1 2" "9 5 4 1 3 1 2" "9 7 3 2 3 1 2" "9 7 5 2 3 1 2" "7 2 1 1 3 1 1" "7 2 1 1 3 2 1" "7 1 1 1 3 1 2" "7 4 3 1 3 1 2" "7 7 1 2 3 1 2" "7 7 3 2 3 1 2" "7 7 5 2 3 1 2"; do
  ./p $spec $N | grep -E 'forms|first30|ZERO|DONE' | head -n 40
done
date -u
