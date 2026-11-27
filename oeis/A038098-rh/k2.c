// A038098 part (ii): pi(n^2)/n^2 pairwise distinct; decreasing for n > 15646. Checks n <= N with libprimesieve.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <primesieve.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
int main(int c,char**v){ u64 N=atoll(v[1]);
  primesieve_iterator it; primesieve_init(&it);
  u64 cnt=0, p=primesieve_next_prime(&it);
  u64 prevpi=0, prevn=0; long fails=0; u64 lastfail=0;
  // keep min of v(n)=pi(n^2)/n^2 over n<=20000 for the distinctness argument
  u64 minpi=0,minn=0; int haveMin=0; int distinctOK=-1;
  for(u64 n=2;n<=N;n++){ u64 B=n*n; while(p<=B){ cnt++; p=primesieve_next_prime(&it); }
    if(prevn){ u128 lhs=(u128)cnt*prevn*prevn, rhs=(u128)prevpi*B; if(!(lhs<rhs)){ fails++; lastfail=prevn; if(prevn>15646) printf("FAIL n=%llu pi(n^2)=%llu pi((n+1)^2)=%llu\n",(unsigned long long)prevn,(unsigned long long)prevpi,(unsigned long long)cnt); } }
    if(n<=20000){ if(!haveMin || (u128)cnt*minn*minn < (u128)minpi*B){ minpi=cnt; minn=n; haveMin=1; } }
    if(n==20001){ distinctOK = ((u128)cnt*minn*minn < (u128)minpi*B); }
    if(n==1000000) printf("check pi(10^12)=%llu\n",(unsigned long long)cnt);
    if((n & ((1u<<18)-1))==0){ printf("progress n=%llu pi=%llu fails=%ld last=%llu\n",(unsigned long long)n,(unsigned long long)cnt,fails,(unsigned long long)lastfail); fflush(stdout);} 
    prevpi=cnt; prevn=n; }
  printf("DONE N=%llu pi(N^2)=%llu fails=%ld lastfail=%llu min_{n<=20000} at n=%llu, v(20001)<that min: %d\n",(unsigned long long)N,(unsigned long long)prevpi,fails,(unsigned long long)lastfail,(unsigned long long)minn,distinctOK);
  primesieve_free_iterator(&it); return 0; }
