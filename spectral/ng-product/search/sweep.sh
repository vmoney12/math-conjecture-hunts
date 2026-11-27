for n in 12 13 14 15 16 18 20 22 24; do
  kmax=$(( (n-1)/2 )); for k in $(seq 2 $kmax); do ./anneal $n $k 20 100000 $((n*100+k)); done
done
