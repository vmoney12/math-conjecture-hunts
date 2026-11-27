// Faster annealer: incremental cost via cycles through swapped edges.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#define MAXN 600
#define MAXK 8
int n,k,g; int adj[MAXN][MAXK]; int deg[MAXN];
static unsigned long long rs; static inline unsigned long long rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static inline int has(int u,int v){ for(int i=0;i<deg[u];i++) if(adj[u][i]==v) return 1; return 0; }
void rem(int u,int v){ for(int i=0;i<deg[u];i++) if(adj[u][i]==v){adj[u][i]=adj[u][--deg[u]];break;} for(int i=0;i<deg[v];i++) if(adj[v][i]==u){adj[v][i]=adj[v][--deg[v]];break;} }
void add(int u,int v){ adj[u][deg[u]++]=v; adj[v][deg[v]++]=u; }
long W[32]; static int onp[MAXN];
// cycles through edge (s,t): paths s->t of length >=2, total cycle length L=pathlen+1 <= g-1, path must not use edge s-t directly.
// also count those using edge (x,y)
static int ps[32]; long Ce, Cb; int X,Y;
void dfse(int v,int t,int len,int usexy){
  for(int i=0;i<deg[v];i++){ int w=adj[v][i];
    int u2 = usexy || ((v==X&&w==Y)||(v==Y&&w==X));
    if(w==t){ if(len>=1){ Ce+=W[len+2]; if(u2) Cb+=W[len+2]; } continue; }
    if(onp[w]) continue; if(len+3>g-1) continue;
    onp[w]=1; dfse(w,t,len+1,u2); onp[w]=0; } }
void cyc(int s,int t,int x,int y){ Ce=0;Cb=0;X=x;Y=y; onp[s]=1; 
  for(int i=0;i<deg[s];i++){int w=adj[s][i]; if(w==t) continue; if(onp[w])continue; int u2=((s==X&&w==Y)||(s==Y&&w==X)); if(1+3>g-1+0 && 0) continue; onp[w]=1; dfse(w,t,1,u2); onp[w]=0;} onp[s]=0; }
static long cnt[32];
void dfs(int s,int v,int len){ for(int i=0;i<deg[v];i++){ int w=adj[v][i]; if(w==s&&len>=3){cnt[len]++;continue;} if(w<=s||onp[w])continue; if(len+1>g-1)continue; onp[w]=1; dfs(s,w,len+1); onp[w]=0; } }
long cost(){ memset(cnt,0,sizeof cnt); for(int s=0;s<n;s++){onp[s]=1;dfs(s,s,1);onp[s]=0;} long c=0; for(int L=3;L<g;L++) c+=W[L]*(cnt[L]/2); return c; }
int main(int argc,char**argv){
  n=atoi(argv[1]); k=atoi(argv[2]); g=atoi(argv[3]); long iters=atol(argv[4]); rs=argc>5?atoll(argv[5]):time(0); double T0=argc>6?atof(argv[6]):0.6; if(!rs)rs=88172645463325252ULL;
  for(int L=3;L<g;L++) W[L]=1+(g-1-L);
  if((n*k)%2){printf("odd\n");return 1;}
  for(;;){ memset(deg,0,sizeof deg); static int pts[MAXN*MAXK]; int np=0; for(int v=0;v<n;v++) for(int j=0;j<k;j++) pts[np++]=v;
    for(int i=np-1;i>0;i--){int j=rnd()%(i+1); int t=pts[i];pts[i]=pts[j];pts[j]=t;}
    int ok=1; for(int i=0;i<np;i+=2){int u=pts[i],v=pts[i+1]; if(u==v||has(u,v)){ok=0;break;} add(u,v);} if(ok)break; }
  long c=cost(), best=c; double T=T0; long acc=0;
  for(long it=0;it<iters && c>0;it++){
    int a=rnd()%n, b=adj[a][rnd()%k], cc=rnd()%n, d=adj[cc][rnd()%k];
    if(a==cc||a==d||b==cc||b==d) continue;
    if(rnd()&1){int t=cc;cc=d;d=t;}
    if(has(a,cc)||has(b,d)) continue;
    cyc(a,b,cc,d); long C1=Ce, B1=Cb; cyc(cc,d,a,b); long before=C1+Ce-B1;
    rem(a,b); rem(cc,d); add(a,cc); add(b,d);
    cyc(a,cc,b,d); long C3=Ce,B3=Cb; cyc(b,d,a,cc); long after=C3+Ce-B3;
    long c2=c-before+after;
    if(c2<=c || exp((c-c2)/T) > (rnd()%1000000)/1e6){ c=c2; acc++; if(c<best){best=c;} }
    else { rem(a,cc); rem(b,d); add(a,b); add(cc,d); }
    if(it%50000==0){ T*=0.997; if(T<0.03) T=T0; }
    if(it%5000000==0){ long cf=cost(); if(cf!=c){fprintf(stderr,"drift %ld %ld\n",c,cf); c=cf;} fprintf(stderr,"it %ld cost %ld best %ld T %.3f\n",it,c,best,T); }
  }
  c=cost(); printf("final cost %ld\n",c);
  if(c==0){ printf("FOUND n=%d k=%d g>=%d\n",n,k,g); for(int u=0;u<n;u++) for(int i=0;i<deg[u];i++) if(adj[u][i]>u) printf("%d-%d ",u,adj[u][i]); printf("\n"); }
  return 0;
}
