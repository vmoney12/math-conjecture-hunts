// Generic: a(n) = #{(k,m): k,m>0, n = pi(f(k)) + pi(g(m))}. f,g in {T: k(k+1)/2, S: k^2, P: k(3k-1)/2, O: k(k+1), Q: 1+k(k+1)/2}
// ./sg F G N0 N1   prints n in [N0,N1], n>=2, with a(n)<=1
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <primesieve.h>
typedef unsigned long long u64;
#define S (1ULL<<23)
static u64 ev(char t,u64 k){ switch(t){case 'T':return k*(k+1)/2; case 'S':return k*k; case 'P':return k*(3*k-1)/2; case 'O':return k*(k+1); case 'Q':return 1+k*(k+1)/2; case 'H':return k*k/2; case 'R':return 3*k*k/2; case 'U':return (k*k+1)/2;} return 0; }
static u64 build(char t,u64 N,u64*A){ u64 n=0,prevx=0,pc=0; for(u64 k=1;;k++){ u64 x=ev(t,k); if(x>prevx) pc+=primesieve_count_primes(prevx+1,x); prevx=x; if(pc>N) break; A[n++]=pc; } return n; }
int main(int c,char**v){ char F=v[1][0], G=v[2][0]; u64 N0=strtoull(v[3],0,10), N1=strtoull(v[4],0,10);
  u64 *A=malloc(8*4000000ULL), *B=malloc(8*4000000ULL); u64 na=build(F,N1,A), nb=build(G,N1,B);
  fprintf(stderr,"na=%llu nb=%llu first A %llu %llu %llu B %llu %llu %llu\n",na,nb,A[0],A[1],A[2],B[0],B[1],B[2]);
  u64 *ptr=calloc(na,8); uint8_t *cnt=malloc(S); u64 ones=0,zeros=0;
  if(N0==1){ /* print first 30 for checking */ }
  for(u64 L=N0; L<=N1; L+=S){ u64 R=L+S-1; if(R>N1) R=N1; memset(cnt,0,S);
    for(u64 i=0;i<na;i++){ u64 a=A[i]; if(a>R) break; u64 j=ptr[i]; while(j<nb && a+B[j]<L) j++; ptr[i]=j;
      for(; j<nb; j++){ u64 s=a+B[j]; if(s>R) break; uint8_t *p=cnt+(s-L); if(*p<255) (*p)++; } }
    if(L==1){ printf("first30:"); for(u64 n=1;n<=30;n++) printf(" %u",cnt[n-1]); printf("\n"); }
    for(u64 n=L;n<=R;n++){ unsigned x=cnt[n-L]; if(n<2) continue; if(x==0){zeros++; printf("ZERO n=%llu\n",n);} else if(x==1){ones++; printf("ONE n=%llu\n",n);} }
    if(((L/S)%16)==15){ printf("progress to %llu ones=%llu zeros=%llu\n",R,ones,zeros); fflush(stdout);} }
  printf("DONE %c %c [%llu,%llu] ones=%llu zeros=%llu\n",F,G,N0,N1,ones,zeros);
}
