// GG index of all pendant-free bicyclic graphs on n vertices: thetas theta(a,b,c) (three internally disjoint
// paths of lengths a<=b<=c between two vertices, at most one of length 1), infinity graphs (C_p, C_q sharing a vertex),
// and dumbbells (C_p, C_q joined by a path of length l>=1). Prints the minimum and the conjectured value.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MAXN 2100
static int n, deg[MAXN], nb[MAXN][3], *Dm, q[MAXN];
static void addE(int u,int v){ nb[u][deg[u]++]=v; nb[v][deg[v]++]=u; }
static void bfs(int s,int *d){ for(int i=0;i<n;i++)d[i]=-1; int h=0,t=0; q[t++]=s; d[s]=0; while(h<t){int x=q[h++]; for(int k=0;k<deg[x];k++){int y=nb[x][k]; if(d[y]<0){d[y]=d[x]+1;q[t++]=y;}}} }
static double gg(){ for(int s=0;s<n;s++) bfs(s,Dm+(long)s*n); double S=0;
 for(int u=0;u<n;u++) for(int k=0;k<deg[u];k++){int v=nb[u][k]; if(v<u)continue; int a=0,b=0; int *du=Dm+(long)u*n,*dv=Dm+(long)v*n;
  for(int w=0;w<n;w++){ if(du[w]<dv[w])a++; else if(dv[w]<du[w])b++; } S+=sqrt((double)(a+b-2)/((double)a*b)); } return S; }
static void reset(int N){ n=N; memset(deg,0,sizeof(int)*N); }
// path from x to y of length L using fresh internal vertices starting at *next
static void path(int x,int y,int L,int *next){ int prev=x; for(int i=1;i<L;i++){ int z=(*next)++; addE(prev,z); prev=z; } addE(prev,y); }
static void cyc(int x,int L,int *next){ int prev=x; for(int i=1;i<L;i++){int z=(*next)++; addE(prev,z); prev=z;} addE(prev,x); }
int main(int argc,char**argv){ int n0=atoi(argv[1]), n1=atoi(argv[2]); Dm=malloc(sizeof(int)*(long)MAXN*MAXN/ (n1>600?1:1));
 for(int N=n0;N<=n1;N++){ double best=1e18; char bs[100]="";
  // theta: a+b+c-1 = N, a<=b<=c, b>=2
  for(int a=1;a<=N;a++) for(int b=(a>2?a:2);b<=N;b++){ int c=N+1-a-b; if(c<b) break; reset(N); int nx=2; path(0,1,a,&nx); path(0,1,b,&nx); path(0,1,c,&nx);
    if(nx!=N){fprintf(stderr,"bad theta\n");exit(1);} double v=gg(); if(v<best-1e-12){best=v; sprintf(bs,"theta(%d,%d,%d)",a,b,c);} }
  // infinity: p+q-1 = N
  for(int p=3;p<=N;p++){ int qq=N+1-p; if(qq<p) break; reset(N); int nx=1; cyc(0,p,&nx); cyc(0,qq,&nx); double v=gg(); if(v<best-1e-12){best=v; sprintf(bs,"inf(%d,%d)",p,qq);} }
  // dumbbell: p+q+l-1 = N, l>=1
  for(int l=1;l<=N;l++) for(int p=3;p<=N;p++){ int qq=N+1-p-l; if(qq<p) break; reset(N); int nx=2; cyc(0,p,&nx); path(0,1,l,&nx); cyc(1,qq,&nx); double v=gg(); if(v<best-1e-12){best=v; sprintf(bs,"dumbbell(%d,%d,l=%d)",p,qq,l);} }
  double cj = (N%2)? 2.0*(N+1)*sqrt((N-2.0)/((double)N*N-1)) : 6.0/N*sqrt(N-2.0)+2.0*(N-2)*sqrt(1.0/(N+2));
  printf("n %d min %.12f at %s conj %.12f diff %.3e\n",N,best,bs,cj,best-cj); fflush(stdout); }
}
