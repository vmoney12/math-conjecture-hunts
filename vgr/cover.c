// Z_m voltage covers of cubic base multigraphs; find covers with girth >= G and every vertex on the same number of G-cycles.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 512
int m,G,N,ne; int eu[64],ev[64]; char et[64]; int volt[64], intree[64];
int n; int adj[MAXN][3], deg[MAXN];
long long cnt[16]; int onp[MAXN];
void dfs(int s,int v,int len){ // closed walks from s
  for(int i=0;i<3;i++){int w=adj[v][i];
    if(w==s){ if(len>=2) cnt[len+1]++; continue;}
    if(onp[w]||len+1>=G) continue;
    onp[w]=1; dfs(s,w,len+1); onp[w]=0; }
}
int build(){
  n=N*m; for(int i=0;i<n;i++)deg[i]=0;
  for(int e=0;e<ne;e++){
    for(int i=0;i<m;i++){
      int a=eu[e]*m+i, b=ev[e]*m+(i+volt[e])%m;
      if(et[e]=='S'){ if(a>b) continue; }
      if(et[e]=='L' && 0){}
      if(a==b) return 0;
      for(int t=0;t<deg[a];t++) if(adj[a][t]==b) return 0;
      if(deg[a]>=3||deg[b]>=3) return 0;
      adj[a][deg[a]++]=b; adj[b][deg[b]++]=a;
    }
  }
  for(int i=0;i<n;i++) if(deg[i]!=3) return 0;
  return 1;
}
int fe[64],nf; long long tried=0,simple=0,girthok=0; int found[64];
void evalcover(FILE*out,int bidx){
  tried++;
  if(!build()) return; simple++;
  int lam=-1; 
  for(int v=0;v<N;v++){
    memset(cnt,0,sizeof cnt); int s=v*m; onp[s]=1; dfs(s,s,0); onp[s]=0;
    for(int L=3;L<G;L++) if(cnt[L]) return;
    int c=cnt[G]/2;
    if(v==0){ lam=c; } else if(c!=lam) { if(v==N-1||1){ girthok++; return; } }
  }
  girthok++;
  if(lam>=0 && lam<64){ if(!found[lam]){ fprintf(out,"LAMBDA %d base %d volts",lam,bidx); for(int e=0;e<ne;e++) fprintf(out," %d",volt[e]); fprintf(out,"\n"); fflush(out);} found[lam]++; }
}
void rec(int i,FILE*out,int bidx){
  if(i==nf){ evalcover(out,bidx); return; }
  int e=fe[i];
  if(et[e]=='S'){ volt[e]=m/2; rec(i+1,out,bidx); return; }
  int lo = (et[e]=='L')?1:0, hi=(et[e]=='L')?(m/2):(m-1);
  for(int a=lo;a<=hi;a++){ volt[e]=a; rec(i+1,out,bidx); }
}
int main(int argc,char**argv){
  m=atoi(argv[1]); G=atoi(argv[2]); FILE*f=fopen(argv[3],"r");
  char line[4096]; int bidx=0; memset(found,0,sizeof found);
  while(fgets(line,sizeof line,f)){
    char*p=line; ne=strtol(p,&p,10); N=0;
    for(int e=0;e<ne;e++){ while(*p==' ')p++; eu[e]=strtol(p,&p,10); p++; ev[e]=strtol(p,&p,10); p++; et[e]=*p; p++; if(eu[e]+1>N)N=eu[e]+1; if(ev[e]+1>N)N=ev[e]+1; }
    // spanning tree on E edges (union-find), gauge volt 0
    int par[64]; for(int i=0;i<N;i++)par[i]=i;
    nf=0;
    for(int e=0;e<ne;e++){ intree[e]=0;
      if(et[e]=='E'){ int a=eu[e],b=ev[e]; while(par[a]!=a)a=par[a]; while(par[b]!=b)b=par[b]; if(a!=b){par[a]=b; intree[e]=1; volt[e]=0; continue;} }
      fe[nf++]=e; }
    rec(0,stdout,bidx); bidx++;
  }
  fprintf(stderr,"tried %lld simple %lld girth-ok %lld\n",tried,simple,girthok);
  for(int l=0;l<64;l++) if(found[l]) fprintf(stderr,"lambda %d: %d covers\n",l,found[l]);
}
