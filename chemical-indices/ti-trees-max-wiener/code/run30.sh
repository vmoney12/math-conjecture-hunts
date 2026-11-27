#!/bin/bash
# Wait for the Steiner jobs, then enumerate every tree of order 30 for the max-Wiener TI tree (8 splits, 4 at a time)
cd /home/user/ci/timax
until [ -f /home/user/ci/swinv/exp/done.log ] && [ "$(wc -l < /home/user/ci/swinv/exp/done.log)" -ge 15 ]; do sleep 20; done
echo "start $(TZ=America/New_York date +%H:%M)" > n30/status.log
seq 0 7 | xargs -P 4 -I{} sh -c 'nauty-gentreeg -pq 30 {}/8 | ./ti > n30/part{}.out && echo "part {} done $(TZ=America/New_York date +%H:%M)" >> n30/status.log'
echo "all done $(TZ=America/New_York date +%H:%M)" >> n30/status.log
