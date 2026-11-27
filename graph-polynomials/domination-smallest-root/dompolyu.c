// read graph6, print distinct domination polynomials (coefficients d_0..d_n) with one example graph
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
typedef unsigned long long u64;
#define HS (1u<<22)
static u64 tab[HS][13]; static char ex[HS][24]; static unsigned char used[HS];
int main(){ char line[256]; static unsigned U[1<<12]; u64 cnt=0;
 while(fgets(line,sizeof line,stdin)){ char*p=line; int n=p[0]-63; p++; unsigned N[16]; for(int i=0;i<n;i++)N[i]=1u<<i; int val=0,k=6;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){ if(k==6){val=*p++-63;k=0;} if((val>>(5-k))&1){N[i]|=1u<<j;N[j]|=1u<<i;} k++; }
  u64 d[13]; memset(d,0,sizeof d); unsigned full=(1u<<n)-1; U[0]=0;
  for(unsigned S=1;S<=full;S++){ int v=__builtin_ctz(S); U[S]=U[S&(S-1)]|N[v]; if(U[S]==full) d[__builtin_popcount(S)]++; }
  cnt++; d[12]=n;
  u64 h=1469598103934665603ULL; for(int i=0;i<13;i++){h^=d[i];h*=1099511628211ULL;}
  unsigned b=h&(HS-1); while(used[b] && memcmp(tab[b],d,sizeof d)) b=(b+1)&(HS-1);
  if(!used[b]){used[b]=1;memcpy(tab[b],d,sizeof d); line[strcspn(line,"\n")]=0; strncpy(ex[b],line,23);}
 }
 for(unsigned b=0;b<HS;b++) if(used[b]){ printf("%s",ex[b]); for(int i=0;i<=(int)tab[b][12];i++) printf(" %llu",tab[b][i]); printf("\n"); }
 fprintf(stderr,"graphs %llu\n",cnt); return 0; }
