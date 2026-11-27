#!/bin/bash
cd "$(dirname "$0")"
seq 0 15 | xargs -P 2 -I{} sh -c 'nauty-geng -q 7 {}/16 | nauty-directg -q | ./mixgs > p7_{}.txt 2> e7_{}.txt'
cat e7_*.txt > e7_all.txt; echo done > done7.flag
