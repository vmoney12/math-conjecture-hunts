#!/bin/bash
# two single-core jobs, results to files
cd /home/user/ci/eusg
( for n in 9 10 11 12 13 14 15 16 17; do s=$(date +%s); nice -n 19 nauty-geng -ctfq $n | nice -n 19 ./eus > g5_n$n.txt; echo "girth>=5 n=$n $(( $(date +%s)-s ))s $(TZ=America/New_York date +%H:%M)" >> status.log; done ) &
( while read n mmin maxe; do s=$(date +%s); nice -n 19 nauty-geng -ctq $n $mmin:$maxe | nice -n 19 ./eus > g4_n$n.txt; echo "girth4 n=$n m>=$mmin $(( $(date +%s)-s ))s $(TZ=America/New_York date +%H:%M)" >> status.log; done < g4bounds.txt ) &
wait
echo "all done $(TZ=America/New_York date +%H:%M)" >> status.log
