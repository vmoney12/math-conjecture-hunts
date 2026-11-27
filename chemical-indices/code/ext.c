// per-m min and max of edge-additive indices sum f(du,dv); reads graph6 (one n), prints per m
#include <stdio.h>
#include <string.h>
#include <math.h>
#define MX 32
#define NF 6
const char* names[NF]={"chi-1","chi-0.5","chi-0.1","ABC","ISI","AZI"};
double f(int t,int a,int b){switch(t){case 0:return 1.0/(a+b);case 1:return pow(a+b,-0.5);case 2:return pow(a+b,-0.1);
 case 3:return sqrt((a+b-2.0)/(a*(double)b));case 4:return a*(double)b/(a+b);case 5:{double x=a*(double)b/(a+b-2.0);return x*x*x;}}return 0;}
double mn[NF][MX*MX/2],mx[NF][MX*MX/2],mn2[NF][MX*MX/2],mx2[NF][MX*MX/2]; char gmn[NF][MX*MX/2][64],gmx[NF][MX*MX/2][64]; long cnt[MX*MX/2];
int main(){ char s[256]; int n=0; for(int t=0;t<NF;t++)for(int m=0;m<MX*MX/2;m++){mn[t][m]=mn2[t][m]=1e300;mx[t][m]=mx2[t][m]=-1e300;}
 static double tab[NF][MX][MX];
 for(int t=0;t<NF;t++)for(int a=1;a<MX;a++)for(int b=1;b<MX;b++) tab[t][a][b]=(t==5&&a+b==2)?0:f(t,a,b);
 while(fgets(s,sizeof s,stdin)){ s[strcspn(s,"\n")]=0; n=s[0]-63; int eu[600],ev[600],m=0,deg[MX]={0}; int bit=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){int byte=bit/6,off=5-bit%6; if(((s[1+byte]-63)>>off)&1){eu[m]=i;ev[m]=j;m++;deg[i]++;deg[j]++;} bit++;}
  cnt[m]++;
  for(int t=0;t<NF;t++){double v=0; for(int e=0;e<m;e++) v+=tab[t][deg[eu[e]]][deg[ev[e]]];
   if(v<mn[t][m]-1e-12){mn2[t][m]=mn[t][m];mn[t][m]=v;strcpy(gmn[t][m],s);} else if(v<mn2[t][m]) mn2[t][m]=v;
   if(v>mx[t][m]+1e-12){mx2[t][m]=mx[t][m];mx[t][m]=v;strcpy(gmx[t][m],s);} else if(v>mx2[t][m]) mx2[t][m]=v;}
 }
 for(int m=0;m<MX*MX/2;m++) if(cnt[m]) for(int t=0;t<NF;t++)
  printf("n=%d m=%d %s min %.12f (2nd %.12f) %s max %.12f (2nd %.12f) %s\n",n,m,names[t],mn[t][m],mn2[t][m],gmn[t][m],mx[t][m],mx2[t][m],gmx[t][m]);
}
