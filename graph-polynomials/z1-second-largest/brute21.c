// brute force over all edge subsets: count subsets with exactly one pair of adjacent edges
#include <stdio.h>
#include <stdlib.h>
int main(int argc,char**argv){ // args: leg lengths
  int par[64],n=1; par[0]=-1;
  for(int i=1;i<argc;i++){int L=atoi(argv[i]),prev=0; for(int j=0;j<L;j++){par[n]=prev; prev=n; n++;}}
  int m=n-1, eu[64],ev[64]; for(int i=1;i<n;i++){eu[i-1]=i;ev[i-1]=par[i];}
  long long z0=0,z1=0;
  for(long long S=0;S<(1LL<<m);S++){int deg[64]={0}; for(int e=0;e<m;e++) if(S>>e&1){deg[eu[e]]++;deg[ev[e]]++;}
    long long p=0; for(int v=0;v<n;v++) p+=deg[v]*(deg[v]-1)/2; if(p==0)z0++; else if(p==1)z1++;}
  printf("n=%d legs:",n); for(int i=1;i<argc;i++)printf(" %s",argv[i]); printf("  Z0=%lld Z1=%lld\n",z0,z1);
}
