// Merino-Welsh check for simple connected bridgeless graphs: T(2,0)=acyclic orientations, T(0,2)=totally cyclic (strongly connected) orientations, T(1,1)=spanning trees.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned int U; typedef __int128 LL; typedef long long ll;
static int n; static U adj[32]; static int ecount[1<<12]; static LL h[1<<12], s[1<<12], a[1<<12]; static unsigned char indep[1<<12];
static int readg6(char*q){int i,j,x=0;int m=q[0]-63;for(i=0;i<m;i++)adj[i]=0;char*p=q+1;int bit=6;for(j=1;j<m;j++)for(i=0;i<j;i++){if(bit==6){x=(*p++)-63;bit=0;}if(x&(32>>bit)){adj[i]|=1u<<j;adj[j]|=1u<<i;}bit++;}return m;}
static int connected_mask(U S){ if(!S) return 1; U seen=S&(-S), fr=seen; while(fr){int u=__builtin_ctz(fr); fr&=fr-1; U nw=adj[u]&S&~seen; seen|=nw; fr|=nw;} return seen==S; }
static int hasbridge(void){ for(int u=0;u<n;u++){ U r=adj[u]&~((1u<<(u+1))-1); while(r){ int v=__builtin_ctz(r); r&=r-1; adj[u]&=~(1u<<v); adj[v]&=~(1u<<u); int c=connected_mask((1u<<n)-1); adj[u]|=1u<<v; adj[v]|=1u<<u; if(!c) return 1; } } return 0; }
static ll spanning(void){ // Bareiss on Laplacian minor (drop last row/col)
  int m=n-1; LL M[32][32]; for(int i=0;i<m;i++)for(int j=0;j<m;j++) M[i][j]= (i==j)? __builtin_popcount(adj[i]) : -(LL)((adj[i]>>j)&1);
  LL prev=1; for(int k=0;k<m-1;k++){ if(M[k][k]==0){ int r=k+1; while(r<m && M[r][k]==0) r++; if(r==m) return 0; for(int j=0;j<m;j++){LL t=M[k][j];M[k][j]=M[r][j];M[r][j]=-t;} }
    for(int i=k+1;i<m;i++) for(int j=k+1;j<m;j++) M[i][j]=(M[i][j]*M[k][k]-M[i][k]*M[k][j])/prev; prev=M[k][k]; }
  return (ll)M[m-1][m-1]; }
int main(){ char line[256]; long tot=0, tested=0; double minmax=1e9, minadd=1e9, minmul=1e9; char gmax[64]="",gadd[64]="",gmul[64]="";
  while(fgets(line,256,stdin)){ line[strcspn(line,"\n")]=0; if(!line[0])continue; n=readg6(line); tot++;
    if(hasbridge()) continue; tested++;
    int N=1<<n;
    ecount[0]=0; indep[0]=1; for(int S=1;S<N;S++){ int v=__builtin_ctz(S); U R=S&~(1u<<v); ecount[S]=ecount[R]+__builtin_popcount(adj[v]&R); indep[S]=indep[R] && !(adj[v]&R); }
    // acyclic orientations
    a[0]=1; for(int S=1;S<N;S++){ LL acc=0; for(int I=S; I; I=(I-1)&S) if(indep[I]){ int k=__builtin_popcount(I); acc += (k&1)? a[S^I] : -a[S^I]; } a[S]=acc; }
    // strongly connected orientations
    for(int S=1;S<N;S++){ LL acc=(LL)1<<ecount[S]; for(int T=(S-1)&S; T; T=(T-1)&S) acc -= h[T]*((LL)1<<ecount[S^T]); h[S]=acc;
      int lo=S&(-S); LL sv=acc; U R=S^lo; // T contains lo, T proper, no edges T-(S\T)
      for(int X=R; ; X=(X-1)&R){ int T=lo|X; if(T!=S){ int rest=S^T; if(ecount[S]==ecount[T]+ecount[rest]) sv += s[T]*h[rest]; } if(!X) break; }
      s[S]=sv; }
    ll T20=(ll)a[N-1], T02=(ll)s[N-1], T11=spanning();
    double rmax=(double)(T20>T02?T20:T02)/T11, radd=(double)(T20+T02)/(2.0*T11), rmul=(double)T20*(double)T02/((double)T11*T11);
    if(rmax<minmax){minmax=rmax;strcpy(gmax,line);} if(radd<minadd){minadd=radd;strcpy(gadd,line);} if(rmul<minmul){minmul=rmul;strcpy(gmul,line);}
    if(getenv("DUMP")) printf("%s T20=%lld T02=%lld T11=%lld\n",line,T20,T02,T11);
    if(rmax<1||radd<1||rmul<1) printf("VIOL %s T20=%lld T02=%lld T11=%lld\n",line,T20,T02,T11);
  }
  fprintf(stderr,"total %ld bridgeless %ld | min max-ratio %.6f (%s) | min add-ratio %.6f (%s) | min mult-ratio %.6f (%s)\n",tot,tested,minmax,gmax,minadd,gadd,minmul,gmul); return 0; }
