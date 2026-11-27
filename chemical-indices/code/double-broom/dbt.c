// Max Wiener index among trees read as parent arrays (gentreeg -p -Z d:d n). Reports max W, count, and whether each maximiser is a double broom
// (all leaves hang on two support vertices at distance d-2), with its leaf split.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 64
int n,par[MX],deg[MX],adj[MX][MX],na[MX];
int dist(int s,int*D){ int q[MX],h=0,t=0; for(int i=0;i<n;i++)D[i]=-1; D[s]=0;q[t++]=s; while(h<t){int x=q[h++]; for(int j=0;j<na[x];j++){int y=adj[x][j]; if(D[y]<0){D[y]=D[x]+1;q[t++]=y;}}} return q[t-1]; }
int main(int argc,char**argv){ int d=atoi(argv[1]); char line[1000]; long long best=-1,cnt=0,trees=0; char wit[8][1000]; int isdb[8],la[8],lb[8];
 while(fgets(line,1000,stdin)){ line[strcspn(line,"\n")]=0; n=0; char*p=line,*e; while(1){long x=strtol(p,&e,10); if(e==p)break; par[n++]=(int)x-1; p=e;}
  memset(na,0,sizeof na); for(int i=1;i<n;i++){adj[i][na[i]++]=par[i]; adj[par[i]][na[par[i]]++]=i;}
  // W by subtree sizes (parents have smaller index in gentreeg output)
  int sz[MX]; for(int i=0;i<n;i++)sz[i]=1; long long W=0; for(int i=n-1;i>=1;i--){ sz[par[i]]+=sz[i]; W+=(long long)sz[i]*(n-sz[i]); }
  trees++;
  if(W<best) continue;
  if(W>best){best=W;cnt=0;}
  if(cnt<8){ strcpy(wit[cnt],line);
    int S[MX],ns=0; for(int i=0;i<n;i++) if(na[i]>1){ int hasleaf=0; for(int j=0;j<na[i];j++) if(na[adj[i][j]]==1) hasleaf=1; if(hasleaf) S[ns++]=i; }
    int D[MX]; isdb[cnt]=0; la[cnt]=lb[cnt]=0;
    if(ns==2){ dist(S[0],D); if(D[S[1]]==d-2){ isdb[cnt]=1; for(int j=0;j<na[S[0]];j++) if(na[adj[S[0]][j]]==1) la[cnt]++; for(int j=0;j<na[S[1]];j++) if(na[adj[S[1]][j]]==1) lb[cnt]++; } }
  }
  cnt++;
 }
 printf("d %d n %d trees %lld maxW %lld count %lld",d,n,trees,best,cnt);
 for(int i=0;i<cnt&&i<8;i++) printf(" | %s leaves %d+%d [%s]", isdb[i]?"DOUBLE BROOM":"OTHER", la[i],lb[i], wit[i]);
 printf("\n");
}
