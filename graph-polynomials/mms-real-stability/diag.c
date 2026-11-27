// For indifference graphs G(d) (Hessenberg functions h), print diagonal specialisations
// g_{k,j}(t) = X_G(t,..,t [j], 1,..,1 [k-j]) = sum_U P(G[U],j) P(G[V\U],k-j) t^{|U|}, 1<=j<=k/2, 2<=k<=K.
// P(G[U],m) = prod_{v in U} (m - |[l_v,v-1] cap U|) (perfect elimination order).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef __int128 i128; typedef long long ll;
static int n,K; static int h[20], l[20]; static long long graphs=0;
static void out(){
  // l_v = min{i: h[i]>=v}
  for(int v=0;v<n;v++){ int i=0; while(h[i]<v) i++; l[v]=i; }
  int full=(1<<n)-1;
  static ll A[1<<14][16]; // A[U][m] = P(G[U],m) for m=0..K
  for(int U=0;U<=full;U++){
    int d[20],cnt=0;
    for(int v=0;v<n;v++) if(U>>v&1){ int mask=((1<<v)-1)&~((1<<l[v])-1); d[cnt++]=__builtin_popcount(U&mask); }
    for(int m=0;m<=K;m++){ ll p=1; for(int a=0;a<cnt;a++){ p*= (m-d[a]); if(!p) break; } A[U][m]=p; }
  }
  printf("G");
  for(int v=0;v<n;v++) printf(" %d",h[v]);
  printf("\n");
  for(int k=2;k<=K;k++) for(int j=1;2*j<=k;j++){
    i128 c[20]; memset(c,0,sizeof c);
    for(int U=0;U<=full;U++){ ll a=A[U][j]; if(!a) continue; ll b=A[full^U][k-j]; if(!b) continue; c[__builtin_popcount(U)]+=(i128)a*b; }
    printf("%d %d",k,j); for(int s=0;s<=n;s++){ ll v=(ll)c[s]; if((i128)v!=c[s]){ fprintf(stderr,"overflow\n"); exit(1);} printf(" %lld",v);} printf("\n");
  }
  graphs++;
}
static void rec(int i,int lo){ // h[i] >= max(i, h[i-1])
  if(i==n){ out(); return; }
  int start = lo>i?lo:i;
  for(int v=start; v<n; v++){ h[i]=v; rec(i+1,v); }
}
int main(int argc,char**argv){ n=atoi(argv[1]); K=atoi(argv[2]); rec(0,0); fprintf(stderr,"graphs %lld\n",graphs); }
