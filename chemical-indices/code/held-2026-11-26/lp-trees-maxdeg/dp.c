// Exact DP: max of sum_{uv} f(d_u,d_v) over trees with n vertices and maximum degree exactly D.
// Flags: bit0 = some vertex has degree D; bit1 = some edge type outside the given basis.
// Usage: ./dp D nmax idx basis   (basis like "1,D/2,D" or "1,D/D,D"; D means the max degree)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define NM 402
#define DM 16
#define NEG -1e300
int D,NMAX,IDX; int inb[DM+1][DM+1];
double f(int a,int b){double x=a<b?a:b,y=a<b?b:a;switch(IDX){
 case 0:return (y*y-x*x)/(2*x*y);         // Tangent
 case 1:return 0.5*(y*y-x*x);             // SO1
 case 2:return (y*y-x*x)/(x*x+y*y);       // SO2
 case 3:return (y-x)*(x+y)*(x+y);         // SO11
 case 4:return (x+y)/(2*sqrt(x*y));       // AG
 case 5:return (y-x)*(y-x);               // sigma
 case 6:return y-x;                       // Albertson
 }return 0;}
static double R[NM][DM+1][4];      // rooted: size s, root degree d (incl. parent edge), flags
static double K[DM+1][DM+1][NM][4];// for root degree d: c children, total size t, flags
int main(int argc,char**argv){D=atoi(argv[1]);NMAX=atoi(argv[2]);IDX=atoi(argv[3]);
 memset(inb,0,sizeof inb); char*bs=strdup(argv[4]); for(char*tok=strtok(bs,"/");tok;tok=strtok(NULL,"/")){int a,b;char A[8],B[8];sscanf(tok,"%[^,],%s",A,B);a=A[0]=='D'?D:atoi(A);b=B[0]=='D'?D:atoi(B);inb[a][b]=inb[b][a]=1;}
 for(int s=0;s<NM;s++)for(int d=0;d<=DM;d++)for(int g=0;g<4;g++)R[s][d][g]=NEG;
 for(int d=0;d<=DM;d++)for(int c=0;c<=DM;c++)for(int t=0;t<NM;t++)for(int g=0;g<4;g++)K[d][c][t][g]=NEG;
 for(int d=1;d<=D;d++)K[d][0][0][0]=0;
 for(int s=1;s<=NMAX;s++){
  // rooted trees of size s: root degree d (1..D), d-1 children of total size s-1
  for(int d=1;d<=D;d++)for(int g=0;g<4;g++){double v=K[d][d-1][s-1][g]; if(v<=NEG/2)continue; int g2=g|(d==D?1:0); if(v>R[s][d][g2])R[s][d][g2]=v;}
  // unrooted answer for n=s: root degree d, d children total size s-1
  if(s>=3){double best[4]={NEG,NEG,NEG,NEG};
   for(int d=1;d<=D;d++)for(int g=0;g<4;g++){double v=K[d][d][s-1][g];if(v<=NEG/2)continue;int g2=g|(d==D?1:0);if(v>best[g2])best[g2]=v;}
   double all=fmax(best[1],best[3]); if(all>NEG/2)printf("n=%d max=%.12f basis_only=%.12f nonbasis=%.12f\n",s,all,best[1]>NEG/2?best[1]:-1e18,best[3]>NEG/2?best[3]:-1e18);}
  // add rooted trees of size s as items to knapsacks of each parent degree p
  for(int p=1;p<=D;p++){double item[4]={NEG,NEG,NEG,NEG};
   for(int d=1;d<=D;d++)for(int g=0;g<4;g++){if(R[s][d][g]<=NEG/2)continue;double v=R[s][d][g]+f(p,d);int g2=g|(inb[p][d]?0:2);if(v>item[g2])item[g2]=v;}
   for(int c=1;c<=p;c++)for(int t=s;t<=NMAX;t++)for(int g=0;g<4;g++){double a=K[p][c-1][t-s][g];if(a<=NEG/2)continue;for(int h=0;h<4;h++){if(item[h]<=NEG/2)continue;double v=a+item[h];int gg=g|h;if(v>K[p][c][t][gg])K[p][c][t][gg]=v;}}
  }
 }
}
