// per graph6 line (connected graphs, n<=16): chromatic number, ASO (long double), W(L(G))
// tracks per n: for each k, max ASO over graphs with chi<=k (keeps ties within 1e-12); max W(L(G)) with witnesses
#include <stdio.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
int n; uint32_t adj[32]; int deg[32];
void parse(char*s){n=s[0]-63;memset(adj,0,sizeof adj);memset(deg,0,sizeof deg);int p=1,val=0,cnt=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(!cnt){val=s[p++]-63;cnt=6;}cnt--;if((val>>cnt)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;deg[i]++;deg[j]++;}}}
int col[32];
int colorable(int v,int k){ if(v==n) return 1; for(int c=0;c<k;c++){int ok=1; for(int u=0;u<v;u++) if((adj[v]>>u&1)&&col[u]==c){ok=0;break;} if(ok){col[v]=c; if(colorable(v+1,k)) return 1;} if(c>=v) break;} return 0;}
int chi(){ for(int k=1;k<=n;k++) if(colorable(0,k)) return k; return n;}
int eu[64],ev[64],m; uint64_t ladj[64];
long long WL(){ m=0; for(int j=0;j<n;j++)for(int i=0;i<j;i++) if(adj[i]>>j&1){eu[m]=i;ev[m]=j;m++;}
 for(int a=0;a<m;a++){ladj[a]=0; for(int b=0;b<m;b++) if(a!=b && (eu[a]==eu[b]||eu[a]==ev[b]||ev[a]==eu[b]||ev[a]==ev[b])) ladj[a]|=1ULL<<b;}
 long long W=0; for(int s=0;s<m;s++){uint64_t seen=1ULL<<s,fr=seen;int d=0; while(fr){d++;uint64_t nf=0; for(uint64_t f=fr;f;f&=f-1) nf|=ladj[__builtin_ctzll(f)]; nf&=~seen; if(!nf)break; W+=(long long)d*__builtin_popcountll(nf); seen|=nf; fr=nf;}}
 return W/2;}
int main(int argc,char**argv){ char line[256]; long double best[33]; char bw[33][16][64]; int nb[33]; long long bWL=-1; char wl[16][64]; int nwl=0; int N=0; long long tot=0;
 for(int k=0;k<33;k++){best[k]=-1;nb[k]=0;}
 while(fgets(line,256,stdin)){ line[strcspn(line,"\n")]=0; parse(line); N=n; tot++;
  long double aso=0; int bad=0;
  for(int j=0;j<n;j++)for(int i=0;i<j;i++) if(adj[i]>>j&1){ int a=deg[i],b=deg[j]; if(a+b==2){bad=1;continue;} aso+=sqrtl((long double)(a*a+b*b)/(a+b-2)); }
  int c=chi();
  if(!bad) for(int k=c;k<=n;k++){ if(aso>best[k]+1e-12L){best[k]=aso;nb[k]=0;} if(aso>best[k]-1e-12L && nb[k]<16) strcpy(bw[k][nb[k]++],line);} 
  long long w=WL(); if(w>bWL){bWL=w;nwl=0;} if(w==bWL && nwl<16) strcpy(wl[nwl++],line);
 }
 printf("n %d graphs %lld\n",N,tot);
 for(int k=2;k<=N;k++){ printf("k %d maxASO %.12Lf ties %d :",k,best[k],nb[k]); for(int i=0;i<nb[k];i++) printf(" %s",bw[k][i]); printf("\n"); }
 printf("maxWL %lld ties %d :",bWL,nwl); for(int i=0;i<nwl;i++) printf(" %s",wl[i]); printf("\n");
}
