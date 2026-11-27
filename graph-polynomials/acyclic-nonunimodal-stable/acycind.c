// For each graph6 line: print "A: a0..ad | I: i0..ik" (acyclic and independence polynomials).
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
static int n; static uint32_t adj[32];
static void parse(const char*s){ n=s[0]-63; memset(adj,0,sizeof adj); const char*p=s+1; int bits=0,val=0;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bits==0){val=*p++-63;bits=6;} bits--; if((val>>bits)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;} } }
int main(){ char line[256]; uint8_t *ec=malloc(1u<<24);
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\r\n")]=0; if(!line[0]) continue; parse(line);
    uint32_t full=(1u<<n)-1; long a[33]={0}, ind[33]={0}; a[0]=1; ind[0]=1; ec[0]=0;
    for(uint32_t S=1;S<=full;S++){ int v=__builtin_ctz(S); uint32_t r=S&(S-1); ec[S]=ec[r]+__builtin_popcount(adj[v]&r);
      int k=__builtin_popcount(S); if(ec[S]==0) ind[k]++; if(ec[S]>k-1) continue;
      int comp=0; uint32_t left=S;
      while(left){ uint32_t R=left&-left, fr=R; while(fr){ uint32_t nx=0,f=fr; while(f){int u=__builtin_ctz(f); f&=f-1; nx|=adj[u];} nx&=left&~R; R|=nx; fr=nx; } left&=~R; comp++; }
      if(ec[S]==k-comp) a[k]++; }
    int ha=n; while(ha>0&&!a[ha]) ha--; int hi=n; while(hi>0&&!ind[hi]) hi--;
    printf("%s A",line); for(int k=0;k<=ha;k++) printf(" %ld",a[k]); printf(" I"); for(int k=0;k<=hi;k++) printf(" %ld",ind[k]); printf("\n"); }
  return 0; }
