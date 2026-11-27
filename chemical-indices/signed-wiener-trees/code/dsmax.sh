#!/bin/bash
# prints n and max W_* over double stars S(a,b), a+b=n-2, a,b>=1
n=$1; best=0; bw=""
for a in $(seq 1 $(( (n-2)/2 ))); do b=$((n-2-a)); arr="0 1"; for i in $(seq 1 $a); do arr="$arr 1"; done; for i in $(seq 1 $b); do arr="$arr 2"; done
 w=$(echo "$arr" | ./sw 0 | awk '/HIT/{print $3}'); if [ "$w" -gt "$best" ]; then best=$w; bw="$a,$b"; fi; echo "  S($a,$b) $w" >&2; done
echo "$n $best $bw"
