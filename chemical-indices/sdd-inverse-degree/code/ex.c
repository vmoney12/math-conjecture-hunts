// connected graphs from stdin (graph6), all with the same n and m. Track maximisers of ID = sum 1/d and SDD.
#include <stdio.h>
#include <string.h>
#include <stdint.h>
int n; uint32_t adj[32];
void parse(char*s){n=s[0]-63;memset(adj,0,sizeof adj);int p=1,val=0,cnt=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(!cnt){val=s[p++]-63;cnt=6;}cnt--;if((val>>cnt)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;}}}
int main(){char line[256]; long double bi=-1,bs=-1; char gi[64][64],gs[64][64]; int ni=0,ns=0; long long tot=0; int both=0; char cur[64];
 static char li[200000][24], ls[200000][24];
 while(fgets(line,256,stdin)){line[strcspn(line,"\n")]=0;parse(line);tot++;
  int d[32]; for(int i=0;i<n;i++) d[i]=__builtin_popcount(adj[i]);
  long double id=0,sdd=0; for(int i=0;i<n;i++){id+=1.0L/d[i]; for(int j=i+1;j<n;j++) if(adj[i]>>j&1) sdd+=(long double)d[i]/d[j]+(long double)d[j]/d[i];}
  if(id>bi+1e-12){bi=id;ni=0;} if(id>bi-1e-12 && ni<200000) strcpy(li[ni++],line);
  if(sdd>bs+1e-12){bs=sdd;ns=0;} if(sdd>bs-1e-12 && ns<200000) strcpy(ls[ns++],line);
 }
 // compare sets (graph6 from geng is canonical)
 int same = (ni==ns); if(same){ for(int a=0;a<ni;a++){int f=0; for(int b=0;b<ns;b++) if(!strcmp(li[a],ls[b])) f=1; if(!f) same=0;} }
 printf("graphs %lld IDmax %.9Lf (%d) SDDmax %.9Lf (%d) %s  ID:",tot,bi,ni,bs,ns,same?"SAME":"DIFFERENT");
 for(int a=0;a<ni&&a<4;a++) printf(" %s",li[a]); printf("  SDD:"); for(int a=0;a<ns&&a<4;a++) printf(" %s",ls[a]); printf("\n");}
