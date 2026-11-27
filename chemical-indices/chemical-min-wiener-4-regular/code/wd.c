// min Wiener index by degree-sequence class for connected graphs with max degree <= K (K given as argv[1]).
// class key: sorted list of deficient degrees (degree < K) plus flag whether deficient vertices are pairwise adjacent.
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <stdint.h>
int n; uint32_t adj[32]; int deg[32];
void parse(char*s){n=s[0]-63;memset(adj,0,sizeof adj);memset(deg,0,sizeof deg);int p=1,val=0,cnt=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(!cnt){val=s[p++]-63;cnt=6;}cnt--;if((val>>cnt)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;deg[i]++;deg[j]++;}}}
long long W(){ long long w=0; for(int s=0;s<n;s++){uint32_t seen=1u<<s,fr=seen;int d=0; while(fr){d++;uint32_t nf=0; for(uint32_t f=fr;f;f&=f-1) nf|=adj[__builtin_ctz(f)]; nf&=~seen; if(!nf)break; w+=(long long)d*__builtin_popcount(nf); seen|=nf; fr=nf;}} return w/2;}
#define MAXC 64
char key[MAXC][64]; long long best[MAXC], cnt[MAXC]; char wit[MAXC][64]; int nc=0;
int main(int argc,char**argv){ int K=atoi(argv[1]); char line[128];
 while(fgets(line,128,stdin)){ line[strcspn(line,"\n")]=0; parse(line);
  int dd[32],nd=0; uint32_t S=0; for(int i=0;i<n;i++) if(deg[i]<K){dd[nd++]=deg[i]; S|=1u<<i;}
  int clique=1; for(int i=0;i<n;i++) if(S>>i&1) if(((adj[i]|1u<<i)&S)!=S) clique=0;
  for(int a=0;a<nd;a++)for(int b=a+1;b<nd;b++) if(dd[b]>dd[a]){int t=dd[a];dd[a]=dd[b];dd[b]=t;}
  char k[64]; int p=sprintf(k,"%s[",clique?"clique":"spread"); for(int a=0;a<nd;a++) p+=sprintf(k+p,"%d",dd[a]); sprintf(k+p,"]");
  long long w=W(); int c; for(c=0;c<nc;c++) if(!strcmp(key[c],k)) break;
  if(c==nc){ if(nc==MAXC) continue; strcpy(key[nc],k); best[nc]=1LL<<60; cnt[nc]=0; nc++; }
  if(w<best[c]){best[c]=w;cnt[c]=0;strcpy(wit[c],line);} if(w==best[c]) cnt[c]++;
 }
 for(int c=0;c<nc;c++) printf("n %d class %s minW %lld count %lld %s\n",n,key[c],best[c],cnt[c],wit[c]);
}
