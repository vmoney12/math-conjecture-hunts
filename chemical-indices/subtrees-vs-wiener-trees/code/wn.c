// For each tree (gentreeg -p parent arrays) print: degree-count key, Wiener index, number of subtrees
#include <stdio.h>
#include <string.h>
typedef unsigned long long u64;
int main(){ static char buf[1<<16]; int par[64],sz[64],deg[64]; u64 f[64];
 while(fgets(buf,sizeof buf,stdin)){ int n=0; char*p=buf;
  while(*p){ while(*p==' ')p++; if(*p<'0'||*p>'9')break; int v=0; while(*p>='0'&&*p<='9'){v=v*10+(*p-'0');p++;} par[++n]=v; }
  if(!n)continue;
  for(int i=1;i<=n;i++){sz[i]=1;deg[i]=0;f[i]=1;}
  for(int i=2;i<=n;i++){deg[i]++;deg[par[i]]++;}
  u64 W=0,N=0;
  for(int i=n;i>=2;i--){ sz[par[i]]+=sz[i]; W+=(u64)sz[i]*(n-sz[i]); }
  for(int i=n;i>=1;i--){ N+=f[i]; if(i>1) f[par[i]]*=(1+f[i]); }
  int cnt[64]={0}; for(int i=1;i<=n;i++)cnt[deg[i]]++;
  for(int d=1;d<n;d++)printf("%d.",cnt[d]); printf(" %llu %llu\n",W,N);
 }}
