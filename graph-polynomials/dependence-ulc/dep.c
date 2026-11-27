/* Xie-Xu Conj 4.1: dependence polynomial D(G,x)=sum d_k x^k, d_k = C(n,k) - i_k (sets inducing >=1 edge),
   is ultra log-concave: d_k^2/C(n,k)^2 >= d_{k-1}/C(n,k-1) * d_{k+1}/C(n,k+1) for 1<=k<=n-1. Reads graph6. */
#include <stdio.h>
#include <string.h>
typedef long long ll; typedef __int128 LL;
int main(){ static char s[256]; ll C[20][20]; for(int i=0;i<20;i++){C[i][0]=1; for(int j=1;j<=i;j++) C[i][j]=C[i-1][j-1]+(j<i?C[i-1][j]:0); for(int j=i+1;j<20;j++) C[i][j]=0;}
  static unsigned char ind[1<<16]; ll cnt=0, bad=0; double minr=1e9; char minl[256]="";
  while(fgets(s,sizeof s,stdin)){ int n=s[0]-63; unsigned adj[16]={0}; const char*p=s+1; int bit=5, v=*p-63;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){ if(bit<0){p++; v=*p-63; bit=5;} if((v>>bit)&1){adj[i]|=1u<<j; adj[j]|=1u<<i;} bit--; }
    ll ik[20]={0}; ind[0]=1; ik[0]=1;
    for(unsigned S=1;S<(1u<<n);S++){ int lo=__builtin_ctz(S); unsigned R=S&(S-1); ind[S]= ind[R] && !(adj[lo]&R); if(ind[S]) ik[__builtin_popcount(S)]++; }
    ll d[20]; for(int k=0;k<=n;k++) d[k]=C[n][k]-ik[k];
    cnt++;
    for(int k=1;k<=n-1;k++){ LL lhs=(LL)d[k]*d[k]*C[n][k-1]*C[n][k+1], rhs=(LL)d[k-1]*d[k+1]*C[n][k]*C[n][k];
      if(lhs<rhs){ bad++; if(bad<=10){ s[strcspn(s,"\n")]=0; printf("FAIL %s k=%d d:",s,k); for(int j=0;j<=n;j++) printf(" %lld",d[j]); printf("\n"); } break; }
      if(rhs>0 && d[k+1]<C[n][k+1]){ double r=(double)lhs/(double)rhs; if(r<minr){ minr=r; strcpy(minl,s); minl[strcspn(minl,"\n")]=0; } } }
  }
  printf("graphs %lld failures %lld min ratio %.6f at %s\n",cnt,bad,minr,minl); }
