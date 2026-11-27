// Mitra-Bhoumik (arXiv 2509.14389) Conj 5.5: C_n o K_1 is determined by psi(L;x)=per(xI-L) and psi(Q;x)=per(xI-Q).
// Reads graph6 on stdin; first argument = graph6 of the target. Compares psi at x=0..N (N+1 points determine a
// degree-N monic polynomial) with exact __int128 Ryser permanents. Prefilter: same edge count and same sum of d^2
// (both are fixed by the first two coefficients, Liu-Wu).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef __int128 i128;
#define MAXN 16
static int parse(const char*s,int adj[MAXN][MAXN]){
  int n=s[0]-63; memset(adj,0,sizeof(int)*MAXN*MAXN); int bit=5,p=1;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit<0){p++;bit=5;} if(((s[p]-63)>>bit)&1){adj[i][j]=adj[j][i]=1;} bit--; }
  return n;
}
static i128 ryser(int n, long long a[MAXN][MAXN]){
  // per(A) = (-1)^n sum_{S} (-1)^{|S|} prod_i sum_{j in S} a_ij, Gray-code order
  long long rs[MAXN]={0}; i128 tot=0; uint32_t g=0;
  for(uint32_t k=1;k<(1u<<n);k++){
    int j=__builtin_ctz(k); uint32_t ng=g^(1u<<j); int add=(ng>>j)&1;
    for(int i=0;i<n;i++) rs[i]+= add? a[i][j] : -a[i][j];
    g=ng; i128 pr=1; for(int i=0;i<n;i++) pr*=rs[i];
    if(__builtin_popcount(g)&1) tot-=pr; else tot+=pr;
  }
  return (n&1)? -tot: tot;
}
static void psi(int n,int adj[MAXN][MAXN],int sgn,i128*out){ // sgn=-1: L=D-A, +1: Q=D+A ; out[x]=per(xI-M)
  int deg[MAXN]={0}; for(int i=0;i<n;i++) for(int j=0;j<n;j++) deg[i]+=adj[i][j];
  long long a[MAXN][MAXN];
  for(int x=0;x<=n;x++){
    for(int i=0;i<n;i++) for(int j=0;j<n;j++) a[i][j]= (i==j)? (x-deg[i]) : -(sgn*adj[i][j]);
    out[x]=ryser(n,a);
  }
}
int main(int argc,char**argv){
  int T[MAXN][MAXN]; int n=parse(argv[1],T); int m=0,s2=0;
  for(int i=0;i<n;i++){int d=0; for(int j=0;j<n;j++) d+=T[i][j]; s2+=d*d; m+=d;} m/=2;
  i128 tL[MAXN+1], tQ[MAXN+1]; psi(n,T,-1,tL); psi(n,T,+1,tQ);
  char line[256]; long long graphs=0, cand=0, matchL=0, matchQ=0, both=0;
  while(fgets(line,sizeof line,stdin)){
    int len=strlen(line); while(len&&(line[len-1]=='\n'||line[len-1]=='\r')) line[--len]=0;
    if(line[0]-63!=n) continue; graphs++;
    int A[MAXN][MAXN]; parse(line,A); int mm=0,ss=0;
    for(int i=0;i<n;i++){int d=0; for(int j=0;j<n;j++) d+=A[i][j]; ss+=d*d; mm+=d;} mm/=2;
    if(mm!=m||ss!=s2) continue; cand++;
    { long long a0[MAXN][MAXN]; int dg[MAXN]={0}; for(int i=0;i<n;i++) for(int j=0;j<n;j++) dg[i]+=A[i][j];
      for(int i=0;i<n;i++) for(int j=0;j<n;j++) a0[i][j]=(i==j)?-dg[i]:A[i][j];
      i128 v0=ryser(n,a0); for(int i=0;i<n;i++) for(int j=0;j<n;j++) a0[i][j]=(i==j)?-dg[i]:-A[i][j];
      i128 w0=ryser(n,a0); if(v0!=tL[0] && w0!=tQ[0]) continue; }
    i128 vL[MAXN+1],vQ[MAXN+1]; psi(n,A,-1,vL); psi(n,A,+1,vQ);
    int eL=1,eQ=1; for(int x=0;x<=n;x++){ if(vL[x]!=tL[x]) eL=0; if(vQ[x]!=tQ[x]) eQ=0; }
    if(eL) matchL++; if(eQ) matchQ++; if(eL&&eQ) both++;
    if(eL||eQ){ printf("MATCH L=%d Q=%d %s\n",eL,eQ,line); fflush(stdout);}
  }
  printf("target %s n=%d m=%d sum d^2=%d | graphs %lld same m and sum d^2 %lld | same psi(L) %lld same psi(Q) %lld both %lld (includes the target itself)\n",argv[1],n,m,s2,graphs,cand,matchL,matchQ,both);
}
