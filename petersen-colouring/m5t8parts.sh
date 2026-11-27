#!/bin/bash
# 48-vertex gluings of 5 copies of W, in 16 resumable parts
cd /home/user/work/pcol
for r in $(seq 0 15); do
  [ -f m5t8_$r.done ] && continue
  nauty-geng -c -d3 -D4 -q 13 22:22 $r/16 | python3 skel.py 5 > m5t8_$r.out 2>&1 && touch m5t8_$r.done
  echo "m5t8 part $r done: $(tail -1 m5t8_$r.out) $(date +%H:%M)"
done
echo "m5t8 finished"
