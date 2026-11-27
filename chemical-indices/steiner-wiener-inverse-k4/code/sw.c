// Mark Steiner k-Wiener indices of trees read as graph6 on stdin.
// SW_k(T) = sum over edges of [C(n,k) - C(a,k) - C(n-a,k)], a = size of one side.
// Usage: ./sw k X outfile  (appends to a bitset file of X+1 bits; creates if missing)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 64
typedef unsigned long long u64;
u64 C[MAXN+1][MAXN+1];
int n, adjn[MAXN][MAXN], deg[MAXN];
int main(int argc,char**argv){
  int k=atoi(argv[1]); long X=atol(argv[2]); const char*out=argv[3];
  for(int i=0;i<=MAXN;i++){C[i][0]=1;for(int j=1;j<=i;j++)C[i][j]=C[i-1][j-1]+(j<=i-1?C[i-1][j]:0);}
  long nb=(X+1+63)/64; u64*bits=calloc(nb,8);
  FILE*f=fopen(out,"rb"); if(f){fread(bits,8,nb,f);fclose(f);}
  char line[4096]; long cnt=0,inwin=0; u64 mn=~0ULL,mx=0;
  while(fgets(line,sizeof line,stdin)){
    int L=strlen(line); while(L&&(line[L-1]=='\n'||line[L-1]=='\r'))line[--L]=0;
    n=line[0]-63; memset(deg,0,sizeof deg);
    int idx=1,cur=0,nbit=0,me=0;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){ if(nbit==0){cur=line[idx++]-63;nbit=6;} int b=(cur>>(nbit-1))&1; nbit--;
      if(b){adjn[i][deg[i]++]=j;adjn[j][deg[j]++]=i;me++;} }
    if(me!=n-1){fprintf(stderr,"not a tree\n");return 1;}
    // subtree sizes by DFS order from 0
    int order[MAXN],par[MAXN],sz[MAXN],top=0,h=0; for(int i=0;i<n;i++)par[i]=-2;
    order[top++]=0; par[0]=-1;
    while(h<top){int u=order[h++]; for(int t=0;t<deg[u];t++){int v=adjn[u][t]; if(par[v]==-2){par[v]=u;order[top++]=v;}}}
    if(top!=n){fprintf(stderr,"disconnected\n");return 1;}
    for(int i=0;i<n;i++)sz[i]=1;
    u64 s=0;
    for(int t=n-1;t>=1;t--){int v=order[t]; sz[par[v]]+=sz[v]; int a=sz[v]; s+=C[n][k]-C[a][k]-C[n-a][k];}
    cnt++; if(s<mn)mn=s; if(s>mx)mx=s;
    if((long)s<=X){bits[s>>6]|=1ULL<<(s&63);inwin++;}
  }
  f=fopen(out,"wb"); fwrite(bits,8,nb,f); fclose(f);
  fprintf(stderr,"trees=%ld in-window=%ld min=%llu max=%llu\n",cnt,inwin,mn,mx);
  return 0;
}
