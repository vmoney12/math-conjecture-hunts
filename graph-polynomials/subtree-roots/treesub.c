/* Brown–Mol subtree polynomial of trees: Phi_T(x)=sum_k s_k x^k.
   Conj 4.2: nonzero subtree roots lie in 1/2 <= |z+1/2| <= 1/2+(n-1)^{1/(n-1)}.
   Also tracks the largest root modulus per run, to test whether the star is the unique maximiser.
   Reads sparse6 trees on stdin. Prints FLAG lines and a summary. */
#include <stdio.h>
#include <string.h>
#include <math.h>
#include <complex.h>
#define MAXN 64
static int n; static int adjl[MAXN][MAXN], deg[MAXN];
static long long L[MAXN][MAXN+1]; static int dL[MAXN];
static long long PHI[MAXN+1];
static int parse_s6(const char*s){
  if(s[0]!=':') return -1; int i=1; n=s[i++]-63; if(n>62||n<1) return -1;
  int k=0; while((1<<k)<n) k++;
  memset(deg,0,sizeof deg);
  int v=0; int cur=0, bits=0; int ne=0;
  for(;;){
    /* read 1 bit */
    if(bits==0){ if(!s[i]||s[i]=='\n') break; cur=s[i++]-63; bits=6; }
    bits--; int b=(cur>>bits)&1;
    int x=0, ok=1;
    for(int j=0;j<k;j++){ if(bits==0){ if(!s[i]||s[i]=='\n'){ok=0;break;} cur=s[i++]-63; bits=6; } bits--; x=(x<<1)|((cur>>bits)&1); }
    if(!ok) break;
    if(b) v++;
    if(v>=n) break;
    if(x>v) v=x; else { if(x>=n) break; adjl[x][deg[x]++]=v; adjl[v][deg[v]++]=x; ne++; }
  }
  return ne;
}

static void dfs(int v,int par){ long long p[MAXN+1]={0}; int dp=1; p[1]=1;
  for(int t=0;t<deg[v];t++){ int u=adjl[v][t]; if(u==par) continue; dfs(u,v);
    long long q[MAXN+1]; memcpy(q,L[u],sizeof q); q[0]+=1; long long r[MAXN+1]={0};
    for(int i=0;i<=dp;i++) if(p[i]) for(int j=0;j<=dL[u];j++) r[i+j]+=p[i]*q[j];
    dp+=dL[u]; memcpy(p,r,sizeof r); }
  memcpy(L[v],p,sizeof p); dL[v]=dp; for(int i=0;i<=dp;i++) PHI[i]+=p[i]; }
static int aberth(double *c, int m, double complex *z){
  double R=0; for(int i=0;i<m;i++){ double t=pow(fabs(c[i]),1.0/(m-i)); if(t>R) R=t; } if(R==0) R=1;
  for(int i=0;i<m;i++) z[i]=R*cexp(I*(2*M_PI*i/m+0.4));
  for(int it=0;it<300;it++){ double mx=0;
    for(int i=0;i<m;i++){ double complex p=c[m], dp=0;
      for(int j=m-1;j>=0;j--){ dp=dp*z[i]+p; p=p*z[i]+c[j]; }
      double complex r=p/dp, s=0; for(int j=0;j<m;j++) if(j!=i) s+=1.0/(z[i]-z[j]);
      double complex w=r/(1.0-r*s); z[i]-=w; double a=cabs(w)/(cabs(z[i])+1e-300); if(a>mx) mx=a; }
    if(mx<1e-13) return 1; if(it>60 && mx<1e-9) return 2; }
  return 0; }
int main(){ char line[4096]; long long cnt=0, flagged=0, nc=0, nc0=0;
  double outer=0, inmin=1e9, outmax=-1e9, mod1=0, mod2=0; char best1[4096]="", best2[4096]="", inbest[4096]="";
  while(fgets(line,sizeof line,stdin)){ int Ls=strlen(line); while(Ls&&(line[Ls-1]=='\n'||line[Ls-1]=='\r')) line[--Ls]=0; if(!Ls) continue;
    int ne=parse_s6(line); if(ne!=n-1){ fprintf(stderr,"bad tree\n"); continue; }
    cnt++; memset(PHI,0,sizeof PHI); dfs(0,-1);
    outer=0.5+pow(n-1.0,1.0/(n-1));
    int m=n-1; double c[MAXN+1]; for(int i=0;i<=m;i++) c[i]=(double)PHI[i+1]/PHI[n];
    double complex z[MAXN]; int ok=aberth(c,m,z); if(ok!=1) nc++; if(ok==0) nc0++;
    double tol=ok==1?1e-9:(ok==2?1e-6:1e-3), mx=0, lo=1e9, hi=0;
    for(int i=0;i<m;i++){ double a=cabs(z[i]+0.5); if(a<lo) lo=a; if(a>hi) hi=a; if(cabs(z[i])>mx) mx=cabs(z[i]); }
    if(lo<inmin){ inmin=lo; strcpy(inbest,line);}  if(hi-outer>outmax) outmax=hi-outer;
    if(mx>mod1){ mod2=mod1; strcpy(best2,best1); mod1=mx; strcpy(best1,line);} else if(mx>mod2){ mod2=mx; strcpy(best2,line);}
    if(lo<0.5-tol || hi>outer+tol){ flagged++; printf("FLAG %s inner=%.12f outer_excess=%.3e coeffs",line,lo,hi-outer); for(int i=1;i<=n;i++) printf(" %lld",PHI[i]); printf("\n"); fflush(stdout);} }
  printf("count %lld flagged %lld noconv %lld failed %lld min|z+1/2| %.12f at %s max(|z+1/2|-outer) %.3e maxmod %.12f %s second %.12f %s\n",cnt,flagged,nc,nc0,inmin,inbest,outmax,mod1,best1,mod2,best2);
  return 0; }
