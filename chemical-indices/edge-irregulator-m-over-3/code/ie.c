// I_e(G): minimum number of edges whose deletion leaves a locally irregular spanning subgraph (adjacent vertices have
// different degrees; isolated vertices allowed). Bensmail-Catherinot-Fioravantes-Marcille-Oijid, arXiv 2511.14514,
// Conjecture 1: connected G => I_e(G) <= m/3 + c. Exact search: iterative deepening on the number of deleted edges,
// edges ordered so vertices complete early; a constraint is checked when both ends of a kept edge are complete.
// Input graph6 on stdin. Output per graph: n m I_e 3I_e-m graph6; summary of max (3I_e - m) per n on stderr.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 64
int n,m, eu[MX*MX/2], ev[MX*MX/2], adjm[MX][MX], dg[MX], rem_[MX], kept[MX*MX/2];
int nb[MX][MX], nbe[MX][MX], nd[MX];
static int ok_vertex(int x){ // x just completed: check kept edges to completed neighbours
  for(int k=0;k<nd[x];k++){ int y=nb[x][k], e=nbe[x][k]; if(kept[e] && rem_[y]==0 && dg[y]==dg[x]) return 0; } return 1; }
static int dfs(int i,int budget){
  if(i==m) return 1;
  int a=eu[i], b=ev[i];
  // keep
  kept[i]=1; dg[a]++; dg[b]++; rem_[a]--; rem_[b]--;
  int good=1; if(rem_[a]==0 && !ok_vertex(a)) good=0; if(good && rem_[b]==0 && !ok_vertex(b)) good=0;
  if(good && dfs(i+1,budget)) { rem_[a]++; rem_[b]++; dg[a]--; dg[b]--; kept[i]=0; return 1; }
  dg[a]--; dg[b]--; kept[i]=0;
  // delete
  if(budget>0){ good=1; if(rem_[a]==0 && !ok_vertex(a)) good=0; if(good && rem_[b]==0 && !ok_vertex(b)) good=0;
    if(good && dfs(i+1,budget-1)){ rem_[a]++; rem_[b]++; return 1; } }
  rem_[a]++; rem_[b]++;
  return 0;
}
int Ie(void){ // assumes eu/ev, nb set
  for(int k=0;k<=m;k++){ memset(dg,0,sizeof dg); for(int v=0;v<n;v++) rem_[v]=nd[v]; memset(kept,0,sizeof(int)*m);
    if(dfs(0,k)) return k; }
  return -1;
}
int main(int argc,char**argv){ char line[4096]; int maxx[MX]; char wit[MX][4096]; int cnt[MX]; long tot[MX];
  for(int i=0;i<MX;i++){maxx[i]=-1000;cnt[i]=0;tot[i]=0;}
  int printall = argc>1 && !strcmp(argv[1],"-a");
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; if(!line[0])continue; char*s=line; n=s[0]-63;
    int A[MX][MX]; memset(A,0,sizeof A);
    int k=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++){ int byte=1+k/6,bit=5-k%6; if(((s[byte]-63)>>bit)&1){A[i][j]=A[j][i]=1;} k++; }
    // BFS relabel from vertex 0
    int ord[MX],pos[MX],seen[MX]={0},h=0,t=0; ord[t++]=0; seen[0]=1;
    while(h<t){int x=ord[h++]; for(int y=0;y<n;y++) if(A[x][y]&&!seen[y]){seen[y]=1;ord[t++]=y;}}
    for(int y=0;y<n;y++) if(!seen[y]){ord[t++]=y;seen[y]=1;}
    for(int i=0;i<n;i++)pos[ord[i]]=i;
    m=0; for(int b=0;b<n;b++) for(int a=0;a<b;a++) if(A[ord[a]][ord[b]]){ eu[m]=a; ev[m]=b; m++; }
    memset(nd,0,sizeof nd); for(int e=0;e<m;e++){ int a=eu[e],b=ev[e]; nb[a][nd[a]]=b; nbe[a][nd[a]++]=e; nb[b][nd[b]]=a; nbe[b][nd[b]++]=e; }
    int ie=Ie(); int x=3*ie-m; tot[n]++;
    if(printall) printf("%d %d %d %d %s\n",n,m,ie,x,line);
    if(x>maxx[n]){maxx[n]=x;cnt[n]=0;strcpy(wit[n],line);} if(x==maxx[n])cnt[n]++;
  }
  for(int i=0;i<MX;i++) if(tot[i]) fprintf(stderr,"n=%d graphs=%ld max(3I_e-m)=%d attained_by=%d e.g. %s\n",i,tot[i],maxx[i],cnt[i],wit[i]);
}
