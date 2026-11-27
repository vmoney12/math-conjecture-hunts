#!/bin/bash
cd /home/user/work/adm/gp
for n in 17 18 19 20; do nice -n 5 ./gengp -C -d3 -tf $n 2> g5p_$n.err | ../adm > g5p_$n.txt; echo "girth5 $n done: $(wc -l < g5p_$n.txt) found; $(tail -n 1 g5p_$n.err) $(date +%H:%M)"; done
echo "g5 more finished"
