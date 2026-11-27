// EFX adversarial search where goods come in k classes (goods in a class are identical for every agent).
// Allocation = for each class t, a split of its count c[t] among n agents.
// Score = min over allocations of max_{i!=j, X_j nonempty} [v_i(X_j) - min_{g in X_j} v_i(g) - v_i(X_i)], normalized by mean total.
// Score > 0 means no EFX allocation.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define MAXN 6
#define MAXK 8
int n,k,c[MAXK]; double V[MAXN][MAXK];
int cnt[MAXN][MAXK]; double best; int soft=0; double tau=0.01, norm=1, acc;
static unsigned long long rs;
static inline double ur(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0);}
static void leaf(void){
  double val[MAXN][MAXN]; // val[i][j] = v_i(X_j)
  double mx=-1e300;
  for(int i=0;i<n;i++) for(int j=0;j<n;j++){ double s=0; for(int t=0;t<k;t++) s+=cnt[j][t]*V[i][t]; val[i][j]=s; }
  for(int i=0;i<n;i++){ for(int j=0;j<n;j++){ if(i==j) continue; double mn=1e300; int ne=0;
      for(int t=0;t<k;t++) if(cnt[j][t]){ ne=1; if(V[i][t]<mn) mn=V[i][t]; }
      if(!ne) continue; double d=val[i][j]-mn-val[i][i]; if(d>mx){ mx=d; if(!soft && mx>=best) return; } } }
  if(mx<best) best=mx;
  if(soft) acc+=exp(-(mx/norm)/tau);
}
// distribute class t starting from agent a with remaining r
static void rec(int t,int a,int r){
  if(t==k){ leaf(); return; }
  if(a==n-1){ cnt[a][t]=r; rec(t+1,0,c[t+1<k?t+1:0]); cnt[a][t]=0; return; }
  for(int x=0;x<=r;x++){ cnt[a][t]=x; rec(t,a+1,r-x); } cnt[a][t]=0;
}
double hard;
double score(void){ double tot=0; for(int i=0;i<n;i++) for(int t=0;t<k;t++) tot+=c[t]*V[i][t]; norm=tot/n;
  memset(cnt,0,sizeof cnt); best=1e300; acc=0; rec(0,0,c[0]); hard=best/norm;
  if(soft) return -tau*log(acc); return hard; }
int main(int argc,char**argv){
  n=atoi(argv[1]); k=atoi(argv[2]); int cmax=atoi(argv[3]); long iters=atol(argv[4]); rs=strtoull(argv[5],0,10)*0x9E3779B97F4A7C15ULL+1; double secs=atof(argv[6]); if(argc>7){ soft=1; tau=atof(argv[7]); }
  time_t t0=time(0); double gb=-1e9; double GV[MAXN][MAXK]; int GC[MAXK]; long nev=0;
  while(difftime(time(0),t0)<secs){
    for(int t=0;t<k;t++) c[t]=1+(int)(ur()*cmax);
    for(int i=0;i<n;i++) for(int t=0;t<k;t++) V[i][t]=0.05+ur();
    double cur=score(); double curh=hard; double T=0.02;
    for(long it=0;it<iters&&difftime(time(0),t0)<secs;it++){
      int mv=(ur()<0.15); int i=(int)(ur()*n), t=(int)(ur()*k); double old=V[i][t]; int oc=c[t];
      if(mv){ c[t]+= (ur()<0.5?-1:1); if(c[t]<1||c[t]>cmax){ c[t]=oc; continue; } }
      else { V[i][t]=old*exp((ur()-0.5)); if(V[i][t]<1e-3) V[i][t]=1e-3; }
      double s=score(); nev++; double sh=hard;
      if(s>=cur||ur()<exp((s-cur)/T)){ cur=s; curh=sh; } else { V[i][t]=old; c[t]=oc; }
      T*=0.9995;
      if(curh>gb){ gb=curh; memcpy(GV,V,sizeof GV); memcpy(GC,c,sizeof GC); }
      if(curh>0){ printf("COUNTEREXAMPLE score=%.9g\ncounts:",curh); for(int a=0;a<k;a++) printf(" %d",c[a]); printf("\n");
        for(int a=0;a<n;a++){ for(int b=0;b<k;b++) printf("%.12g ",V[a][b]); printf("\n"); } fflush(stdout); return 0; }
    }
  }
  fprintf(stderr,"evals %ld\n",nev);
  printf("n=%d k=%d best=%.6g counts:",n,k,gb); for(int a=0;a<k;a++) printf(" %d",GC[a]); printf("\n");
  for(int a=0;a<n;a++){ for(int b=0;b<k;b++) printf("%.6g ",GV[a][b]); printf("\n"); }
  return 0;
}
