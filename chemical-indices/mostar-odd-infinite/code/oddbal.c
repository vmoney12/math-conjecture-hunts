// Read graph6; print those with odd Mostar index that have at least one vertex whose incident edges are all balanced.
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
typedef unsigned long long u64;
int main(){ char s[256]; long tot=0,odd=0,out=0;
 while(fgets(s,sizeof s,stdin)){ int L=strlen(s); while(L&&(s[L-1]=='\n'||s[L-1]=='\r')) s[--L]=0;
  int n=s[0]-63; u64 adj[64]; memset(adj,0,sizeof adj); int k=0,p=1,bit=5; int val=s[1]-63;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit<0){p++;val=s[p]-63;bit=5;} if((val>>bit)&1){adj[i]|=1ULL<<j;adj[j]|=1ULL<<i;} bit--; }
  tot++; int tr[64];
  for(int v=0;v<n;v++){ u64 seen=1ULL<<v, fr=1ULL<<v; int dist=0,t=0; while(fr){ u64 nf=0; for(int u=0;u<n;u++) if(fr>>u&1) nf|=adj[u]; nf&=~seen; dist++; t+=dist*__builtin_popcountll(nf); seen|=nf; fr=nf; } tr[v]=t; }
  long mo=0; int freev=0;
  for(int u=0;u<n;u++) for(int v=u+1;v<n;v++) if(adj[u]>>v&1) mo+=labs(tr[u]-tr[v]);
  if(!(mo&1)) continue; odd++;
  for(int u=0;u<n&&!freev;u++){ int ok=1; for(int v=0;v<n;v++) if((adj[u]>>v&1)&&tr[u]!=tr[v]){ok=0;break;} if(ok) freev=1; }
  if(freev){ printf("%s %ld\n",s,mo); out++; }
 }
 fprintf(stderr,"total %ld odd %ld printed %ld\n",tot,odd,out); return 0; }
