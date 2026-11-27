#!/bin/bash
# max GG, subcubic (mode 0) vs cubic (mode 1), several seeds
for n in 20 24 30 40 50 60; do for mode in 0 1; do for seed in 1 2 3; do ./sa $n 3000000 $seed $mode 0.3; done; done; done > out/sa.txt
touch out/sadone
