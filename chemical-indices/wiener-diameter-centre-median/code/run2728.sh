#!/bin/bash
cd /home/user/ci/pr
echo "start $(TZ=America/New_York date +%H:%M)" > status.log
for n in 27 28; do
  seq 0 1 | xargs -P 2 -I{} sh -c "nauty-gentreeg -pq $n {}/2 | ./pr > out_${n}_{}.txt"
  echo "n=$n done $(TZ=America/New_York date +%H:%M)" >> status.log
done
echo "all done $(TZ=America/New_York date +%H:%M)" >> status.log
