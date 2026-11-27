// Max Euler Sombor index EUS = sum_{uv in E} sqrt(du^2+dv^2+du*dv) over connected graphs of order n and girth g
// (Das-Bera MATCH 95(3) 2026 open problem; Khanra-Das MATCH 94 (2025) Problem 1). Reads graph6 (connected graphs).
// Computes girth exactly by BFS from every vertex. Per girth: count, max EUS, number of maximisers, and their graph6.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#define MX 32
#define MAXW 64
int n; uint32_t A[MX]; int deg[MX];
static int girth(void){ int best=1000; int dist[MX], par[MX], q[MX];
  for(int s=0;s<n;s++){ for(int i=0;i<n;i++) dist[i]=-1; dist[s]=0; par[s]=-1; int h=0,t=0; q[t++]=s;
    while(h<t){ int u=q[h++]; if(2*dist[u]+1>=best) break;
      for(uint32_t f=A[u]; f; f&=f-1){ int w=__builtin_ctz(f); if(w==par[u]) continue;
        if(dist[w]<0){ dist[w]=dist[u]+1; par[w]=u; q[t++]=w; }
        else { int c=dist[u]+dist[w]+1; if(c<best) best=c; } } } }
  return best; }
int main(int argc,char**argv){ char line[256]; long cnt[MAXW+2]={0}; double mx[MAXW+2]; long nmx[MAXW+2]={0}; char win[MAXW+2][8][64];
  for(int g=0;g<=MAXW+1;g++) mx[g]=-1;
  int nn=0;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; if(!line[0]) continue; n=line[0]-63; nn=n;
    memset(A,0,sizeof A); int k=0;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ int byte=1+k/6, bit=5-k%6; if(((line[byte]-63)>>bit)&1){A[i]|=1u<<j;A[j]|=1u<<i;} k++; }
    for(int i=0;i<n;i++) deg[i]=__builtin_popcount(A[i]);
    int g=girth(); if(g>MAXW) g=MAXW+1; // MAXW+1 = acyclic
    double s=0; for(int u=0;u<n;u++) for(uint32_t f=A[u]&~((2u<<u)-1); f; f&=f-1){ int v=__builtin_ctz(f); double a=deg[u],b=deg[v]; s+=sqrt(a*a+b*b+a*b); }
    cnt[g]++;
    if(s>mx[g]+1e-9){ mx[g]=s; nmx[g]=1; strcpy(win[g][0],line); }
    else if(fabs(s-mx[g])<=1e-9){ if(nmx[g]<8) strcpy(win[g][nmx[g]],line); nmx[g]++; }
  }
  for(int g=3;g<=MAXW+1;g++) if(cnt[g]){ printf("n=%d girth=%s%d graphs=%ld maxEUS=%.9f maximisers=%ld :",nn,g==MAXW+1?"acyclic":"",g==MAXW+1?0:g,cnt[g],mx[g],nmx[g]);
    for(int i=0;i<nmx[g]&&i<8;i++) printf(" %s",win[g][i]); printf("\n"); }
}
