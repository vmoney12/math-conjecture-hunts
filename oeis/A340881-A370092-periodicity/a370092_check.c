#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
int phi(int k){int r=k;for(int p=2;p*p<=k;p++) if(k%p==0){while(k%p==0)k/=p; r-=r/p;} if(k>1) r-=r/k; return r;}
int main(int c,char**v){ int K=atoi(v[1]), N=atoi(v[2]); ll*a=malloc(8*(N+1)),*row=malloc(8*(N+2)),*cj=malloc(8*(N+1));
 int nbad=0;
 for(int k=3;k<=K;k++){ ll m2=2*(ll)k, t=1; // t=(-2)^j mod 2k
  for(int j=1;j<=N;j++){ t=(t*(m2-2))%m2; ll s=(1-((j&1)?-1:1)-t)%m2; if(s<0)s+=m2; cj[j]=(s/2)%k; }
  for(int i=0;i<=N+1;i++) row[i]=0; row[0]=1; a[0]=1%k;
  for(int n=1;n<=N;n++){ for(int j=n;j>=1;j--) row[j]=(row[j]+row[j-1])%k; // row = C(n,.)
    ll s=(n&1)?k-1:1; for(int j=1;j<=n;j++) s=(s+cj[j]*row[j]%k*a[n-j])%k; a[n]=s%k; }
  if(c>3){ int mp=0; for(int q=1;q<=N/4&&!mp;q++){int g=1; for(int n=N/2;n+q<=N;n++) if(a[n]!=a[n+q]){g=0;break;} if(g) mp=q;} printf("k=%d minimal period %d phi=%d\n",k,mp,phi(k)); }
  int P=phi(k); int start=N/2; int ok=1; for(int n=start;n+P<=N;n++) if(a[n]!=a[n+P]){ok=0;break;}
  // find minimal preperiod for period P
  int pre=-1; if(ok){ pre=start; while(pre>0 && a[pre-1]==a[pre-1+P]) pre--; }
  if(!ok){ nbad++; if(nbad<=20) printf("k=%d phi=%d: not periodic with period phi(k) on [%d,%d]\n",k,P,start,N); }
  else if(pre>20) printf("k=%d phi=%d preperiod %d\n",k,P,pre);
 }
 printf("done K=%d N=%d bad=%d\n",K,N,nbad); }
