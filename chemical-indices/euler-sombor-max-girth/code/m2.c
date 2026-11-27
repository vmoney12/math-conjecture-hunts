// test M2(G) * n^2 >= 4 m^3 on graph6 input; prints min ratio M2 n^2/(4 m^3)
#include <stdio.h>
#include <string.h>
#include <stdint.h>
int main(){ char line[256]; double best=1e18; char bl[256]=""; long cnt=0;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; int n=line[0]-63; uint32_t A[32]={0}; int k=0;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ int byte=1+k/6,bit=5-k%6; if(((line[byte]-63)>>bit)&1){A[i]|=1u<<j;A[j]|=1u<<i;} k++; }
    int d[32]; long m=0; for(int i=0;i<n;i++){ d[i]=__builtin_popcount(A[i]); m+=d[i]; } m/=2; if(!m) continue;
    double M2=0; for(int u=0;u<n;u++) for(uint32_t f=A[u]&~((2u<<u)-1);f;f&=f-1){ int v=__builtin_ctz(f); M2+=(double)d[u]*d[v]; }
    double r=M2*n*n/(4.0*m*m*m); cnt++; if(r<best){best=r; strcpy(bl,line);} }
  printf("graphs=%ld min M2*n^2/(4m^3)=%.6f at %s\n",cnt,best,bl); }
