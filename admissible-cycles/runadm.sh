#!/bin/bash
# all 2-connected graphs with min degree >= 3 on 11 vertices, then cubic ones up to 20, then girth >= 5 ones up to 16
nice -n 5 nauty-geng -C -d3 -q 11 | ./adm > all11.txt 2> all11.err; echo "all11 done $(cat all11.err) $(date +%H:%M)"
for n in 12 14 16 18 20; do nice -n 5 nauty-geng -C -d3 -D3 -q $n | ./adm > cub$n.txt 2> cub$n.err; echo "cubic $n done $(cat cub$n.err) $(date +%H:%M)"; done
for n in 11 12 13 14 15 16; do nice -n 5 nauty-geng -C -d3 -tf -q $n | ./adm > g5_$n.txt 2> g5_$n.err; echo "girth5 $n done $(cat g5_$n.err) $(date +%H:%M)"; done
echo "runadm finished"
