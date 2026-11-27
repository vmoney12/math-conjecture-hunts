#!/bin/bash
cd /home/user/work/adm/gp
nice -n 5 ./gengp -C -d3 -D3 22 2> cub22p.err | ../adm > cub22p.txt; echo "cubic 22 done: $(wc -l < cub22p.txt) found; $(tail -n 1 cub22p.err) $(date +%H:%M)"
