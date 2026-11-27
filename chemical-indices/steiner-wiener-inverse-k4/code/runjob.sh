#!/bin/bash
cd /home/user/ci/swinv
n=$1; rm=$2; tag=$(echo "$n-$rm" | tr / _)
if [ "$n" = small ]; then
  for m in $(seq 4 26); do nauty-gentreeg -pq $m | ./swp 4 121799 exp/s$m.bits 2>>exp/small.log; done
  echo "small done" >> exp/done.log
else
  nauty-gentreeg -pq $n $rm | ./swp 4 121799 exp/$tag.bits 2>exp/$tag.log && echo "$n $rm done $(TZ=America/New_York date +%H:%M)" >> exp/done.log || echo "$n $rm FAILED" >> exp/done.log
fi
