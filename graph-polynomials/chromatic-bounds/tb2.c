// Tomescu (mode 0, connected, chi=k>=4): P(G,x) <= (x)_k (x-1)^{n-k} for x>=k
// Brown-Erey (mode 1, 2-connected, chi=k>=4, n>k): P(G,x) <= (x-1)_{k-1}((x-1)^{n-k+1}+(-1)^{n-k}) for x>=k
// Checks integers x in [k,3n] exactly and reals on a 1/64 grid in [k,3n]. Prints violations.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned int U; typedef __int128 LL; typedef long long ll;
static int n; static U adj[32], blk[32]; static int nb; static ll a[33];
static void rec(int i){ if(i==n){a[nb]++;return;} for(int b=0;b<nb;b++) if(!(blk[b]&adj[i])){blk[b]|=1u<<i; rec(i+1); blk[b]&=~(1u<<i);} blk[nb++]=1u<<i; rec(i+1); nb--; }
static int readg6(char*s){int i,j,x=0;int m=s[0]-63;for(i=0;i<m;i++)adj[i]=0;char*p=s+1;int bit=6;for(j=1;j<m;j++)for(i=0;i<j;i++){if(bit==6){x=(*p++)-63;bit=0;}if(x&(32>>bit)){adj[i]|=1u<<j;adj[j]|=1u<<i;}bit++;}return m;}
static void mulroot(LL*f,int*d,LL r){ for(int t=*d+1;t>=1;t--) f[t]=f[t-1]-r*f[t]; f[0]=-r*f[0]; (*d)++; }
int main(int argc,char**argv){ int mode=atoi(argv[1]); char line[256]; long tot=0,tested=0,viol=0; long bychi[34]={0};
  while(fgets(line,256,stdin)){ line[strcspn(line,"\n")]=0; if(!line[0])continue; n=readg6(line); memset(a,0,sizeof a); nb=0; rec(0); tot++;
    int k=0; for(int j=1;j<=n;j++) if(a[j]){k=j;break;}
    if(k<(getenv("KMIN")?atoi(getenv("KMIN")):4)) continue; if(mode==1 && n<=k) continue; tested++; bychi[k]++;
    LL c[34]={0}; for(int j=1;j<=n;j++) if(a[j]){ LL f[34]={0}; f[0]=1; int d=0; for(int r=0;r<j;r++) mulroot(f,&d,r); for(int t=0;t<=j;t++) c[t]+=(LL)a[j]*f[t]; }
    LL B[34]={0}; B[0]=1; int db=0;
    if(mode==0){ for(int r=0;r<k;r++) mulroot(B,&db,r); for(int r=0;r<n-k;r++) mulroot(B,&db,1); }
    else { LL Q[34]={0}; Q[0]=1; int dq=0; for(int r=0;r<n-k+1;r++) mulroot(Q,&dq,1); Q[0]+= ((n-k)&1)?-1:1; for(int t=0;t<=dq;t++) B[t]=Q[t]; db=dq; for(int r=1;r<=k-1;r++) mulroot(B,&db,r); }
    if(db!=n){ fprintf(stderr,"degree bug %s\n",line); return 1; }
    LL D[34]; for(int t=0;t<=n;t++) D[t]=B[t]-c[t];
    int bad=0; LL worst=0; int wx=0;
    for(int x=k;x<=3*n;x++){ LL s=0; for(int t=n;t>=0;t--) s=s*x+D[t]; if(s<0){bad=1; if(s<worst){worst=s;wx=x;}} }
    long double rworst=0, rx=0;
    for(long double x=k;x<=2*n;x+=1.0L/16){ long double s=0; for(int t=n;t>=0;t--) s=s*x+(long double)D[t]; long double sc=0; for(int t=n;t>=0;t--) sc=sc*x+(long double)(B[t]<0?-B[t]:B[t]); if(s < -1e-15L*sc){ bad|=2; if(s/sc<rworst){rworst=s/sc; rx=x;} } }
    if(bad){ viol++; printf("VIOL %s n=%d chi=%d flags=%d intworst_x=%d realworst_x=%.4Lf rel=%.3Le\n",line,n,k,bad,wx,rx,rworst); }
  }
  fprintf(stderr,"mode %d total %ld tested %ld violations %ld | by chi:",mode,tot,tested,viol); for(int j=4;j<=n;j++) if(bychi[j]) fprintf(stderr," %d:%ld",j,bychi[j]); fprintf(stderr,"\n"); return 0; }
