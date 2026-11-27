/* Read graph6 (n<=20) on stdin. Compute independence polynomial by i(G)=i(G-v)+x i(G-N[v]).
   Skip alpha<=3 (stable by Brown-Cameron Prop 2.1). Long-double Routh with a tiny-pivot guard.
   Prints FLAG lines for sign changes (rhp>0) or degenerate pivots (rhp=-1); last line: counts. */
#include <stdio.h>
#include <string.h>
#include <math.h>
typedef unsigned int u32;
static int n; static u32 adj[32];
static long long P[32];
static void rec(u32 mask,int k){ if(!mask){P[k]++;return;} int v=__builtin_ctz(mask); rec(mask&~(1u<<v),k); rec(mask&~(1u<<v)&~adj[v],k+1); }
static int parse(const char*s){ int i=0; n=s[i++]-63; if(n>20) return -1; memset(adj,0,sizeof adj); int bit=0,c=0;
  for(int j=1;j<n;j++) for(int a=0;a<j;a++){ if(bit==0){c=s[i++]-63;bit=6;} bit--; if((c>>bit)&1){adj[a]|=1u<<j;adj[j]|=1u<<a;} } return 0; }
static int routh(const long long*c,int d){
  long double r0[40],r1[40],r2[40]; int l0=0,l1=0;
  for(int i=d;i>=0;i-=2) r0[l0++]=c[i]; for(int i=d-1;i>=0;i-=2) r1[l1++]=c[i];
  long double prev=r0[0]; int ch=0;
  for(int row=1;row<=d;row++){ if(l1==0) return -1; long double sc=0; for(int i=0;i<l0;i++) if(fabsl(r0[i])>sc) sc=fabsl(r0[i]);
    if(fabsl(r1[0])<=1e-12L*sc) return -1; if((r1[0]>0)!=(prev>0)) ch++; prev=r1[0];
    int l2=l0-1; for(int i=0;i<l2;i++){ long double a=(i+1<l0)?r0[i+1]:0, b=(i+1<l1)?r1[i+1]:0; r2[i]=(r1[0]*a-r0[0]*b)/r1[0]; }
    memcpy(r0,r1,sizeof(long double)*l1); l0=l1; memcpy(r1,r2,sizeof(long double)*l2); l1=l2; }
  return ch; }
int main(){ char line[512]; long long cnt=0, tested=0, fl=0;
  while(fgets(line,sizeof line,stdin)){ int L=strlen(line); while(L&&(line[L-1]=='\n'||line[L-1]=='\r')) line[--L]=0; if(!L||parse(line)) continue;
    cnt++; memset(P,0,sizeof P); rec((n==32)?~0u:((1u<<n)-1),0); int d=n; while(d>0&&P[d]==0) d--;
    if(d<=3) continue; tested++;
    int r=routh(P,d); if(r!=0){ fl++; printf("FLAG %s | %d",line,r); for(int i=0;i<=d;i++) printf(" %lld",P[i]); printf("\n"); } }
  printf("count %lld alpha>=4 %lld flagged %lld\n",cnt,tested,fl); return 0; }
