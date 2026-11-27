#!/bin/bash
cd /home/user/ci/gup
echo "start14 $(TZ=America/New_York date +%H:%M)" > status14.log
seq 0 3 | xargs -P 3 -I{} sh -c 'nauty-geng -cq -D4 14 {}/4 | ./hm low_n14_{}.txt > part14_{}.out && echo "part {} done $(TZ=America/New_York date +%H:%M)" >> status14.log'
echo "all done $(TZ=America/New_York date +%H:%M)" >> status14.log
