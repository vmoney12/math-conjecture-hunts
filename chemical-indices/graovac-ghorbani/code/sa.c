// Simulated annealing for maximum GG over connected graphs with max degree <= 3 on n vertices (n <= 64).
// mode 0: subcubic (moves: toggle an edge, or move an edge endpoint); mode 1: cubic only (double edge swaps).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
typedef uint64_t u64;
static int n; static u64 adj[64]; static int D[64][64];
static unsigned long long rs=88172645463325252ULL; static inline u64 rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static double urand(){ return (rnd()>>11)*(1.0/9007199254740992.0); }
static int connected(){ u64 seen=1, fr=1; while(fr){ u64 nx=0; for(u64 f=fr;f;f&=f-1) nx|=adj[__builtin_ctzll(f)]; nx&=~seen; seen|=nx; fr=nx; } return seen==((n==64)?~0ULL:((1ULL<<n)-1)); }
static double gg(){ for(int s=0;s<n;s++){ for(int t=0;t<n;t++)D[s][t]=1<<20; D[s][s]=0; u64 seen=1ULL<<s, fr=seen; int d=0;
  while(fr){ u64 nx=0; for(u64 f=fr;f;f&=f-1) nx|=adj[__builtin_ctzll(f)]; nx&=~seen; d++; for(u64 f=nx;f;f&=f-1)D[s][__builtin_ctzll(f)]=d; seen|=nx; fr=nx; } }
 double S=0; for(int u=0;u<n;u++) for(u64 f=adj[u]&~((2ULL<<u)-1);f;f&=f-1){ int v=__builtin_ctzll(f); int a=0,b=0; for(int w=0;w<n;w++){ if(D[u][w]<D[v][w])a++; else if(D[v][w]<D[u][w])b++; } S+=sqrt((double)(a+b-2)/((double)a*b)); } return S; }
static int deg(int v){ return __builtin_popcountll(adj[v]); }
static void tog(int u,int v){ adj[u]^=1ULL<<v; adj[v]^=1ULL<<u; }
static void g6(char *out){ int k=0,b=0,p=0; out[p++]=63+n; int val=0; for(int j=1;j<n;j++) for(int i=0;i<j;i++){ val=(val<<1)|((adj[i]>>j)&1); if(++k==6){out[p++]=63+val;val=0;k=0;} } if(k){ val<<=(6-k); out[p++]=63+val; } out[p]=0; }
int main(int argc,char**argv){ n=atoi(argv[1]); long iters=atol(argv[2]); rs^=atoll(argv[3])*2654435761ULL; int mode=atoi(argv[4]); double T0=argc>5?atof(argv[5]):0.3;
 memset(adj,0,sizeof adj);
 if(argc>6){ const char*g=argv[6]; int N=g[0]-63; int k=0,v=0; const char*p=g+1; for(int j=1;j<N;j++) for(int i=0;i<j;i++){ if(k==0){v=*p++-63;k=6;} k--; if((v>>k)&1) tog(i,j);} }
 else if(mode==1){ // random cubic start: circulant-ish: ring plus chords i ~ i+n/2 (n even)
   for(int i=0;i<n;i++){ tog(i,(i+1)%n); } for(int i=0;i<n/2;i++) tog(i,i+n/2);
 } else { for(int i=0;i+1<n;i++) tog(i,i+1); }
 double cur=gg(), best=cur; u64 bad[64]; memcpy(bad,adj,sizeof adj);
 for(long it=0;it<iters;it++){ double T=T0*(1.0-(double)it/iters)+1e-4; u64 save[64]; memcpy(save,adj,sizeof adj);
  if(mode==1){ // double edge swap ab,cd -> ac,bd
    int a=rnd()%n; u64 na=adj[a]; int k=rnd()%3; int b=-1; for(int t=0;t<=k;t++){ b=__builtin_ctzll(na); na&=na-1; }
    int c=rnd()%n; u64 nc=adj[c]; k=rnd()%3; int d=-1; for(int t=0;t<=k;t++){ d=__builtin_ctzll(nc); nc&=nc-1; }
    if(a==c||a==d||b==c||b==d) continue; if((adj[a]>>c)&1 || (adj[b]>>d)&1) continue;
    tog(a,b); tog(c,d); tog(a,c); tog(b,d);
  } else { int r=rnd()%3; int u=rnd()%n, v=rnd()%n; if(u==v) continue;
    if(r==0){ // toggle
      if(!((adj[u]>>v)&1) && (deg(u)>=3||deg(v)>=3)) continue; tog(u,v); }
    else { // move: remove edge u-x, add u-v
      if(!adj[u]) continue; u64 nu=adj[u]; int k=rnd()%deg(u); int x=-1; for(int t=0;t<=k;t++){ x=__builtin_ctzll(nu); nu&=nu-1; }
      if(x==v || ((adj[u]>>v)&1) || deg(v)>=3) continue; tog(u,x); tog(u,v); } }
  if(!connected()){ memcpy(adj,save,sizeof adj); continue; }
  double nv=gg(); if(nv>=cur || urand()<exp((nv-cur)/T)){ cur=nv; if(cur>best+1e-12){best=cur; memcpy(bad,adj,sizeof adj);} } else memcpy(adj,save,sizeof adj); }
 memcpy(adj,bad,sizeof adj); char s[200]; g6(s); int m=0,d2=0,d1=0; for(int v=0;v<n;v++){m+=deg(v); d2+=deg(v)==2; d1+=deg(v)==1;}
 printf("n %d mode %d best %.12f m %d deg2 %d deg1 %d %s\n",n,mode,best,m/2,d2,d1,s); }
