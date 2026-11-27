#!/bin/bash
# After the order-30 run: enumerate every tree of order 32 for the max-Wiener TI tree (16 splits, 4 at a time)
cd /home/user/ci/timax
until grep -q "all done" n30/status.log; do sleep 15; done
echo "start $(TZ=America/New_York date +%H:%M)" > n32/status.log
seq 0 15 | xargs -P 4 -I{} sh -c 'nauty-gentreeg -pq 32 {}/16 | ./ti > n32/part{}.out && echo "part {} done $(TZ=America/New_York date +%H:%M)" >> n32/status.log'
echo "all done $(TZ=America/New_York date +%H:%M)" >> n32/status.log
