// Chromatic polynomial via stable partitions; strip integer roots; keep graphs whose leftover
// factor passes Newton's inequalities (necessary for real-rootedness). Prints "g6 deg c0 c1 ... cd" of leftover.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned int U; typedef __int128 LL; typedef long long ll;
static int n; static U adj[32], blk[32]; static int nb; static ll a[33];
static void rec(int i){ if(i==n){a[nb]++;return;} for(int b=0;b<nb;b++) if(!(blk[b]&adj[i])){blk[b]|=1u<<i; rec(i+1); blk[b]&=~(1u<<i);} blk[nb++]=1u<<i; rec(i+1); nb--; }
static int readg6(char*s){int i,j,x=0;int m=s[0]-63;for(i=0;i<m;i++)adj[i]=0;char*p=s+1;int bit=6;for(j=1;j<m;j++)for(i=0;i<j;i++){if(bit==6){x=(*p++)-63;bit=0;}if(x&(32>>bit)){adj[i]|=1u<<j;adj[j]|=1u<<i;}bit++;}return m;}
static void pr(LL v){char b[64];int k=0,ng=v<0;if(ng)v=-v;if(!v)b[k++]='0';while(v){b[k++]='0'+(int)(v%10);v/=10;}if(ng)putchar('-');while(k)putchar(b[--k]);}
int main(int argc,char**argv){ char line[256]; long tot=0, intonly=0, out=0;
  while(fgets(line,256,stdin)){ line[strcspn(line,"\n")]=0; if(!line[0])continue; n=readg6(line); memset(a,0,sizeof a); nb=0; rec(0); tot++;
    LL c[34]={0}; // P(x)=sum_k a_k (x)_k
    for(int k=1;k<=n;k++) if(a[k]){ LL f[34]={0}; f[0]=1; int d=0; for(int r=0;r<k;r++){ // multiply by (x-r)
          for(int t=d+1;t>=1;t--) f[t]=f[t-1]-(LL)r*f[t]; f[0]=-(LL)r*f[0]; d++; }
        for(int t=0;t<=k;t++) c[t]+=(LL)a[k]*f[t]; }
    int d=n; // strip integer roots
    for(int r=0;r<=n && d>0;){ LL s=0; for(int t=d;t>=0;t--) s=s*r+c[t]; if(s==0){ LL q[34]; q[d-1]=c[d]; for(int t=d-1;t>=1;t--) q[t-1]=c[t]+(LL)r*q[t]; for(int t=0;t<d;t++) c[t]=q[t]; c[d]=0; d--; } else r++; }
    if(d==0){ intonly++; continue; }
    // all remaining roots must be real and (as chromatic roots) > 1 -> coefficients alternate in sign; Newton inequalities
    int ok=1; for(int t=0;t<=d;t++){ LL v=c[t]; if(v==0){ok=0;break;} if(((d-t)&1) ? (v*c[d]>0):(v*c[d]<0)){ok=0;break;} }
    if(ok) for(int k=1;k<d;k++){ // e_k = |c_{d-k}| normalized: Newton: e_k^2/C(d,k)^2 >= e_{k-1}e_{k+1}/(C(d,k-1)C(d,k+1))
        LL ek=c[d-k]<0?-c[d-k]:c[d-k], em=c[d-k+1]<0?-c[d-k+1]:c[d-k+1], ep=c[d-k-1]<0?-c[d-k-1]:c[d-k-1];
        // ek^2 * (k+1)(d-k+1) >= em*ep * k (d-k)  [equivalent form]
        double lhs=(double)ek*(double)ek*k*(d-k), rhs=(double)em*(double)ep*(k+1)*(d-k+1);
        if(lhs < rhs*(1-1e-12)){ok=0;break;} }
    if(ok){ out++; printf("%s %d",line,d); for(int t=0;t<=d;t++){putchar(' ');pr(c[t]);} putchar('\n'); }
  }
  fprintf(stderr,"total %ld integer-only %ld newton-survivors %ld\n",tot,intonly,out); return 0; }
