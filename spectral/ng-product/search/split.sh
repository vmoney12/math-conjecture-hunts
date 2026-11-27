# exhaustive over split graphs: A (a vertices, independent), B (b vertices, clique), all bipartite A-B graphs up to iso
for n in 12 13; do for a in $(seq 1 $((n-1))); do b=$((n-a)); echo "== n=$n a=$a b=$b"; nauty-genbg -q $a $b | ./ngps $a | grep -E 'SUM|VIOL|EQBAD'; done; done
