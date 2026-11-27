/* Random graphs G(n,p): fraction with independence polynomial having a root in Re>0.
   usage: rgstab n p samples seed. Long-double Routh with guard; prints summary and the first few flagged polys. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64;
static int n; static u64 adj[64]; static long long P[65];
static void rec(u64 mask,int k){ if(!mask){P[k]++;return;} int v=__builtin_ctzll(mask); rec(mask&~(1ULL<<v),k); rec(mask&~(1ULL<<v)&~adj[v],k+1); }
static int routh(const long long*c,int d){
  long double r0[70],r1[70],r2[70]; int l0=0,l1=0;
  for(int i=d;i>=0;i-=2) r0[l0++]=c[i]; for(int i=d-1;i>=0;i-=2) r1[l1++]=c[i];
  long double prev=r0[0]; int ch=0;
  for(int row=1;row<=d;row++){ if(l1==0) return -1; long double sc=0; for(int i=0;i<l0;i++) if(fabsl(r0[i])>sc) sc=fabsl(r0[i]);
    if(fabsl(r1[0])<=1e-12L*sc) return -1; if((r1[0]>0)!=(prev>0)) ch++; prev=r1[0];
    int l2=l0-1; for(int i=0;i<l2;i++){ long double a=(i+1<l0)?r0[i+1]:0, b=(i+1<l1)?r1[i+1]:0; r2[i]=(r1[0]*a-r0[0]*b)/r1[0]; }
    memcpy(r0,r1,sizeof(long double)*l1); l0=l1; memcpy(r1,r2,sizeof(long double)*l2); l1=l2; }
  return ch; }
static u64 s; static double rnd(){ s^=s<<13; s^=s>>7; s^=s<<17; return (s>>11)*(1.0/9007199254740992.0); }
int main(int argc,char**argv){ n=atoi(argv[1]); double p=atof(argv[2]); int N=atoi(argv[3]); s=strtoull(argv[4],0,10)*2654435761ULL+1;
  int unst=0, degen=0, shown=0;
  for(int t=0;t<N;t++){ memset(adj,0,sizeof adj);
    for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(rnd()<p){adj[i]|=1ULL<<j; adj[j]|=1ULL<<i;}
    memset(P,0,sizeof P); rec(n==64?~0ULL:((1ULL<<n)-1),0); int d=n; while(d>0&&P[d]==0) d--;
    int r=(d<=3)?0:routh(P,d);
    if(r<0) degen++; else if(r>0){ unst++; if(shown<2){ shown++; printf("EX n=%d rhp=%d |",n,r); for(int i=0;i<=d;i++) printf(" %lld",P[i]); printf("\n"); } } }
  printf("n=%d p=%.2f samples=%d nonstable=%d degenerate=%d frac=%.4f\n",n,p,N,unst,degen,(double)unst/N); return 0; }
