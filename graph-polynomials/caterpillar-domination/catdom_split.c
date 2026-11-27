/* Domination polynomials of all caterpillars T(a_1..a_k) with n = k + sum a_i <= NMAX,
   a_1 >= 1 and a_k >= 1 (others may be 0). Tests log-concavity of the coefficient sequence.
   Prints FAIL lines and per-n summary with the smallest ratio d_j^2/(d_{j-1}d_{j+1}). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll; typedef __int128 L;
#define MX 64
static int NMAX; static int seq[MX]; static int P=1,R=0; static long long splitc=0;
static long long cnt[MX], fails[MX]; static double minr[MX]; static char minseq[MX][256];
static void report(int k, int n, ll *D){
  int g=0; while(g<=n && D[g]==0) g++;
  double r=1e300; int bad=0;
  for(int j=g+1;j<n;j++){ L lhs=(L)D[j]*D[j]; L rhs=(L)D[j-1]*D[j+1]; if(lhs<rhs) bad=1; double q=(double)D[j]*(double)D[j]/((double)D[j-1]*(double)D[j+1]); if(q<r) r=q; }
  cnt[n]++;
  if(r<minr[n]){ minr[n]=r; char *p=minseq[n]; p[0]=0; for(int i=0;i<k;i++) p+=sprintf(p,"%d%s",seq[i],i<k-1?",":""); }
  if(bad){ fails[n]++; printf("FAIL n=%d seq=",n); for(int i=0;i<k;i++) printf("%d%s",seq[i],i<k-1?",":""); printf(" D="); for(int j=0;j<=n;j++) printf(" %lld",D[j]); printf("\n"); fflush(stdout);} }
/* state polys of length NMAX+1 */
static void dfs(int k, int used, ll *PA, ll *PB, ll *PC){
  int deg=NMAX;
  ll S[MX+1], T[MX+1], AB[MX+1], nA[MX+1], nB[MX+1], nC[MX+1];
  for(int j=0;j<=deg;j++){ S[j]=PA[j]+PB[j]+PC[j]; AB[j]=PA[j]+PB[j]; }
  memcpy(T,S,sizeof(ll)*(deg+1)); /* T = S (1+x)^a */
  for(int a=0; used+1+a<=NMAX; a++){
    if(a>0){ for(int j=deg;j>=1;j--) T[j]+=T[j-1]; }
    if(k==0 && a==0) continue;
    if(k==2){ long long c=splitc++; if(c%P!=R) continue; }
    /* newA = x*T ; not-in-S part */
    nA[0]=0; for(int j=1;j<=deg;j++) nA[j]=T[j-1];
    if(a>=1){ for(int j=0;j<=deg;j++){ nB[j]= j>=a? AB[j-a]:0; nC[j]=0; } }
    else { for(int j=0;j<=deg;j++){ nB[j]=PA[j]; nC[j]=PB[j]; } }
    seq[k]=a; int n=used+1+a;
    if(a>=1 && (k>=2 || R==0)){ ll D[MX+1]; for(int j=0;j<=deg;j++) D[j]=nA[j]+nB[j]; report(k+1,n,D); }
    if(n+1<=NMAX) dfs(k+1,n,nA,nB,nC);
  }
}
int main(int argc,char**argv){ NMAX=atoi(argv[1]); if(argc>3){P=atoi(argv[2]);R=atoi(argv[3]);} for(int i=0;i<MX;i++) minr[i]=1e300;
  ll PA[MX+1]={0},PB[MX+1]={0},PC[MX+1]={0}; PB[0]=1; dfs(0,0,PA,PB,PC);
  for(int n=2;n<=NMAX;n++) printf("n=%d caterpillars %lld fails %lld min_ratio %.9f at %s\n",n,cnt[n],fails[n],minr[n],minseq[n]);
  return 0; }
