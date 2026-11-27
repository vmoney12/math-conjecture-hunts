#!/bin/bash
cd /home/user/work/mod6
for e in 31 32 33 34; do
  c=$(nice -n 5 nauty-geng -Ctf -q 18 $e:$e | ./cl2 3 4 | tee b34_18_$e.txt | wc -l); echo "C34 a=18 e=$e count=$c $(date +%H:%M)"
done
echo "blk18 done"
