#!/bin/bash
cd /home/user/ci/gup
echo "start13 $(TZ=America/New_York date +%H:%M)" > status13.log
seq 0 1 | xargs -P 2 -I{} sh -c 'nauty-geng -cq -D4 13 {}/2 | ./hm low_n13_{}.txt > part13_{}.out && echo "part {} done $(TZ=America/New_York date +%H:%M)" >> status13.log'
echo "all done $(TZ=America/New_York date +%H:%M)" >> status13.log
