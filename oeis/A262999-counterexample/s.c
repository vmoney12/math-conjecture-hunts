// A262999: a(n) = #{(k,m): k,m>0, n = pi(k(k+1)/2) + pi(m^2)}.  ./s N  -> lists n<=N with a(n)<=1
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <primesieve.h>
typedef unsigned long long u64;
int main(int c,char**v){ u64 N=strtoull(v[1],0,10);
  // find X with pi(X) > N: grow
  u64 *A=malloc(sizeof(u64)*2000000), *B=malloc(sizeof(u64)*2000000); u64 na=0, nb=0;
  { u64 prevx=0, pc=0; for(u64 k=1;;k++){ u64 T=k*(k+1)/2; pc+= (T>prevx)? primesieve_count_primes(prevx+1,T):0; prevx=T; if(pc>N) break; A[na++]=pc; } }
  { u64 prevx=0, pc=0; for(u64 m=1;;m++){ u64 S=m*m; pc+= primesieve_count_primes(prevx+1,S); prevx=S; if(pc>N) break; B[nb++]=pc; } }
  fprintf(stderr,"na=%llu nb=%llu A[0..5]=%llu %llu %llu %llu %llu B[0..5]=%llu %llu %llu %llu %llu\n",na,nb,A[0],A[1],A[2],A[3],A[4],B[0],B[1],B[2],B[3],B[4]);
  uint8_t *cnt=calloc(N+1,1);
  for(u64 i=0;i<na;i++){ u64 a=A[i]; for(u64 j=0;j<nb;j++){ u64 s=a+B[j]; if(s>N) break; if(cnt[s]<255) cnt[s]++; } }
  printf("first:"); for(u64 n=1;n<=25;n++) printf(" %u",cnt[n]); printf("\n");
  u64 zeros=0, ones=0; unsigned mn=255; u64 mnat=0;
  for(u64 n=2;n<=N;n++){ if(cnt[n]==0){zeros++; printf("ZERO n=%llu\n",n);} else if(cnt[n]==1){ones++; printf("ONE n=%llu\n",n);} 
    if(n>=1000000 && cnt[n]<mn){mn=cnt[n]; mnat=n;} }
  printf("DONE N=%llu zeros(n>1)=%llu ones=%llu min a(n) for n>=10^6: %u at n=%llu\n",N,zeros,ones,mn,mnat);
}
