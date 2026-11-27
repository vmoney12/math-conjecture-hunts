// Max Wiener index over transmission irregular (TI) trees. Input: gentreeg -p parent arrays.
// Prints count of TI trees, max W among them, and every TI tree attaining the max (parent array).
#include <stdio.h>
#include <string.h>
typedef long long ll;
int main(){ static char buf[1<<16]; int par[64],sz[64]; ll tr[64]; static char seen[1<<16];
 long cnt=0,ti=0; ll best=-1; static char bestlines[64][512]; int nb=0;
 while(fgets(buf,sizeof buf,stdin)){ int n=0; char*p=buf; char line[512]; strncpy(line,buf,511); line[511]=0;
  while(*p){ while(*p==' ')p++; if(*p<'0'||*p>'9')break; int v=0; while(*p>='0'&&*p<='9'){v=v*10+(*p-'0');p++;} par[++n]=v; }
  if(!n)continue; cnt++;
  for(int i=1;i<=n;i++)sz[i]=1;
  ll W=0,t1=0;
  for(int i=n;i>=2;i--){ sz[par[i]]+=sz[i]; W+=(ll)sz[i]*(n-sz[i]); t1+=sz[i]; }
  if(W<best)continue;               // cannot improve or tie
  tr[1]=t1; int ok=1;
  for(int i=2;i<=n;i++) tr[i]=tr[par[i]]+n-2*sz[i];
  for(int i=1;i<=n&&ok;i++){ if(seen[tr[i]]) ok=0; seen[tr[i]]=1; }
  for(int i=1;i<=n;i++) seen[tr[i]]=0;
  if(!ok)continue;
  ti++;   // note: counts only TI trees with W >= running best
  if(W>best){best=W;nb=0;}
  if(nb<64){ int L=strlen(line); while(L&&line[L-1]=='\n')line[--L]=0; strcpy(bestlines[nb++],line);}
 }
 printf("trees %ld  maxW_TI %lld  (#TI trees seen with W>=running best: %ld)  #attaining %d\n",cnt,best,ti,nb);
 for(int i=0;i<nb;i++)printf("  %s\n",bestlines[i]);
}
