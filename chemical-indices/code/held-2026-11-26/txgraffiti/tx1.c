// TxGraffiti Conjecture 1: alpha(G)*Delta(G) >= a(G) + R(G). Reports violations and tightest cases.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
int n; u64 nb[64]; int deg[64];
int best;
void mis(u64 P,int size){ if(!P){if(size>best)best=size;return;} if(size+__builtin_popcountll(P)<=best)return;
  int v=__builtin_ctzll(P); // pick vertex of min degree in P for speed: choose any
  // branch: include v
  mis(P&~nb[v]&~(1ULL<<v),size+1);
  // exclude v (only useful if v has a neighbor in P)
  if(P&nb[v]) mis(P&~(1ULL<<v),size);}
int cmpd(const void*a,const void*b){return *(int*)b-*(int*)a;}
int residue(){int d[64];int k=n;for(int i=0;i<n;i++)d[i]=deg[i];
  while(1){qsort(d,k,sizeof(int),cmpd); if(d[0]==0)break; int x=d[0]; for(int i=1;i<=x;i++)d[i]--; d[0]=d[k-1]; k--; }
  return k;}
int main(){char line[512];long tot=0,viol=0;int minslack=1<<30;char ming[128]="";
 while(fgets(line,sizeof line,stdin)){int L=strlen(line);while(L&&line[L-1]=='\n')line[--L]=0;n=line[0]-63;memset(nb,0,sizeof nb);memset(deg,0,sizeof deg);int m=0;
  int idx=1,cur=0,k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(k==0){cur=line[idx++]-63;k=6;}int b=(cur>>(k-1))&1;k--;if(b){nb[i]|=1ULL<<j;nb[j]|=1ULL<<i;deg[i]++;deg[j]++;m++;}}
  if(n<2)continue;
  int D=0;for(int i=0;i<n;i++)if(deg[i]>D)D=deg[i];
  int s[64];for(int i=0;i<n;i++)s[i]=deg[i]; // ascending
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(s[j]<s[i]){int t=s[i];s[i]=s[j];s[j]=t;}
  int a=0,cs=0;for(int j=0;j<n;j++){cs+=s[j];if(cs<=m)a=j+1;else break;}
  int R=residue();
  best=0; mis((n==64)?~0ULL:((1ULL<<n)-1),0);
  int slack=best*D-(a+R); tot++;
  if(slack<0){viol++; if(viol<=20)printf("VIOLATION %s n=%d alpha=%d Delta=%d a=%d R=%d\n",line,n,best,D,a,R);}
  if(slack<minslack){minslack=slack;strcpy(ming,line);}
 }
 printf("graphs=%ld violations=%ld min slack (alpha*Delta-a-R)=%d at %s\n",tot,viol,minslack,ming);}
