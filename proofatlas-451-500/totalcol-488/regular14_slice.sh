#!/bin/sh
# args: job  where job is  s6_<r> (6-regular n=14 slice r/256, tests d=6 and complement d=7) or s5_<r> (5-regular n=14 slice r/64, tests complement d=8)
S=/tmp/claude-0/-home-user/46c23a6a-36a5-53aa-b09c-b0ed8b6a5ccb/scratchpad/pa; R=/tmp/claude-0/-home-user/46c23a6a-36a5-53aa-b09c-b0ed8b6a5ccb/scratchpad/pa/color/reg2; export NODELIM=100000
j=$1; kind=${j%%_*}; r=${j#*_}
if [ $kind = s6 ]; then
  $S/bin/geng -q -d6 -D6 14 $r/256 > $R/tmp_$j.g6
  $S/color/totalc2 6 < $R/tmp_$j.g6 > $R/out_d6_$r.txt 2> $R/log_d6_$r.tmp && mv $R/log_d6_$r.tmp $R/log_d6_$r.txt
  $S/color/g6comp < $R/tmp_$j.g6 | $S/color/totalc2 6 > $R/out_d7_$r.txt 2> $R/log_d7_$r.tmp && mv $R/log_d7_$r.tmp $R/log_d7_$r.txt
else
  $S/bin/geng -q -d5 -D5 14 $r/64 > $R/tmp_$j.g6
  $S/color/g6comp < $R/tmp_$j.g6 | $S/color/totalc2 6 > $R/out_d8_$r.txt 2> $R/log_d8_$r.tmp && mv $R/log_d8_$r.tmp $R/log_d8_$r.txt
fi
rm -f $R/tmp_$j.g6
