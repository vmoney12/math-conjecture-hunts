// read graph6; output distinct (m, independence polynomial) pairs
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
typedef unsigned long long u64;
static int n; static unsigned adj[32]; static u64 s[33];
static void rec(unsigned cand,int k){ s[k]++; while(cand){int v=__builtin_ctz(cand);cand&=cand-1;rec(cand&~adj[v],k+1);} }
#define HS (1u<<20)
static u64 *tab; static unsigned char *used;
int main(){ char line[256]; tab=calloc((size_t)HS*14,8); used=calloc(HS,1); u64 cnt=0,uniq=0;
  while(fgets(line,sizeof line,stdin)){ char*p=line; n=p[0]-63; p++; memset(adj,0,sizeof adj); int val=0,k=6,m=0;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){ if(k==6){val=*p++-63;k=0;} if((val>>(5-k))&1){adj[i]|=1u<<j;adj[j]|=1u<<i;m++;} k++; }
    memset(s,0,sizeof s); rec((1u<<n)-1,0); cnt++;
    u64 key[14]; memset(key,0,sizeof key); key[0]=m; for(int i=0;i<=n;i++) key[i+1]=s[i];
    u64 h=1469598103934665603ULL; for(int i=0;i<14;i++){h^=key[i];h*=1099511628211ULL;}
    unsigned b=h&(HS-1); while(used[b] && memcmp(&tab[(size_t)b*14],key,sizeof key)) b=(b+1)&(HS-1);
    if(!used[b]){used[b]=1;memcpy(&tab[(size_t)b*14],key,sizeof key);uniq++;}
  }
  for(unsigned b=0;b<HS;b++) if(used[b]){ u64*q=&tab[(size_t)b*14]; printf("%llu",q[0]); for(int i=1;i<=n+1;i++) printf(" %llu",q[i]); printf("\n"); }
  fprintf(stderr,"graphs %llu unique %llu\n",cnt,uniq); return 0; }
