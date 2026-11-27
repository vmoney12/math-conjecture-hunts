/* For connected graphs (graph6 on stdin), record per pendant count p the minimum EU
   separately over trees (m = n-1) and over non-trees (m >= n). */
#include <stdio.h>
#include <string.h>
#include <math.h>
int main(void){ char s[256]; int n=0; double tmin[40],cmin[40]; long tc[40],cc[40]; char tg[40][64],cg[40][64];
 for(int i=0;i<40;i++){tmin[i]=cmin[i]=1e18;tc[i]=cc[i]=0;}
 while(fgets(s,sizeof s,stdin)){ int L=strlen(s); while(L&&(s[L-1]=='\n'))s[--L]=0;
  char*p=s; n=*p++-63; int A[32][32]={{0}},d[32]={0},bit=0,x=0,m=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){ if(!bit){x=*p++-63;bit=6;} bit--; if((x>>bit)&1){A[i][j]=A[j][i]=1;d[i]++;d[j]++;m++;} }
  double e=0; int pe=0; for(int i=0;i<n;i++){ if(d[i]==1)pe++; for(int j=i+1;j<n;j++) if(A[i][j]) e+=sqrt((double)(d[i]*d[i]+d[j]*d[j]+d[i]*d[j])); }
  if(m==n-1){ tc[pe]++; if(e<tmin[pe]){tmin[pe]=e;strcpy(tg[pe],s);} } else { cc[pe]++; if(e<cmin[pe]){cmin[pe]=e;strcpy(cg[pe],s);} } }
 for(int q=0;q<n;q++) if(tc[q]||cc[q]) printf("n=%d p=%d trees=%ld treemin=%.9f %s nontrees=%ld nontreemin=%.9f %s %s\n",n,q,tc[q],tc[q]?tmin[q]:0,tc[q]?tg[q]:"-",cc[q],cc[q]?cmin[q]:0,cc[q]?cg[q]:"-",
   (tc[q]&&cc[q])?(cmin[q]>tmin[q]+1e-9?"tree-wins":"NONTREE<=TREE"):"one-class");
 return 0; }
