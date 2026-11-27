// Read graph6 lines on stdin; print those that are bridgeless but have NO nowhere-zero Z2xZ2 flow
// (equivalently no nowhere-zero 4-flow, by Tutte). Edge values in {1,2,3}; XOR at every vertex must be 0.
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#define MAXV 32
#define MAXE 512
int nv, ne, eu[MAXE], ev[MAXE], val[MAXE];
int deg[MAXV], remaining[MAXV], acc[MAXV];
int order[MAXE];
int adj[MAXV][MAXV];
int parse(const char*s){
  int n = s[0]-63; int k=0, bit=5; const char*p=s+1; memset(adj,0,sizeof adj); ne=0;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){
    if(bit<0){ p++; bit=5; }
    int b = ((*p-63)>>bit)&1; bit--;
    if(b){ adj[i][j]=adj[j][i]=1; eu[ne]=i; ev[ne]=j; ne++; }
  }
  (void)k; return n;
}
// bridge check via DFS lowlink
int tin[MAXV], low[MAXV], timer_, bridge;
void dfsb(int v,int p){ tin[v]=low[v]=++timer_; for(int u=0;u<nv;u++) if(adj[v][u]){ if(u==p) continue; if(tin[u]) { if(tin[u]<low[v]) low[v]=tin[u]; } else { dfsb(u,v); if(low[u]<low[v]) low[v]=low[u]; if(low[u]>tin[v]) bridge=1; } } }
int found;
// Hamiltonian cycle search (a Hamiltonian graph always has a nowhere-zero 4-flow)
int hpath[MAXV], hused[MAXV]; long hnodes;
int ham(int k){ if(++hnodes>200000) return 0; int v=hpath[k-1];
  if(k==nv) return adj[v][hpath[0]];
  for(int u=0;u<nv;u++) if(adj[v][u]&&!hused[u]){ hused[u]=1; hpath[k]=u; if(ham(k+1)) return 1; hused[u]=0; }
  return 0; }
void bt(int k){
  if(found) return;
  if(k==ne){ found=1; return; }
  int e=order[k], a=eu[e], b=ev[e];
  // if this edge is the last at a or b, its value is forced
  int fa = (remaining[a]==1), fb=(remaining[b]==1);
  for(int x=1;x<=3;x++){
    if(fa && (acc[a]^x)!=0) continue;
    if(fb && (acc[b]^x)!=0) continue;
    acc[a]^=x; acc[b]^=x; remaining[a]--; remaining[b]--; val[e]=x;
    bt(k+1);
    acc[a]^=x; acc[b]^=x; remaining[a]++; remaining[b]++;
    if(found) return;
  }
}
int main(){
  char line[4096]; long cnt=0, bad=0, br=0; static long hamcnt=0;
  while(fgets(line,sizeof line,stdin)){
    line[strcspn(line,"\r\n")]=0; if(!line[0]) continue;
    nv=parse(line); cnt++;
    memset(tin,0,sizeof tin); timer_=0; bridge=0; dfsb(0,-1);
    if(bridge){ br++; continue; }
    // edge order: BFS order of vertices, edges listed when their later endpoint is reached
    int pos[MAXV], q[MAXV], seen[MAXV]={0}, h=0,t=0; q[t++]=0; seen[0]=1;
    while(h<t){ int v=q[h++]; for(int u=0;u<nv;u++) if(adj[v][u]&&!seen[u]){ seen[u]=1; q[t++]=u; } }
    for(int i=0;i<nv;i++) pos[q[i]]=i;
    int k=0; for(int i=0;i<nv;i++){ int v=q[i]; for(int e=0;e<ne;e++){ int a=eu[e], b=ev[e]; int later = pos[a]>pos[b]?a:b; if(later==v) order[k++]=e; } }
    memset(hused,0,sizeof hused); hpath[0]=0; hused[0]=1; hnodes=0;
    if(ham(1)) { hamcnt++; continue; }
    memset(deg,0,sizeof deg); for(int e=0;e<ne;e++){ deg[eu[e]]++; deg[ev[e]]++; }
    for(int v=0;v<nv;v++){ remaining[v]=deg[v]; acc[v]=0; }
    found=0; bt(0);
    if(!found){ bad++; printf("%s\n",line); fflush(stdout); }
  }
  fprintf(stderr,"graphs %ld, with bridge %ld, Hamiltonian %ld, no 4-flow %ld\n",cnt,br,hamcnt,bad);
  return 0;
}
