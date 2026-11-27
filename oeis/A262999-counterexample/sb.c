// A262999 blocked: ./sb N0 N1 -> scans n in [N0,N1], prints n with a(n)<=1, plus min a(n) stats per decade.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <primesieve.h>
typedef unsigned long long u64;
#define S (1ULL<<23)
int main(int c,char**v){ u64 N0=strtoull(v[1],0,10), N1=strtoull(v[2],0,10);
  u64 *A=malloc(sizeof(u64)*4000000), *B=malloc(sizeof(u64)*4000000); u64 na=0, nb=0;
  { u64 prevx=0, pc=0; for(u64 k=1;;k++){ u64 T=k*(k+1)/2; if(T>prevx) pc+=primesieve_count_primes(prevx+1,T); prevx=T; if(pc>N1) break; A[na++]=pc; } }
  { u64 prevx=0, pc=0; for(u64 m=1;;m++){ u64 Q=m*m; pc+=primesieve_count_primes(prevx+1,Q); prevx=Q; if(pc>N1) break; B[nb++]=pc; } }
  fprintf(stderr,"na=%llu nb=%llu\n",na,nb);
  u64 *ptr=calloc(na,sizeof(u64)); uint8_t *cnt=malloc(S);
  u64 ones=0, zeros=0; unsigned mn=255; u64 mnat=0; double sum=0;
  for(u64 L=N0; L<=N1; L+=S){ u64 R=L+S-1; if(R>N1) R=N1; memset(cnt,0,S);
    for(u64 i=0;i<na;i++){ u64 a=A[i]; if(a>R) break; u64 j=ptr[i]; while(j<nb && a+B[j]<L) j++; ptr[i]=j;
      for(; j<nb; j++){ u64 s=a+B[j]; if(s>R) break; uint8_t *p=cnt+(s-L); if(*p<255) (*p)++; } }
    for(u64 n=L;n<=R;n++){ unsigned x=cnt[n-L]; sum+=x; if(n<2) continue; if(x==0){zeros++; printf("ZERO n=%llu\n",n);} else if(x==1){ones++; printf("ONE n=%llu\n",n);} if(x<mn){mn=x;mnat=n;} }
    printf("block to %llu: ones=%llu zeros=%llu min=%u at %llu, mean in block %.2f\n",R,ones,zeros,mn,mnat,sum/(double)(R-L+1)); fflush(stdout); sum=0; mn=255; }
  printf("DONE [%llu,%llu] ones=%llu zeros=%llu\n",N0,N1,ones,zeros);
}
