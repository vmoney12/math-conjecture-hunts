// Print every cycle blow-up (canonical up to rotation and reflection) with Mostar index P.
#include <stdio.h>
#include <stdlib.h>
int W[]={1,2,2,3,3}, S[]={0,1,2,2,4}; const char*NM[]={"1","K2","2K1","K3","3K1"}; int K=5;
int L; int seq[24];
int canon(){ // seq minimal among rotations/reflections
 for(int r=0;r<L;r++) for(int f=0;f<2;f++){ if(r==0&&f==0) continue;
   for(int i=0;i<L;i++){ int j= f? ((r-i)%L+L)%L : (r+i)%L; if(seq[j]<seq[i]) return 0; if(seq[j]>seq[i]) break; } }
 return 1; }
int main(int argc,char**argv){ L=atoi(argv[1]); int P=atoi(argv[2]); int D[24][24];
 for(int a=0;a<L;a++) for(int b=0;b<L;b++){ int d=abs(a-b); if(L-d<d) d=L-d; D[a][b]=d; }
 for(int i=0;i<L;i++) seq[i]=0;
 for(;;){ int T[24];
  for(int h=0;h<L;h++){ int t=S[seq[h]]; for(int j=0;j<L;j++) t+=W[seq[j]]*D[h][j]; T[h]=t; }
  long mo=0; for(int h=0;h<L;h++){ int g=(h+1)%L; mo+=(long)W[seq[h]]*W[seq[g]]*labs(T[h]-T[g]); }
  if(mo==P && canon()){ int n=0; for(int h=0;h<L;h++) n+=W[seq[h]]; printf("L=%d n=%d:",L,n); for(int h=0;h<L;h++) printf(" %s",NM[seq[h]]); printf("\n"); }
  int i=0; while(i<L && ++seq[i]==K){ seq[i]=0; i++; } if(i==L) break; }
 return 0; }
