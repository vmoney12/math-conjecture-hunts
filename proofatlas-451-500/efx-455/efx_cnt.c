// EFX adversary on integer valuations: minimise the NUMBER of EFX allocations (a counterexample has 0).
// Usage: efx_cnt n m R seed seconds
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define MAXN 6
#define MAXM 12
int n,m,R; int V[MAXN][MAXM]; int S[MAXN][1<<MAXM], MN[MAXN][1<<MAXM]; int mask[MAXN]; long cntE;
static unsigned long long rs; static inline double ur(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0);}
void pre(void){ int full=1<<m; for(int i=0;i<n;i++){ S[i][0]=0; MN[i][0]=1<<29; for(int s=1;s<full;s++){ int g=__builtin_ctz(s), t=s&(s-1); S[i][s]=S[i][t]+V[i][g]; MN[i][s]= t? (MN[i][t]<V[i][g]?MN[i][t]:V[i][g]) : V[i][g]; } } }
static inline int isefx(void){ for(int i=0;i<n;i++){ int own=S[i][mask[i]]; for(int j=0;j<n;j++){ if(j==i||!mask[j]) continue; if(S[i][mask[j]]-MN[i][mask[j]]>own) return 0; } } return 1; }
long cap;
void dfs(int g){ if(cntE>cap) return; if(g==m){ cntE+=isefx(); return; } for(int a=0;a<n;a++){ mask[a]|=1<<g; dfs(g+1); mask[a]&=~(1<<g); } }
long count(long c){ pre(); memset(mask,0,sizeof mask); cntE=0; cap=c; dfs(0); return cntE; }
int main(int argc,char**argv){ n=atoi(argv[1]); m=atoi(argv[2]); R=atoi(argv[3]); rs=strtoull(argv[4],0,10)*0x9E3779B97F4A7C15ULL+7; double secs=atof(argv[5]);
  time_t t0=time(0); long gbest=1L<<60; int GB[MAXN][MAXM]; long nev=0, restarts=0;
  while(difftime(time(0),t0)<secs){ restarts++;
    for(int i=0;i<n;i++) for(int g=0;g<m;g++) V[i][g]=1+(int)(ur()*R);
    long cur=count(1L<<60); double T=3.0;
    for(int it=0; it<20000 && difftime(time(0),t0)<secs; it++){
      int i=(int)(ur()*n), g=(int)(ur()*m), old=V[i][g];
      if(ur()<0.3) V[i][g]=1+(int)(ur()*R); else { int d=1+(int)(ur()*3); V[i][g]+= (ur()<0.5?-d:d); if(V[i][g]<1) V[i][g]=1; if(V[i][g]>R) V[i][g]=R; }
      if(V[i][g]==old) continue;
      long capc = cur + (long)(T*8) + 2; // anything above this would be rejected anyway (almost surely)
      long c=count(capc); nev++;
      if(c<=cur || ur()<exp(-(double)(c-cur)/T)){ cur=c; } else V[i][g]=old;
      T*=0.9997; if(T<0.3) T=0.3;
      if(cur<gbest){ gbest=cur; memcpy(GB,V,sizeof GB); printf("t=%.0f best #EFX=%ld\n",difftime(time(0),t0),gbest); for(int a=0;a<n;a++){ for(int b=0;b<m;b++) printf("%d ",V[a][b]); printf("\n"); } fflush(stdout); }
      if(cur==0){ printf("COUNTEREXAMPLE (0 EFX allocations)\n"); fflush(stdout); return 0; }
    }
  }
  fprintf(stderr,"evals %ld restarts %ld best %ld\n",nev,restarts,gbest); return 0; }
