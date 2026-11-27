// Max ABS over connected bipartite graphs (graph6 stdin), grouped by vertex connectivity.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 20
int n,A[MAXN][MAXN],deg[MAXN];
int conn_without(int mask){int start=-1;for(int i=0;i<n;i++)if(!(mask>>i&1)){start=i;break;} if(start<0)return 1;
 int seen=1<<start,st[MAXN],sp=0;st[sp++]=start;while(sp){int u=st[--sp];for(int v=0;v<n;v++)if(A[u][v]&&!(mask>>v&1)&&!(seen>>v&1)){seen|=1<<v;st[sp++]=v;}}
 int rest=((1<<n)-1)&~mask; return seen==rest;}
int kappa(){int dmin=99;for(int i=0;i<n;i++)if(deg[i]<dmin)dmin=deg[i];
 // complete graph-like? bipartite never complete for n>2
 for(int k=1;k<dmin;k++){ // test subsets of size k
   int c[MAXN];for(int i=0;i<k;i++)c[i]=i;
   while(1){int m=0;for(int i=0;i<k;i++)m|=1<<c[i]; if(n-k>=2 && !conn_without(m)) return k;
     int i=k-1;while(i>=0&&c[i]==n-k+i)i--; if(i<0)break; c[i]++;for(int j=i+1;j<k;j++)c[j]=c[j-1]+1;}
 }
 return dmin;}
int main(){double best[MAXN];long nb[MAXN],cnt[MAXN];char bg[MAXN][64];int N=0;
 for(int i=0;i<MAXN;i++){best[i]=-1;nb[i]=0;cnt[i]=0;}
 char line[256];
 while(fgets(line,sizeof line,stdin)){int L=strlen(line);while(L&&line[L-1]=='\n')line[--L]=0;n=line[0]-63;N=n;memset(A,0,sizeof A);memset(deg,0,sizeof deg);
  int idx=1,cur=0,k=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(k==0){cur=line[idx++]-63;k=6;}int b=(cur>>(k-1))&1;k--;if(b){A[i][j]=A[j][i]=1;deg[i]++;deg[j]++;}}
  int kp=kappa();
  double s=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++)if(A[i][j]){double t=deg[i]+deg[j];s+=sqrt((t-2)/t);}
  cnt[kp]++;
  if(s>best[kp]+1e-9){best[kp]=s;nb[kp]=1;strcpy(bg[kp],line);}else if(fabs(s-best[kp])<=1e-9)nb[kp]++;
 }
 for(int p=0;p<MAXN;p++)if(cnt[p])printf("n=%d kappa=%d graphs=%ld ABSmax %.10f x%ld %s\n",N,p,cnt[p],best[p],nb[p],bg[p]);
}
