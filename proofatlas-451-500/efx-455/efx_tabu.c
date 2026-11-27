// Tabu local search on integer valuations minimising #EFX allocations, starting from a matrix file.
// Each step tries every single-entry change V[i][g] -> x (x in 1..R), takes the best non-tabu move.
// Usage: efx_tabu n m R matrixfile seconds
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define MAXN 6
#define MAXM 12
int n,m,R; int V[MAXN][MAXM]; int S[MAXN][1<<MAXM], MN[MAXN][1<<MAXM]; int mask[MAXN]; long cntE, cap;
void pre(void){ int full=1<<m; for(int i=0;i<n;i++){ S[i][0]=0; MN[i][0]=1<<29; for(int s=1;s<full;s++){ int g=__builtin_ctz(s), t=s&(s-1); S[i][s]=S[i][t]+V[i][g]; MN[i][s]= t? (MN[i][t]<V[i][g]?MN[i][t]:V[i][g]) : V[i][g]; } } }
static inline int isefx(void){ for(int i=0;i<n;i++){ int own=S[i][mask[i]]; for(int j=0;j<n;j++){ if(j==i||!mask[j]) continue; if(S[i][mask[j]]-MN[i][mask[j]]>own) return 0; } } return 1; }
void dfs(int g){ if(cntE>cap) return; if(g==m){ cntE+=isefx(); return; } for(int a=0;a<n;a++){ mask[a]|=1<<g; dfs(g+1); mask[a]&=~(1<<g); } }
long count(long c){ pre(); memset(mask,0,sizeof mask); cntE=0; cap=c; dfs(0); return cntE; }
int tabu[MAXN][MAXM];
int main(int argc,char**argv){ n=atoi(argv[1]); m=atoi(argv[2]); R=atoi(argv[3]); FILE*f=fopen(argv[4],"r"); double secs=atof(argv[5]);
  for(int i=0;i<n;i++) for(int g=0;g<m;g++) if(fscanf(f,"%d",&V[i][g])!=1) return 1; fclose(f);
  time_t t0=time(0); long cur=count(1L<<60), best=cur; printf("start #EFX=%ld\n",cur); fflush(stdout);
  for(int step=1; difftime(time(0),t0)<secs; step++){
    long bc=1L<<60; int bi=-1,bg=-1,bx=-1;
    for(int i=0;i<n;i++) for(int g=0;g<m;g++){ if(tabu[i][g]>step) continue; int old=V[i][g];
      for(int x=1;x<=R;x++){ if(x==old) continue; V[i][g]=x; long c=count(bc); if(c<bc){ bc=c; bi=i; bg=g; bx=x; } }
      V[i][g]=old; if(difftime(time(0),t0)>=secs) break; }
    if(bi<0) break;
    V[bi][bg]=bx; cur=bc; tabu[bi][bg]=step+7;
    printf("step %d set V[%d][%d]=%d #EFX=%ld\n",step,bi,bg,bx,cur); fflush(stdout);
    if(cur<best){ best=cur; printf("BEST %ld\n",best); for(int a=0;a<n;a++){ for(int b=0;b<m;b++) printf("%d ",V[a][b]); printf("\n"); } fflush(stdout); }
    if(cur==0){ printf("COUNTEREXAMPLE\n"); for(int a=0;a<n;a++){ for(int b=0;b<m;b++) printf("%d ",V[a][b]); printf("\n"); } return 0; }
  }
  printf("end best %ld\n",best); return 0; }
