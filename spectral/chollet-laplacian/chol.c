// Chollet check per(A o B) <= per(A) per(B) for Laplacians / signless Laplacians of labeled graphs.
// usage: chol n mode < reps.g6   (mode 0: L o L, 1: Q o Q, 2: L o Q)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef __int128 i128;
static int n;
static i128 per(long long M[8][8]){ // Ryser with Gray code
  long long rs[8]={0}; int inS[8]={0}; i128 tot=0; unsigned long N=1UL<<n;
  for(unsigned long g=1;g<N;g++){ int j=__builtin_ctzl(g); int d=inS[j]?-1:1; inS[j]^=1;
    for(int i=0;i<n;i++) rs[i]+=d*M[i][j];
    i128 p=1; for(int i=0;i<n;i++){ p*=rs[i]; if(p==0) break; }
    int sz=__builtin_popcountl(g^(g>>1)); if(sz&1) tot-=p; else tot+=p; }
  return (n&1)? -tot: tot; }
static void mat(int adj[8][8], int sgn, long long M[8][8]){
  for(int i=0;i<n;i++){ int d=0; for(int j=0;j<n;j++){ M[i][j]= (i!=j && adj[i][j])? sgn:0; d+=adj[i][j]; } M[i][i]=d; } }
int main(int argc,char**argv){ n=atoi(argv[1]); int mode=atoi(argv[2]);
  int E=n*(n-1)/2, ei[28],ej[28],k=0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){ei[k]=i;ej[k]=j;k++;}
  long NL=1L<<E; i128 *perH=malloc(sizeof(i128)*NL);
  int sA = (mode==1)? 1:-1, sB=(mode==0)?-1:1;
  for(long h=0;h<NL;h++){ int adj[8][8]; memset(adj,0,sizeof adj); for(int t=0;t<E;t++) if(h>>t&1) adj[ei[t]][ej[t]]=adj[ej[t]][ei[t]]=1;
    long long M[8][8]; mat(adj,sB,M); perH[h]=per(M); }
  char line[256]; long cnt=0, viol=0; double best=-1e300; char bestg[64]="";
  while(fgets(line,256,stdin)){ int adj[8][8]; memset(adj,0,sizeof adj); // graph6 small n
    int bit=0; for(int i=1;i<n;i++) for(int j=0;j<i;j++){ int c=line[1+bit/6]-63; int b=(c>>(5-bit%6))&1; adj[i][j]=adj[j][i]=b; bit++; }
    long long A[8][8]; mat(adj,sA,A); i128 pA=per(A);
    for(long h=0;h<NL;h++){ int bd[8][8]; memset(bd,0,sizeof bd); for(int t=0;t<E;t++) if(h>>t&1) bd[ei[t]][ej[t]]=bd[ej[t]][ei[t]]=1;
      long long B[8][8]; mat(bd,sB,B); long long C[8][8]; for(int i=0;i<n;i++)for(int j=0;j<n;j++) C[i][j]=A[i][j]*B[i][j];
      i128 pc=per(C); i128 rhs=pA*perH[h]; cnt++;
      if(pc>rhs){ viol++; if(viol<5){ line[strcspn(line,"\n")]=0; printf("VIOL %s h=%ld per(AoB)=%lld rhs=%lld\n",line,h,(long long)pc,(long long)rhs);} }
      if(rhs>0){ double r=(double)pc/(double)rhs; if(r>best && !(pc==rhs)){best=r; line[strcspn(line,"\n")]=0; snprintf(bestg,64,"%s h=%ld",line,h);} } } }
  printf("n=%d mode=%d pairs=%ld violations=%ld max ratio (excl. equality)=%.9f at %s\n",n,mode,cnt,viol,best,bestg); return 0; }
