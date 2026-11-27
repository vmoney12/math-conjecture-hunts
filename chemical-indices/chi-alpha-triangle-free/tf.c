#include <stdio.h>
#include <string.h>
#include <math.h>
#include <stdlib.h>
#define MX 32
int main(int argc,char**argv){ int k=atoi(argv[1]); double al[]={-1,-0.95,-0.9,-0.85,-0.833333333333333333,-0.82}; int NA=6;
 char s[256]; double best[6]; char bg[6][64]; double sec[6]; long cnt=0; int n=0;
 for(int i=0;i<NA;i++){best[i]=1e300;sec[i]=1e300;}
 static double tab[6][2*MX];
 for(int i=0;i<NA;i++)for(int t=1;t<2*MX;t++)tab[i][t]=pow(t,al[i]);
 while(fgets(s,sizeof s,stdin)){ s[strcspn(s,"\n")]=0; n=s[0]-63; int eu[600],ev[600],m=0,deg[MX]={0},bit=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){int byte=bit/6,off=5-bit%6; if(((s[1+byte]-63)>>off)&1){eu[m]=i;ev[m]=j;m++;deg[i]++;deg[j]++;} bit++;}
  cnt++;
  for(int a=0;a<NA;a++){double v=0; for(int e=0;e<m;e++) v+=tab[a][deg[eu[e]]+deg[ev[e]]];
    if(v<best[a]-1e-12){sec[a]=best[a];best[a]=v;strcpy(bg[a],s);} else if(v<sec[a]) sec[a]=v;}
 }
 for(int a=0;a<NA;a++){ double K=k*(n-k)*pow(n,al[a]);
   printf("n=%d k=%d graphs=%ld alpha=%.2f min=%.12f 2nd=%.12f K_kn-k=%.12f %s %s\n",n,k,cnt,al[a],best[a],sec[a],K,bg[a], best[a]<K-1e-9?"VIOLATION":(fabs(best[a]-K)<1e-9 && fabs(sec[a]-K)<1e-9?"tie":"ok"));}
}
