// Simulated annealing for small Wiener index over connected 4-regular graphs on n <= 64 vertices.
// Moves: double edge swaps (ab, cd -> ac, bd or ad, bc), keeping the graph simple and connected.
// Prints the best W found and the graph in graph6.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <string.h>
int n; uint64_t adj[64]; int ea[200], eb[200], m;
static uint64_t rs=88172645463325252ULL; static inline uint64_t rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
long long W(){ long long w=0; for(int s=0;s<n;s++){uint64_t seen=1ULL<<s,fr=seen;int d=0,c=1; while(fr){d++;uint64_t nf=0; for(uint64_t f=fr;f;f&=f-1) nf|=adj[__builtin_ctzll(f)]; nf&=~seen; if(!nf)break; w+=(long long)d*__builtin_popcountll(nf); c+=__builtin_popcountll(nf); seen|=nf; fr=nf;} if(c<n) return 1LL<<40;} return w/2;}
void g6(){ char out[2000]; int p=0; out[p++]=63+n; int val=0,k=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++){ val=(val<<1)|((adj[i]>>j)&1); if(++k==6){out[p++]=63+val;val=0;k=0;} } if(k){val<<=6-k; out[p++]=63+val;} out[p]=0; printf("%s",out);}
int main(int argc,char**argv){ n=atoi(argv[1]); long iters=atol(argv[2]); rs^=atol(argv[3])*2654435761ULL; double T0=atof(argv[4]);
 // start: circulant C_n(1,2)
 memset(adj,0,sizeof adj); m=0; for(int i=0;i<n;i++) for(int s=1;s<=2;s++){int j=(i+s)%n; adj[i]|=1ULL<<j; adj[j]|=1ULL<<i; ea[m]=i; eb[m]=j; m++;}
 long long cur=W(), best=cur; uint64_t bestadj[64]; memcpy(bestadj,adj,sizeof adj);
 for(long it=0;it<iters;it++){ double T=T0*(1.0-(double)it/iters)+1e-3;
  int e=rnd()%m, f=rnd()%m; if(e==f) continue; int a=ea[e],b=eb[e],c=ea[f],d=eb[f]; if(rnd()&1){int t=c;c=d;d=t;}
  if(a==c||a==d||b==c||b==d) continue; if((adj[a]>>c&1)||(adj[b]>>d&1)) continue;
  adj[a]^=1ULL<<b; adj[b]^=1ULL<<a; adj[c]^=1ULL<<d; adj[d]^=1ULL<<c; adj[a]|=1ULL<<c; adj[c]|=1ULL<<a; adj[b]|=1ULL<<d; adj[d]|=1ULL<<b;
  long long w=W();
  if(w<=cur || exp((cur-w)/T) > (rnd()%1000000)/1e6){ cur=w; ea[e]=a; eb[e]=c; ea[f]=b; eb[f]=d; if(w<best){best=w; memcpy(bestadj,adj,sizeof adj);} }
  else { adj[a]^=1ULL<<c; adj[c]^=1ULL<<a; adj[b]^=1ULL<<d; adj[d]^=1ULL<<b; adj[a]|=1ULL<<b; adj[b]|=1ULL<<a; adj[c]|=1ULL<<d; adj[d]|=1ULL<<c; }
 }
 memcpy(adj,bestadj,sizeof adj); printf("n %d bestW %lld ",n,best); g6(); printf("\n"); }
