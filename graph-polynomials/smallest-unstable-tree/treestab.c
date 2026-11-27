/* Read trees in sparse6 (gentreeg output), compute independence polynomial by tree DP,
   count right-half-plane roots by a long-double Routh array.
   Prints "count N", then each tree with a sign change or a tiny pivot:
   "FLAG s6 | rhp i0 i1 ..." (rhp=-1 means a tiny pivot, needs exact check). */
#include <stdio.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64;
#define MAXN 64
static int n; static int adjl[MAXN][MAXN], deg[MAXN];
static long long A[MAXN][MAXN+1], B[MAXN][MAXN+1]; static int dA[MAXN], dB[MAXN];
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
static void mul(long long*r,int*dr,const long long*p,int dp){ long long t[MAXN+1]={0}; for(int i=0;i<=*dr;i++) if(r[i]) for(int j=0;j<=dp;j++) t[i+j]+=r[i]*p[j]; *dr+=dp; memcpy(r,t,sizeof(long long)*(*dr+1)); }
static void dfs(int v,int par){ long long ex[MAXN+1]={0}, in[MAXN+1]={0}; int de=0, di=1; ex[0]=1; in[1]=1;
  for(int t=0;t<deg[v];t++){ int u=adjl[v][t]; if(u==par) continue; dfs(u,v);
    long long s[MAXN+1]={0}; int ds=dA[u]>dB[u]?dA[u]:dB[u]; for(int i=0;i<=dA[u];i++) s[i]+=A[u][i]; for(int i=0;i<=dB[u];i++) s[i]+=B[u][i];
    mul(ex,&de,s,ds); mul(in,&di,A[u],dA[u]); }
  memcpy(A[v],ex,sizeof ex); dA[v]=de; memcpy(B[v],in,sizeof in); dB[v]=di; }
static int routh(const long long*c,int d){ /* c low->high */
  long double r0[MAXN],r1[MAXN],r2[MAXN]; int l0=0,l1=0;
  for(int i=d;i>=0;i-=2) r0[l0++]=c[i]; for(int i=d-1;i>=0;i-=2) r1[l1++]=c[i];
  long double prev=r0[0]; int changes=0;
  for(int row=1; row<=d; row++){
    if(l1==0) return -1;
    long double scale=0; for(int i=0;i<l0;i++) if(fabsl(r0[i])>scale) scale=fabsl(r0[i]);
    if(fabsl(r1[0])<=1e-12L*scale) return -1;
    if((r1[0]>0)!=(prev>0)) changes++;
    prev=r1[0];
    int l2=l0-1; for(int i=0;i<l2;i++){ long double a=(i+1<l0)?r0[i+1]:0, b=(i+1<l1)?r1[i+1]:0; r2[i]=(r1[0]*a-r0[0]*b)/r1[0]; }
    memcpy(r0,r1,sizeof(long double)*l1); l0=l1; memcpy(r1,r2,sizeof(long double)*l2); l1=l2;
  }
  return changes;
}
int main(){ char line[4096]; long long cnt=0, flagged=0;
  while(fgets(line,sizeof line,stdin)){ int L=strlen(line); while(L&&(line[L-1]=='\n'||line[L-1]=='\r')) line[--L]=0; if(!L) continue;
    int ne=parse_s6(line); if(ne!=n-1){ fprintf(stderr,"bad tree %s ne=%d n=%d\n",line,ne,n); continue; }
    cnt++; dfs(0,-1); long long tot[MAXN+1]={0}; int dt=dA[0]>dB[0]?dA[0]:dB[0];
    for(int i=0;i<=dA[0];i++) tot[i]+=A[0][i]; for(int i=0;i<=dB[0];i++) tot[i]+=B[0][i];
    while(dt>0&&tot[dt]==0) dt--;
    int r=routh(tot,dt);
    if(r!=0){ flagged++; printf("FLAG %s | %d",line,r); for(int i=0;i<=dt;i++) printf(" %lld",tot[i]); printf("\n"); fflush(stdout);} }
  printf("count %lld flagged %lld\n",cnt,flagged); return 0; }
