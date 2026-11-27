#!/bin/bash
cd /home/user/ci/szw
echo "start $(TZ=America/New_York date +%H:%M)" > n11/status.log
seq 0 3 | xargs -P 4 -I{} sh -c 'nauty-geng -Cq 11 {}/4 | ./sz n11/low{}.txt > n11/part{}.out && echo "part {} done $(TZ=America/New_York date +%H:%M)" >> n11/status.log'
echo "all done $(TZ=America/New_York date +%H:%M)" >> n11/status.log
