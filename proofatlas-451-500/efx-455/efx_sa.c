// Adversarial search for additive EFX counterexamples (complete allocations of goods).
// Score(V) = min over all n^m allocations X of max_{i!=j, X_j nonempty} [ v_i(X_j) - min_{g in X_j} v_i(g) - v_i(X_i) ].
// Score > 0  <=> no EFX allocation exists (with strictly positive values EFX == EFX0).
// Simulated annealing maximizes Score / (total value).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define MAXN 6
#define MAXM 12
int n, m;
double V[MAXN][MAXM];
double S[MAXN][1<<MAXM], MN[MAXN][1<<MAXM];
int mask[MAXN];
double best_leaf; // current min over leaves
double RMAX=100; double W[MAXN][MAXM];
static unsigned long long rng_s;
static inline double urand(void){ rng_s ^= rng_s<<13; rng_s ^= rng_s>>7; rng_s ^= rng_s<<17; return (rng_s>>11)*(1.0/9007199254740992.0);}
void precompute(void){
  int full=1<<m;
  for(int i=0;i<n;i++){ double t=0; for(int g=0;g<m;g++) t+=V[i][g]; for(int g=0;g<m;g++) W[i][g]=V[i][g]/t; }
  for(int i=0;i<n;i++){ S[i][0]=0; MN[i][0]=1e300;
    for(int s=1;s<full;s++){ int g=__builtin_ctz(s); int t=s&(s-1);
      S[i][s]=S[i][t]+W[i][g]; MN[i][s]= (t? (MN[i][t]<W[i][g]?MN[i][t]:W[i][g]) : W[i][g]); } }
}
static void leaf(void){
  double mx=-1e300;
  for(int i=0;i<n;i++){ double own=S[i][mask[i]];
    for(int j=0;j<n;j++){ if(j==i||!mask[j]) continue;
      double d=S[i][mask[j]]-MN[i][mask[j]]-own; if(d>mx){ mx=d; if(mx>=best_leaf) return; } } }
  if(mx<best_leaf) best_leaf=mx;
}
static void dfs(int g){
  if(g==m){ leaf(); return; }
  // symmetry is not used (agents are distinct)
  for(int i=0;i<n;i++){ mask[i]|=1<<g; dfs(g+1); mask[i]&=~(1<<g); }
}
double score(void){ precompute(); memset(mask,0,sizeof mask); best_leaf=1e300; dfs(0);
  return best_leaf; }
int main(int argc,char**argv){
  n=atoi(argv[1]); m=atoi(argv[2]); long iters=atol(argv[3]); long nev=0; rng_s=strtoull(argv[4],0,10)*2654435761ULL+12345; double secs=atof(argv[5]); if(argc>6) RMAX=atof(argv[6]);
  time_t t0=time(0);
  double gbest=-1e9; double GB[MAXN][MAXM];
  while(difftime(time(0),t0)<secs){
    for(int i=0;i<n;i++) for(int g=0;g<m;g++) V[i][g]=1+urand()*(RMAX-1);
    double cur=score(); double T=0.02;
    for(long it=0;it<iters && difftime(time(0),t0)<secs;it++){
      int i=(int)(urand()*n), g=(int)(urand()*m); double old=V[i][g];
      double f=exp((urand()-0.5)*1.0); V[i][g]=old*f; if(V[i][g]<1) V[i][g]=1; if(V[i][g]>RMAX) V[i][g]=RMAX;
      double s=score(); nev++;
      if(s>=cur || urand()<exp((s-cur)/T)){ cur=s; } else V[i][g]=old;
      T*=0.999;
      if(cur>gbest){ gbest=cur; memcpy(GB,V,sizeof GB); }
      if(cur>0){ printf("COUNTEREXAMPLE score=%.9g\n",cur); for(int a=0;a<n;a++){for(int b=0;b<m;b++)printf("%.12g ",V[a][b]);printf("\n");} fflush(stdout); return 0; }
    }
  }
  fprintf(stderr,"evals %ld\n",nev); printf("n=%d m=%d best score=%.6g\n",n,m,gbest);
  for(int a=0;a<n;a++){for(int b=0;b<m;b++)printf("%.6g ",GB[a][b]);printf("\n");}
  return 0;
}
