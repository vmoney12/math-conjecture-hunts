#!/bin/bash
n=$1;k=$2; D=$(dirname $0)
mapfile -t SP < <(python3 $D/special.py $n $k | awk '{print $2}' | nauty-labelg -q 2>/dev/null)
$D/gen $n $k | nauty-labelg -q 2>/dev/null | sort -u | $D/scr "${SP[0]}" "${SP[1]}" "${SP[2]}"
