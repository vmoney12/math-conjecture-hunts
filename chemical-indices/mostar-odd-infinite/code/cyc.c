// Blow-ups of the cycle C_L: level h is a regular blob (w_h vertices, internal degree r_h), consecutive levels completely joined.
// Tr(level h) = sum_j w_j D(h,j) + s_h, s_h = 2(w_h-1) - r_h. Mo = sum_h w_h w_{h+1} |T_h - T_{h+1}|.
// Prints, for each L, odd Mostar values below 100 with how many sequences give them and one example.
#include <stdio.h>
#include <stdlib.h>
int W[]={1,2,2,3,3}, S[]={0,1,2,2,4}; const char*NM[]={"1","K2","2K1","K3","3K1"}; int K=5;
int main(int argc,char**argv){ int L=atoi(argv[1]); int seq[20]={0}; long cnt[100]={0}; int ex[100][20]; int has[100]={0}; int nex[100];
 int D[20][20]; for(int a=0;a<L;a++) for(int b=0;b<L;b++){ int d=abs(a-b); if(L-d<d) d=L-d; D[a][b]=d; }
 for(;;){ int T[20];
  for(int h=0;h<L;h++){ int t=S[seq[h]]; for(int j=0;j<L;j++) t+=W[seq[j]]*D[h][j]; T[h]=t; }
  long mo=0; for(int h=0;h<L;h++){ int g=(h+1)%L; mo+= (long)W[seq[h]]*W[seq[g]]*labs(T[h]-T[g]); }
  if((mo&1)&&mo<100){ cnt[mo]++; if(!has[mo]){has[mo]=1; for(int h=0;h<L;h++) ex[mo][h]=seq[h]; int n=0; for(int h=0;h<L;h++) n+=W[seq[h]]; nex[mo]=n;} }
  int i=0; while(i<L && ++seq[i]==K){ seq[i]=0; i++; } if(i==L) break; }
 for(int p=1;p<100;p+=2) if(cnt[p]){ printf("L=%d Mo=%d count=%ld example(n=%d):",L,p,cnt[p],nex[p]); for(int h=0;h<L;h++) printf(" %s",NM[ex[p][h]]); printf("\n"); }
 return 0; }
