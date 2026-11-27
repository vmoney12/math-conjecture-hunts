// Spiro's minimum signed Wiener index W_*(T) = min over edge signings of sum_{pairs} |signed path sum|.
// For each tree (gentreeg -p parent arrays on stdin): decides whether W_*(T) >= LB (argv[1]); prints trees with W_*(T) >= LB and their W_*.
// Gray code over 2^(n-2) signings (one edge sign fixed by global symmetry); stops a tree as soon as some signing gives W < LB.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 32
int n,par[MX],in[MX][MX];
int main(int argc,char**argv){ long long LB=atoll(argv[1]); char line[400]; long long ntr=0,nhit=0;
 static int S[MX][MX];
 while(fgets(line,400,stdin)){ line[strcspn(line,"\n")]=0; n=0; char*p=line,*e;
  while(1){long x=strtol(p,&e,10); if(e==p)break; par[n++]=(int)x-1; p=e;}  // par[0]=-1
  ntr++;
  // subtree membership: in[i][v]=1 if v in subtree of i (edge i = (i,par[i]))
  for(int i=0;i<n;i++){ for(int v=0;v<n;v++) in[i][v]=0; }
  for(int v=0;v<n;v++){ int x=v; while(x>=0){ in[x][v]=1; x=par[x]; } }
  int depth[MX]; depth[0]=0; for(int v=1;v<n;v++) depth[v]=depth[par[v]]+1; // parents have smaller index
  int sg[MX]; for(int v=1;v<n;v++) sg[v]= (depth[v]&1)?1:-1;  // initial signing: alternate by depth
  // order edges: leaf-ish edges (small cut) flipped most often; keep edge with largest cut fixed
  int ord[MX],m=0; for(int v=1;v<n;v++) ord[m++]=v;
  int cut[MX]; for(int v=1;v<n;v++){int s=0; for(int u=0;u<n;u++) s+=in[v][u]; cut[v]=s*(n-s);} 
  for(int a=0;a<m;a++)for(int b=a+1;b<m;b++) if(cut[ord[b]]<cut[ord[a]]){int t=ord[a];ord[a]=ord[b];ord[b]=t;}
  // path sums
  long long W=0;
  for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){ int s=0; int a=u,b=v; while(a!=b){ if(depth[a]>=depth[b]){s+=sg[a];a=par[a];} else {s+=sg[b];b=par[b];} } S[u][v]=s; W+= s<0?-s:s; }
  long long best=W; int stop = (W<LB);
  long long total = 1LL<<(m-1);
  for(long long g=1; g<total && !stop; g++){
    int k=__builtin_ctzll(g); int ed=ord[k]; int d=-2*sg[ed]; sg[ed]=-sg[ed];
    for(int u=0;u<n;u++) if(in[ed][u]) for(int v=0;v<n;v++) if(!in[ed][v]){ int a=u<v?u:v,b=u<v?v:u; int old=S[a][b]; int nw=old+d; S[a][b]=nw; W+= (nw<0?-nw:nw)-(old<0?-old:old);} 
    if(W<best) best=W; if(best<LB) stop=1;
  }
  if(!stop){ nhit++; printf("HIT W* %lld : %s\n",best,line); }
 }
 printf("trees %lld hits(W*>=%lld) %lld\n",ntr,LB,nhit);
}
