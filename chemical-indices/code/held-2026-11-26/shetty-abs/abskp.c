// Max ABS over connected graphs (graph6 stdin, n<=10) grouped by (k, v_k(G)), v_k = min #vertices whose removal leaves a k-colorable graph.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 11
int n,A[MAXN][MAXN],deg[MAXN],nbm[MAXN];
unsigned char chi[1<<MAXN], indep[1<<MAXN];
double best[MAXN][MAXN]; long nb[MAXN][MAXN],cnt[MAXN][MAXN]; char bg[MAXN][MAXN][32];
int main(){int N=0;for(int a=0;a<MAXN;a++)for(int b=0;b<MAXN;b++){best[a][b]=-1;nb[a][b]=cnt[a][b]=0;}
 char line[256];
 while(fgets(line,sizeof line,stdin)){int L=strlen(line);while(L&&line[L-1]=='\n')line[--L]=0;n=line[0]-63;N=n;memset(A,0,sizeof A);memset(deg,0,sizeof deg);memset(nbm,0,sizeof nbm);
  int idx=1,cur=0,k=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(k==0){cur=line[idx++]-63;k=6;}int b=(cur>>(k-1))&1;k--;if(b){A[i][j]=A[j][i]=1;deg[i]++;deg[j]++;nbm[i]|=1<<j;nbm[j]|=1<<i;}}
  int F=1<<n; indep[0]=1;
  for(int S=1;S<F;S++){int v=__builtin_ctz(S);int R=S&~(1<<v);indep[S]=indep[R]&&!(nbm[v]&R);}
  chi[0]=0;
  for(int S=1;S<F;S++){int v=__builtin_ctz(S);int best_=99;int R=S&~(1<<v);
    // color class containing v: I = {v} U T, T subset of R independent with v
    for(int T=R;;T=(T-1)&R){ if(indep[T|(1<<v)]){int c=1+chi[S&~(T|(1<<v))]; if(c<best_)best_=c;} if(T==0)break;}
    chi[S]=best_;}
  double s=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++)if(A[i][j]){double t=deg[i]+deg[j];s+=sqrt((t-2)/t);}
  int mx[MAXN+1];for(int kk=0;kk<=n;kk++)mx[kk]=0;
  for(int S=0;S<F;S++){int c=chi[S],sz=__builtin_popcount(S);for(int kk=c;kk<=n;kk++)if(sz>mx[kk])mx[kk]=sz;}
  for(int kk=2;kk<n;kk++){int r=n-mx[kk];cnt[kk][r]++;
    if(s>best[kk][r]+1e-9){best[kk][r]=s;nb[kk][r]=1;strcpy(bg[kk][r],line);}else if(fabs(s-best[kk][r])<=1e-9)nb[kk][r]++;}
 }
 for(int kk=2;kk<N;kk++)for(int r=0;r<N;r++)if(cnt[kk][r])printf("n=%d k=%d r=%d graphs=%ld ABSmax %.10f x%ld %s\n",N,kk,r,cnt[kk][r],best[kk][r],nb[kk][r],bg[kk][r]);
}
