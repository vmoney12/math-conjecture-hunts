#include <stdio.h>
#include <string.h>
#include <stdint.h>
int n; uint32_t adj[32];
void parse(char*s){n=s[0]-63;memset(adj,0,sizeof adj);int p=1,val=0,cnt=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(!cnt){val=s[p++]-63;cnt=6;}cnt--;if((val>>cnt)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;}}}
int main(int argc,char**argv){ int D; long long target; sscanf(argv[1],"%d",&D); sscanf(argv[2],"%lld",&target); char line[256]; int shown=0;
 while(fgets(line,256,stdin)){line[strcspn(line,"\n")]=0;parse(line); int d[32],mx=0; for(int i=0;i<n;i++){d[i]=__builtin_popcount(adj[i]); if(d[i]>mx)mx=d[i];}
  if(mx!=D) continue; long long s=0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(adj[i]>>j&1) s+=(long long)(d[i]-d[j])*(d[i]-d[j]);
  if(s==target && shown<6){shown++; printf("%s degs:",line); int c[33]={0}; for(int i=0;i<n;i++) c[d[i]]++; for(int k=1;k<=D;k++) if(c[k]) printf(" %dx%d",c[k],k);
   printf(" edges:"); int m[33][33]={{0}}; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(adj[i]>>j&1){int a=d[i],b=d[j]; if(a>b){int t=a;a=b;b=t;} m[a][b]++;} for(int a=1;a<=D;a++)for(int b=a;b<=D;b++) if(m[a][b]) printf(" (%d,%d)x%d",a,b,m[a][b]); printf("\n");}}
}
