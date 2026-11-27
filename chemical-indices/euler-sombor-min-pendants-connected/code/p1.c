/* count connected graphs with exactly one pendant vertex attaining EU = sqrt7 + 3 sqrt19 + 2 sqrt3 (n-4) */
#include <stdio.h>
#include <string.h>
#include <math.h>
int main(void){ char s[256]; int n=0; long hit=0, below=0, tot=0;
 while(fgets(s,sizeof s,stdin)){ char*p=s; n=*p++-63; int A[32][32]={{0}},d[32]={0},bit=0,x=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){ if(!bit){x=*p++-63;bit=6;} bit--; if((x>>bit)&1){A[i][j]=A[j][i]=1;d[i]++;d[j]++;} }
  int pe=0; double e=0; for(int i=0;i<n;i++){ if(d[i]==1)pe++; for(int j=i+1;j<n;j++) if(A[i][j]) e+=sqrt((double)(d[i]*d[i]+d[j]*d[j]+d[i]*d[j])); }
  if(pe!=1) continue; tot++; double v=sqrt(7)+3*sqrt(19)+2*sqrt(3)*(n-4);
  if(fabs(e-v)<1e-9) hit++; else if(e<v) below++; }
 printf("n=%d one-pendant graphs=%ld at value=%ld below=%ld (expected n-4=%d)\n",n,tot,hit,below,n-4); return 0; }
