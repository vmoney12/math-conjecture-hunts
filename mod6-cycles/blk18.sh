#!/bin/bash
# exact b(17) below 25, then denser-than-1.5 blocks on 18 vertices (e >= 26)
for e in 24 23; do
  c=$(nice -n 5 nauty-geng -Ctf -q 17 $e:$e | ./cl2 3 4 | tee b34_17_$e.txt | wc -l); echo "C34 a=17 e=$e count=$c $(date +%H:%M)"; [ "$c" -gt 0 ] && break
done
for e in 26 27 28 29 30 31 32 33 34; do
  c=$(nice -n 5 nauty-geng -Ctf -q 18 $e:$e | ./cl2 3 4 | tee b34_18_$e.txt | wc -l); echo "C34 a=18 e=$e count=$c $(date +%H:%M)"
done
echo "blk18 done"
