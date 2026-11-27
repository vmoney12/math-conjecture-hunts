// Graovac-Ghorbani index ABC_GG(G) = sum over edges uv of sqrt((n_u + n_v - 2)/(n_u n_v)),
// n_u = #vertices strictly closer to u than to v. Reads graph6 (n <= 64) from stdin.
// Mode argument: "mx" keeps max and min per (m, mindeg>=2 flag) with all graphs within 1e-9 of the extreme.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
typedef uint64_t u64;
static int n; static u64 adj[64]; static int D[64][64];
static int parse(const char *s){ n=s[0]-63; memset(adj,0,sizeof adj); int k=0,b=0; const char*p=s+1; int v=0;
 for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(k==0){v=*p++-63;k=6;} k--; if((v>>k)&1){adj[i]|=1ULL<<j;adj[j]|=1ULL<<i;} } return n;}
static void apsp(){ for(int s=0;s<n;s++){ for(int t=0;t<n;t++)D[s][t]=-1; D[s][s]=0; u64 seen=1ULL<<s, fr=seen; int d=0;
  while(fr){ u64 nx=0; for(u64 f=fr;f;f&=f-1){int x=__builtin_ctzll(f); nx|=adj[x];} nx&=~seen; d++; for(u64 f=nx;f;f&=f-1)D[s][__builtin_ctzll(f)]=d; seen|=nx; fr=nx; } } }
double gg(int *m_out,int *mindeg){ apsp(); double s=0; int m=0, md=99;
 for(int u=0;u<n;u++){int dg=__builtin_popcountll(adj[u]); if(dg<md)md=dg;
  for(u64 f=adj[u]&~((2ULL<<u)-1);f;f&=f-1){int v=__builtin_ctzll(f); m++; int nu=0,nv=0; for(int w=0;w<n;w++){ if(D[u][w]<D[v][w])nu++; else if(D[v][w]<D[u][w])nv++; }
   s+=sqrt((double)(nu+nv-2)/((double)nu*nv)); }}
 *m_out=m; *mindeg=md; return s; }
#define MAXM 200
#define KEEP 8
typedef struct { double v; int cnt; char g[KEEP][80]; } Ext;
Ext mx[MAXM][2], mn[MAXM][2]; int seen[MAXM][2];
static void upd(Ext *e,double v,const char*g,int ismax,int first){ if(first){e->v=v;e->cnt=0;}
 double d=ismax? v-e->v : e->v-v;
 if(!first && d>1e-9){e->v=v;e->cnt=0;}
 if(first || fabs(v-e->v)<=1e-9){ if(e->cnt<KEEP) strcpy(e->g[e->cnt],g); e->cnt++; } }
int main(int argc,char**argv){ char line[256]; long cnt=0; int N=0;
 while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line); N=n; int m,md; double v=gg(&m,&md); cnt++;
  int c=(md>=2); for(int cc=0;cc<=c;cc++){ int first=!seen[m][cc]; upd(&mx[m][cc],v,line,1,first); upd(&mn[m][cc],v,line,0,first); seen[m][cc]=1; } }
 printf("n %d graphs %ld\n",N,cnt);
 for(int m=0;m<MAXM;m++) for(int c=0;c<2;c++) if(seen[m][c]){
  printf("m %d %s max %.12f cnt %d :",m,c?"mindeg>=2":"all",mx[m][c].v,mx[m][c].cnt); for(int i=0;i<mx[m][c].cnt&&i<KEEP;i++)printf(" %s",mx[m][c].g[i]); printf("\n");
  printf("m %d %s min %.12f cnt %d :",m,c?"mindeg>=2":"all",mn[m][c].v,mn[m][c].cnt); for(int i=0;i<mn[m][c].cnt&&i<KEEP;i++)printf(" %s",mn[m][c].g[i]); printf("\n"); }
}
