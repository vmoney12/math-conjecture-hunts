#!/bin/bash
# 15-vertex pruned run in 12 resumable parts; a part is done when its .done file exists
cd /home/user/work/adm/gp
for r in $(seq $1 2 11); do
  [ -f p15m_$r.done ] && continue
  ./gengp -C -d3 -q 15 $r/12 2>p15m_$r.err | ../adm > p15m_$r.txt && touch p15m_$r.done
  echo "part $r of 12 done: $(wc -l < p15m_$r.txt) graphs $(date +%H:%M)"
done
echo "p15 finished half $1"
