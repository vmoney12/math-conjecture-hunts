for n in 9 10 11 12 13 14 15 16 17; do nauty-genquarticg -c $n 2>/dev/null | ./regw > /home/user/data/regw/c4_$n.txt; done
for n in 10 12 14; do nauty-geng -cq -d5 -D5 $n | ./regw > /home/user/data/regw/c5_$n.txt; done
for n in 11 12 13; do nauty-geng -cq -d6 -D6 $n | ./regw > /home/user/data/regw/c6_$n.txt; done
touch /home/user/data/regw/done2
