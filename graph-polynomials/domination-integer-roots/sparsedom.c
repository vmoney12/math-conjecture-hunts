/* Domination polynomial D(G,x) at integer x for sparse connected graphs (graph6 on stdin),
   via spanning tree DP + enumeration over endpoints of non-tree edges. Exact __int128.
   usage: sparsedom [-v] ; -v prints values at x=1,-4 for testing; default reports zeros at x in XS. */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
typedef __int128 i128;
#define MAXN 40
static int n, adj[MAXN][MAXN], deg[MAXN];
static int par[MAXN], order[MAXN], ch[MAXN][MAXN], nch[MAXN];
static int forced[MAXN], ext[MAXN];
static i128 A[MAXN],B[MAXN],C[MAXN];
static i128 evalD(i128 x){ // forced[v]: -1 free, 0 out, 1 in
  for(int t=n-1;t>=0;t--){ int v=order[t]; i128 pa=1,pab=1,pb=1;
    for(int j=0;j<nch[v];j++){ int c=ch[v][j]; pa*=(A[c]+B[c]+C[c]); pab*=(A[c]+B[c]); pb*=B[c]; }
    A[v]= forced[v]!=0 ? x*pa : 0;
    if(forced[v]!=1){ if(ext[v]){B[v]=pab;C[v]=0;} else {B[v]=pab-pb;C[v]=pb;} } else {B[v]=0;C[v]=0;}
  }
  return A[order[0]]+B[order[0]];
}
static void print128(i128 v){ char b[64]; int i=63; b[i]=0; int neg=v<0; if(neg)v=-v; if(v==0)b[--i]='0'; while(v){b[--i]='0'+(int)(v%10); v/=10;} if(neg)b[--i]='-'; printf("%s",b+i); }
int main(int argc,char**argv){ int verbose=argc>1&&!strcmp(argv[1],"-v");
  int XS[]={-1,-3,-4,-5,-6,-7,-8}; int NX=7; long long hits[7]={0}, cnt=0, toomany=0;
  char line[512];
  while(fgets(line,sizeof line,stdin)){ char*p=line; n=p[0]-63; p++; static int M[MAXN][MAXN]; memset(M,0,sizeof M); memset(deg,0,sizeof deg);
    int val=0,k=6; for(int j=1;j<n;j++)for(int i=0;i<j;i++){ if(k==6){val=*p++-63;k=0;} if((val>>(5-k))&1){M[i][j]=M[j][i]=1; adj[i][deg[i]++]=j; adj[j][deg[j]++]=i;} k++; }
    // BFS tree
    int seen[MAXN]={0}, q[MAXN], qh=0, qt=0; q[qt++]=0; seen[0]=1; par[0]=-1; memset(nch,0,sizeof nch); int T[MAXN][MAXN]; memset(T,0,sizeof T);
    while(qh<qt){ int v=q[qh++]; for(int j=0;j<deg[v];j++){int u=adj[v][j]; if(!seen[u]){seen[u]=1;par[u]=v;ch[v][nch[v]++]=u;T[u][v]=T[v][u]=1;q[qt++]=u;}} }
    if(qt!=n) continue; for(int i=0;i<n;i++) order[i]=q[i];
    int fe[64][2], nf=0, W[MAXN], nw=0, inW[MAXN]; memset(inW,-1,sizeof inW);
    for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(M[i][j]&&!T[i][j]){ fe[nf][0]=i; fe[nf][1]=j; nf++; if(inW[i]<0){inW[i]=nw;W[nw++]=i;} if(inW[j]<0){inW[j]=nw;W[nw++]=j;} }
    if(nw>16){toomany++; continue;}
    cnt++;
    for(int xi=0;xi<(verbose?2:NX);xi++){ i128 x= verbose ? (xi==0?1:-4) : XS[xi]; i128 D=0;
      for(int sig=0;sig<(1<<nw);sig++){
        for(int v=0;v<n;v++){forced[v]=-1;ext[v]=0;}
        for(int a=0;a<nw;a++) forced[W[a]]=(sig>>a)&1;
        for(int e=0;e<nf;e++){ int a=fe[e][0], b=fe[e][1]; if((sig>>inW[a])&1) ext[b]=1; if((sig>>inW[b])&1) ext[a]=1; }
        D+=evalD(x);
      }
      if(verbose){ line[strcspn(line,"\n")]=0; printf("%s %d ",line,(int)x); print128(D); printf("\n"); }
      else if(D==0){ hits[xi]++; printf("ROOT %d %s",XS[xi],line); fflush(stdout); }
    }
  }
  if(!verbose){ fprintf(stderr,"graphs %lld skipped %lld zeros:",cnt,toomany); for(int j=0;j<NX;j++) fprintf(stderr," %d:%lld",XS[j],hits[j]); fprintf(stderr,"\n"); }
  return 0; }
