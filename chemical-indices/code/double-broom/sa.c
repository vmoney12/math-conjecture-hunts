// Simulated annealing over connected graphs with n vertices and diameter exactly d, maximising W. Compares with the balanced double broom.
// Usage: ./sa n d iters seed
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MX 80
typedef long long ll;
int n,d; unsigned char A[MX][MX];
static unsigned long long rs; static inline unsigned long long rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
// returns W, or -1 if disconnected or diameter != d
ll eval(){ ll W=0; int diam=0; for(int a=0;a<n;a++){ int D[MX],q[MX],h=0,t=0; for(int i=0;i<n;i++)D[i]=-1; D[a]=0;q[t++]=a; while(h<t){int x=q[h++]; for(int y=0;y<n;y++) if(A[x][y]&&D[y]<0){D[y]=D[x]+1;q[t++]=y;}} if(t<n) return -1; for(int b=a+1;b<n;b++){W+=D[b]; if(D[b]>diam)diam=D[b];} if(diam>d) return -1; } return diam==d?W:-1; }
void dbroom(){ memset(A,0,sizeof A); // path 0..d, extra leaves split between vertex 1 and vertex d-1
 for(int i=0;i<d;i++)A[i][i+1]=A[i+1][i]=1; int extra=n-d-1; int a=extra/2; int v=d+1; for(int i=0;i<extra;i++){ int s=(i<a)?1:d-1; A[v][s]=A[s][v]=1; v++; } }
void g6(char*out){ int k=0; out[0]=63+n; int len=(n*(n-1)/2+5)/6; for(int i=1;i<=len;i++)out[i]=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++){ if(A[i][j]) out[1+k/6]|=1<<(5-k%6); k++; } for(int i=1;i<=len;i++)out[i]+=63; out[len+1]=0; }
int main(int argc,char**argv){ n=atoi(argv[1]); d=atoi(argv[2]); long iters=atol(argv[3]); rs=atoll(argv[4])*2654435761ULL+1;
 dbroom(); ll Wdb=eval(); if(Wdb<0){printf("bad db\n");return 1;}
 ll best=Wdb, cur=Wdb; unsigned char B[MX][MX]; memcpy(B,A,sizeof A); int besttree=1;
 double T0=atof(argv[5]), T; if(argc>6){ do{ memset(A,0,sizeof A); for(int i=0;i<d;i++)A[i][i+1]=A[i+1][i]=1; for(int v=d+1;v<n;v++){ int p=1+rnd()%(d-1); if(rnd()%2 && v>d+1) p=d+1+rnd()%(v-d-1); A[v][p]=A[p][v]=1; } cur=eval(); }while(cur<0); }
 for(long it=0;it<iters;it++){ T=T0*(1.0-(double)it/iters)+1e-9;
  int mv=rnd()%3; int u=rnd()%n,v=rnd()%n,w=rnd()%n; if(u==v) continue;
  if(mv==0){ A[u][v]^=1; A[v][u]^=1; ll x=eval(); if(x>=0 && (x>=cur || exp((x-cur)/T)*4294967296.0 > (rnd()&0xffffffffULL))) cur=x; else {A[u][v]^=1;A[v][u]^=1;} }
  else { // rotate: edge u-v to u-w
   if(!A[u][v]||A[u][w]||w==u) continue; A[u][v]=A[v][u]=0; A[u][w]=A[w][u]=1; ll x=eval();
   if(x>=0 && (x>=cur || exp((x-cur)/T)*4294967296.0 > (rnd()&0xffffffffULL))) cur=x; else {A[u][w]=A[w][u]=0; A[u][v]=A[v][u]=1;} }
  if(cur>best){ best=cur; memcpy(B,A,sizeof A); int m=0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) m+=A[i][j]; besttree=(m==n-1); }
 }
 memcpy(A,B,sizeof A); char s[2000]; g6(s); int m=0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) m+=A[i][j];
 printf("n %d d %d doublebroom %lld best %lld edges %d %s %s\n",n,d,Wdb,best,m,best>Wdb?"BEATS DOUBLE BROOM":(best==Wdb?"ties":"below"),s);
}
