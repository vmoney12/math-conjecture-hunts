#!/bin/bash
cd /home/user/work/adm/gp
for n in 24 26 28; do nice -n 5 ./gengp -C -d3 -D3 $n 2> cubp_$n.err | ../adm > cubp_$n.txt; echo "cubic $n done: $(wc -l < cubp_$n.txt) found; $(tail -n 1 cubp_$n.err) $(date +%H:%M)"; done
