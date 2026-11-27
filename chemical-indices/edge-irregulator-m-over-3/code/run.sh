#!/bin/bash
cd /home/user/ci/irr
echo "start $(TZ=America/New_York date +%H:%M)" > status.log
nauty-geng -cq 10 | ./ie -a 2> sum10.txt | awk '$4>=2' > top10.txt
echo "n=10 done $(TZ=America/New_York date +%H:%M)" >> status.log
for n in 11 12 13 14; do nauty-geng -cq -D3 $n | ./ie -a 2>> sum_sub.txt | awk '$4>=2' > top_sub$n.txt; echo "subcubic $n done $(TZ=America/New_York date +%H:%M)" >> status.log; done
echo "all done $(TZ=America/New_York date +%H:%M)" >> status.log
