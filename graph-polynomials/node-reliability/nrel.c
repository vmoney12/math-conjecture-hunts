// Node reliability nRel(G;p) = sum_k c_k p^k (1-p)^{n-k}, c_k = # connected induced k-subsets (k>=1).
// Substitute p = x/(1+x): sign tests on integer polynomials in x over (0,inf).
//   fixed points in (0,1):   H_j = c_{j+1} - C(n-1,j)
//   nRel' sign:              D1_j = (j+1)c_{j+1} + (j-n)c_j
//   nRel'' sign:             D2_j = (j+1)D1_{j+1} + (j-n+1)D1_j
// Modes: nrel g  (graph6 on stdin, connected graphs)   nrel t  (gentreeg -p parent arrays)
// Prints candidates: FIX (>=2 cut vertices and Descartes bound on fixed points >=3),
// INF (tree whose Descartes bound on inflection points != 1), DEC (max interval of decrease > THR).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long long ll;
#define MAXN 32
static ll binom[MAXN+1][MAXN+1];
static double THR=0.45;
static long long cnt=0, fixc=0, infc=0, decc=0, ninfl1=0, withdec=0; static double maxdec=0; static char maxdecg[256];
static int signvar(const ll *a,int len){ int v=0,last=0; for(int i=0;i<len;i++){ if(a[i]){ int s=a[i]>0?1:-1; if(last&&s!=last) v++; last=s; } } return v; }
static double evalx(const ll *a,int len,double x){ double r=0; for(int i=len-1;i>=0;i--) r=r*x+(double)a[i]; return r; }
// max length (in p) of an interval where D1(x(p))<0, by grid + bisection
static double maxdecrease(const ll *D1,int len){
  int G=400; double best=0, start=-1; double prev=evalx(D1,len,0);
  for(int i=1;i<=G;i++){
    double p=(double)i/G; if(i==G) p=1-1e-9;
    double x=p/(1-p); double v=evalx(D1,len,x)/pow(1+x,len); // scale-free sign
    double pp=(double)(i-1)/G;
    if(prev>=0 && v<0){ // root between pp and p
      double a=pp,b=p; for(int it=0;it<60;it++){ double m=(a+b)/2,xm=m/(1-m); if(evalx(D1,len,xm)>=0) a=m; else b=m; } start=(a+b)/2; }
    if(prev<0 && v>=0 && start>=0){
      double a=pp,b=p; for(int it=0;it<60;it++){ double m=(a+b)/2,xm=m/(1-m); if(evalx(D1,len,xm)<0) a=m; else b=m; } double end=(a+b)/2; if(end-start>best) best=end-start; start=-1; }
    prev=v;
  }
  if(start>=0 && 1-start>best) best=1-start;
  return best;
}
static void analyze(int n,const ll *c,int t,const char *name,int istree){
  cnt++;
  ll H[MAXN+1],D1[MAXN+2],D2[MAXN+2];
  for(int j=0;j<n;j++) H[j]=c[j+1]-binom[n-1][j];
  for(int j=0;j<=n;j++) D1[j]=(ll)(j+1)*(j+1<=n?c[j+1]:0)+(ll)(j-n)*c[j];
  D1[n+1]=0;
  for(int j=0;j<=n;j++) D2[j]=(ll)(j+1)*D1[j+1]+(ll)(j-n+1)*D1[j];
  int vf=signvar(H,n), v1=signvar(D1,n+1), v2=signvar(D2,n+1);
  if(t>=2 && vf>=3){ fixc++; printf("FIX %s n=%d t=%d vf=%d c",name,n,t,vf); for(int k=0;k<=n;k++) printf(" %lld",c[k]); printf("\n"); }
  if(istree && n>=4){ if(v2!=1){ infc++; printf("INF %s n=%d v2=%d c",name,n,v2); for(int k=0;k<=n;k++) printf(" %lld",c[k]); printf("\n"); } else ninfl1++; }
  if(v1>=2){ withdec++; double L=maxdecrease(D1,n+1); if(L>maxdec){ maxdec=L; strncpy(maxdecg,name,255); }
    if(L>THR){ decc++; printf("DEC %s n=%d len=%.6f c",name,n,L); for(int k=0;k<=n;k++) printf(" %lld",c[k]); printf("\n"); } }
}
int main(int argc,char **argv){
  for(int i=0;i<=MAXN;i++){ binom[i][0]=1; for(int j=1;j<=i;j++) binom[i][j]=binom[i-1][j-1]+(j<=i-1?binom[i-1][j]:0); }
  if(getenv("THR")) THR=atof(getenv("THR"));
  char mode=argv[1][0]; char line[1024];
  static char conn[1<<12];
  while(fgets(line,sizeof line,stdin)){
    line[strcspn(line,"\n")]=0; if(!line[0]) continue;
    ll c[MAXN+2]; memset(c,0,sizeof c); int n,t=0;
    if(mode=='g'){
      n=line[0]-63; int adj[16]={0}; int bits=0,val=0; const char *p=line+1;
      for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(!bits){val=*p++-63;bits=6;} bits--; if(val>>bits&1){adj[i]|=1<<j;adj[j]|=1<<i;} }
      int full=(1<<n)-1; conn[0]=0;
      for(int S=1;S<=full;S++){
        if(!(S&(S-1))){ conn[S]=1; c[1]++; continue; }
        int ok=0; for(int T=S;T;T&=T-1){ int v=__builtin_ctz(T); int R=S&~(1<<v); if(conn[R] && (adj[v]&R)){ ok=1; break; } }
        conn[S]=ok; if(ok) c[__builtin_popcount(S)]++;
      }
      t=n-(int)c[n-1]; if(n==1) t=0;
      if(!conn[full]) continue;
    } else {
      int par[MAXN+1]; n=0; char *q=line; while(*q){ while(*q==' ')q++; if(!*q)break; par[++n]=strtol(q,&q,10); }
      // DP: f_v(z)= z * prod_child (1+f_c(z)); process v=n..1 (parents have smaller index)
      static ll f[MAXN+1][MAXN+2]; int deg[MAXN+1]={0};
      for(int v=1;v<=n;v++){ memset(f[v],0,sizeof(ll)*(n+2)); f[v][1]=1; }
      for(int v=2;v<=n;v++){ deg[v]++; deg[par[v]]++; }
      for(int v=n;v>=2;v--){ int u=par[v]; ll tmp[MAXN+2]; memset(tmp,0,sizeof(ll)*(n+2));
        for(int a=1;a<=n;a++) if(f[u][a]){ tmp[a]+=f[u][a]; for(int b=1;a+b<=n;b++) if(f[v][b]) tmp[a+b]+=f[u][a]*f[v][b]; }
        memcpy(f[u],tmp,sizeof(ll)*(n+2)); }
      for(int v=1;v<=n;v++) for(int k=1;k<=n;k++) c[k]+=f[v][k];
      for(int v=1;v<=n;v++) if(deg[v]>=2) t++;
    }
    analyze(n,c,t,line,mode=='t' || getenv("ALLINF")!=NULL);
  }
  fprintf(stderr,"graphs %lld FIX %lld INF %lld (exactly-one-by-Descartes %lld) withdec %lld DEC>%.2f %lld maxdec %.6f at %s\n",cnt,fixc,infc,ninfl1,withdec,THR,decc,maxdec,maxdecg);
  return 0;
}
