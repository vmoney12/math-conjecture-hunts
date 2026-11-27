// Wali-Qian-Shi (MATCH 91 (2024) 499-512) Thm 2: for f with Property P, max I_f over connected graphs, n vertices, matching number beta (n > 2 beta)
// equals max_i I_f(H_i), H_i = K_i v (K_{2b-2i+1} u empty_{n-2b+i-1}). Exhaustive over geng -c n (graph6 stdin).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define NI 17
const char* NAME[NI]={"first Zagreb x+y","hyper-Zagreb (x+y)^2","forgotten x2+y2","first Gourava x+y+xy","first hyper-Gourava","gen sum-conn (x+y)^1.5","gen Randic (xy)^1.5","hyper F (x2+y2)^2","reformulated Zagreb (x+y-2)^2","second Zagreb xy","second Gourava (x+y)xy","second hyper-Gourava","second hyper-Zagreb (xy)^2","Sombor","Y-index x3+y3","Dharwad sqrt(x3+y3)","gen Randic (xy)^1"};
double F(int k,double x,double y){switch(k){case 0:return x+y;case 1:return (x+y)*(x+y);case 2:return x*x+y*y;case 3:return x+y+x*y;case 4:return pow(x+y+x*y,2);case 5:return pow(x+y,1.5);case 6:return pow(x*y,1.5);case 7:return pow(x*x+y*y,2);case 8:return pow(x+y-2,2);case 9:return x*y;case 10:return (x+y)*x*y;case 11:return pow((x+y)*x*y,2);case 12:return pow(x*y,2);case 13:return sqrt(x*x+y*y);case 14:return x*x*x+y*y*y;case 15:return sqrt(x*x*x+y*y*y);default:return x*y;}}
int n,nb[16];
int best_m;
void mm(int S,int cur){ if(cur+__builtin_popcount(S)/2<=best_m)return; if(!S){if(cur>best_m)best_m=cur;return;}
 int u=__builtin_ctz(S); int R=S&~(1<<u); int N=nb[u]&R; while(N){int v=__builtin_ctz(N);N&=N-1; mm(R&~(1<<v),cur+1);} mm(R,cur);}
double Hval(int k,int n,int b,int i){double s=0;double D=n-1,c=2*b-i;int cl=2*b-2*i+1,ind=n-2*b+i-1; if(ind<0)return -1;
 s+=i*(i-1)/2.0*F(k,D,D)+i*(double)cl*F(k,D,c)+cl*(cl-1)/2.0*F(k,c,c)+i*(double)ind*F(k,D,i);return s;}
int main(int argc,char**argv){n=atoi(argv[1]);double best[NI][16];char bg[NI][16][64];long cnt[16]={0};
 for(int k=0;k<NI;k++)for(int b=0;b<16;b++)best[k][b]=-1;
 char line[256];int deg[16],eu[64],ev[64];
 while(fgets(line,sizeof line,stdin)){int L=strlen(line);while(L&&line[L-1]=='\n')line[--L]=0;int nn=line[0]-63;memset(deg,0,sizeof deg);memset(nb,0,sizeof nb);
  int idx=1,cur=0,bits=0,me=0;for(int j=1;j<nn;j++)for(int i=0;i<j;i++){if(!bits){cur=line[idx++]-63;bits=6;}int bb=(cur>>(bits-1))&1;bits--;if(bb){deg[i]++;deg[j]++;nb[i]|=1<<j;nb[j]|=1<<i;eu[me]=i;ev[me]=j;me++;}}
  best_m=0; mm((1<<nn)-1,0); int b=best_m; if(2*b>=nn)continue; cnt[b]++;
  for(int k=0;k<NI;k++){double s=0;for(int e=0;e<me;e++)s+=F(k,deg[eu[e]],deg[ev[e]]); if(s>best[k][b]+1e-9){best[k][b]=s;strcpy(bg[k][b],line);}}}
 for(int b=1;2*b<n;b++){ if(!cnt[b])continue; printf("n=%d beta=%d graphs %ld\n",n,b,cnt[b]);
  for(int k=0;k<NI;k++){double hm=-1;int hi=0;for(int i=1;i<=b;i++){double h=Hval(k,n,b,i);if(h>hm){hm=h;hi=i;}}
   printf("  %-30s max %.6f  max_i H_i %.6f (i=%d) %s %s\n",NAME[k],best[k][b],hm,hi,best[k][b]>hm+1e-6*fmax(1,hm)?"BEATEN":(fabs(best[k][b]-hm)<1e-6*fmax(1,hm)?"ok":"H-NOT-REACHED?"),best[k][b]>hm+1e-6*fmax(1,hm)?bg[k][b]:"");}}
}
