/* Independence polynomial of trees (or forests) read as graph6 on stdin, n<=63.
   Output: g6 | i_0 i_1 ... i_alpha */
#include <stdio.h>
#include <string.h>
#include <stdint.h>
typedef unsigned long long u64;
#define MAXN 64
static int n; static u64 adj[MAXN];
static long long A[MAXN][MAXN+1], B[MAXN][MAXN+1]; /* A: v excluded, B: v included */
static int dA[MAXN], dB[MAXN];
static int parse(const char*s){int i=0; n=s[i++]-63; if(n>62) return -1; memset(adj,0,sizeof adj);
 int k=0,bit=0; int c=0; for(int j=1;j<n;j++)for(int a=0;a<j;a++){ if(bit==0){c=s[i++]-63;bit=6;} bit--; if((c>>bit)&1){adj[a]|=1ULL<<j;adj[j]|=1ULL<<a;} k++;} return 0;}
static void mul(long long*r,int*dr,const long long*p,int dp){ long long t[MAXN+1]={0}; for(int i=0;i<=*dr;i++) if(r[i]) for(int j=0;j<=dp;j++) t[i+j]+=r[i]*p[j]; *dr+=dp; memcpy(r,t,sizeof(long long)*(*dr+1)); }
static void dfs(int v,int par){ long long ex[MAXN+1]={0}, in[MAXN+1]={0}; int de=0, di=1; ex[0]=1; in[1]=1;
 u64 m=adj[v]; while(m){int u=__builtin_ctzll(m); m&=m-1; if(u==par) continue; dfs(u,v);
   long long s[MAXN+1]={0}; int ds = dA[u]>dB[u]?dA[u]:dB[u]; for(int i=0;i<=dA[u];i++) s[i]+=A[u][i]; for(int i=0;i<=dB[u];i++) s[i]+=B[u][i];
   mul(ex,&de,s,ds); mul(in,&di,A[u],dA[u]); }
 memcpy(A[v],ex,sizeof ex); dA[v]=de; memcpy(B[v],in,sizeof in); dB[v]=di; }
int main(){ char line[4096]; while(fgets(line,sizeof line,stdin)){ int L=strlen(line); while(L&&(line[L-1]=='\n'||line[L-1]=='\r')) line[--L]=0; if(!L) continue; if(parse(line)) continue;
  long long tot[MAXN+1]={0}; int dt=0; tot[0]=1; u64 seen=0;
  for(int r=0;r<n;r++){ if(seen>>r&1) continue; /* component */ u64 comp=1ULL<<r, fr=comp; while(fr){u64 nf=0; u64 f=fr; while(f){int x=__builtin_ctzll(f); f&=f-1; nf|=adj[x];} nf&=~comp; comp|=nf; fr=nf;} seen|=comp;
    dfs(r,-1); long long s[MAXN+1]={0}; int ds=dA[r]>dB[r]?dA[r]:dB[r]; for(int i=0;i<=dA[r];i++) s[i]+=A[r][i]; for(int i=0;i<=dB[r];i++) s[i]+=B[r][i]; mul(tot,&dt,s,ds); }
  while(dt>0&&tot[dt]==0) dt--; printf("%s |",line); for(int i=0;i<=dt;i++) printf(" %lld",tot[i]); printf("\n"); } return 0; }
