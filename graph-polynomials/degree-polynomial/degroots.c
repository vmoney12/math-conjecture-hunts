/* Brown–George Conj 4.1: every nonzero root z of D(G;x)=sum_v x^deg(v), G simple of order n,
   satisfies |z| <= (n-1)^{|arg z|/pi}.  Enumerate graphical degree sequences of order n
   (isolated vertices allowed), find roots of D/x^delta by Aberth iteration, report the
   largest ratio |z| / bound and every sequence whose ratio exceeds 1 + TOL.
   usage: degroots n [d1]   (d1 = largest degree to fix, for chunking; -1 = all) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#define TOL 1e-9
static int n, d[32]; static long long nseq=0, ngraph=0, nflag=0, nnoconv=0;
static double best=0; static int bestd[32];
static double logn1;
static int eg(void){ /* full Erdos-Gallai, d non-increasing */
  long long S=0; for(int k=1;k<=n;k++){ S+=d[k-1]; long long R=(long long)k*(k-1);
    for(int i=k;i<n;i++) R+= d[i]<k?d[i]:k; if(S>R) return 0; } return 1; }
static int aberth(double *c, int m, double complex *z){ /* c[0..m], c[m]=1 after scaling */
  double R=0; for(int i=0;i<m;i++){ double t=pow(fabs(c[i]),1.0/(m-i)); if(t>R) R=t; }
  if(R==0) R=1;
  for(int i=0;i<m;i++) z[i]=R*cexp(I*(2*M_PI*i/m+0.4));
  for(int it=0;it<800;it++){ double mx=0;
    for(int i=0;i<m;i++){ double complex p=c[m], dp=0;
      for(int j=m-1;j>=0;j--){ dp=dp*z[i]+p; p=p*z[i]+c[j]; }
      double complex r=p/dp, s=0;
      for(int j=0;j<m;j++) if(j!=i) s+=1.0/(z[i]-z[j]);
      double complex w=r/(1.0-r*s); z[i]-=w;
      double a=cabs(w)/(cabs(z[i])+1e-300); if(a>mx) mx=a; }
    if(mx<1e-15) return 1; }
  return 0; }
static void test(void){
  int cnt[32]={0}; for(int i=0;i<n;i++) cnt[d[i]]++;
  int dl=d[n-1], dh=d[0]; int m=dh-dl; ngraph++;
  if(m<=0) return;
  double c[32]; for(int j=0;j<=m;j++) c[j]=(double)cnt[dl+j]/cnt[dh];
  double complex z[32]; int conv=aberth(c,m,z); if(!conv) nnoconv++;
  double worst=-1e300;
  for(int i=0;i<m;i++){ double r=cabs(z[i]), th=fabs(carg(z[i]));
    double lb=log(r) - th/M_PI*logn1; if(lb>worst) worst=lb; }
  { if(exp(worst)>best){ best=exp(worst); for(int i=0;i<n;i++) bestd[i]=d[i]; } }
  if(worst>log1p(conv?TOL:1e-5)){ nflag++; printf("%s ratio=%.12f seq",conv?"FLAG":"FLAGNC",exp(worst)); for(int i=0;i<n;i++) printf(" %d",d[i]); printf("\n"); }
}
static void rec(int k, int maxd, long long S){
  if(k==n){ nseq++; if((S&1)==0 && eg()) test(); return; }
  for(int v=maxd; v>=0; v--){ long long S2=S+v; int kk=k+1;
    long long R=(long long)kk*(kk-1) + (long long)(n-kk)*(v<kk?v:kk);
    if(S2>R) continue; d[k]=v; rec(k+1,v,S2); }
}
int main(int argc,char**argv){ n=atoi(argv[1]); int d1=argc>2?atoi(argv[2]):-1; logn1=log(n-1.0);
  if(d1<0) rec(0,n-1,0); else { d[0]=d1; rec(1,d1,d1); }
  printf("n %d d1 %d seqs %lld graphical %lld flagged %lld noconv %lld maxratio %.15f seq",n,d1,nseq,ngraph,nflag,nnoconv,best);
  for(int i=0;i<n;i++) printf(" %d",bestd[i]); printf("\n"); return 0; }
