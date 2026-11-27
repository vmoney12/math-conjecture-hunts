// print independence polynomial coefficients of each graph6 graph (n<=16)
#include <stdio.h>
#include <string.h>
#include <stdint.h>
static int n; static uint32_t adj[32];
static void parse(const char*s){ n=s[0]-63; memset(adj,0,sizeof adj); const char*p=s+1; int bits=0,val=0;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bits==0){val=*p++-63;bits=6;} bits--; if((val>>bits)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;} } }
static long c[33];
static void rec(uint32_t avail,int k){ c[k]++; while(avail){ int v=__builtin_ctz(avail); avail&=avail-1; rec(avail&~adj[v],k+1);} }
int main(){ char line[256]; while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\r\n")]=0; if(!line[0])continue; parse(line);
  memset(c,0,sizeof c); rec((1u<<n)-1,0); int h=n; while(h>0&&!c[h]) h--; printf("%d",n); for(int k=0;k<=h;k++) printf(" %ld",c[k]); printf("\n"); } return 0; }
