// Mark Steiner k-Wiener indices of trees given as gentreeg -p parent arrays (1-based, root parent 0, parents precede children).
// Usage: nauty-gentreeg -pq n [res/mod] | ./swp k X outbits
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
#define MAXN 64
u64 C[MAXN+1][MAXN+1];
int main(int argc,char**argv){
  int k=atoi(argv[1]); long X=atol(argv[2]);
  for(int i=0;i<=MAXN;i++){C[i][0]=1;for(int j=1;j<=i;j++)C[i][j]=C[i-1][j-1]+(j<=i-1?C[i-1][j]:0);}
  long nb=(X+1+63)/64; u64*bits=calloc(nb,8);
  static char buf[1<<16]; long cnt=0; u64 mn=~0ULL,mx=0;
  int par[MAXN+1],sz[MAXN+1];
  while(fgets(buf,sizeof buf,stdin)){
    int n=0; char*p=buf;
    while(*p){ while(*p==' ')p++; if(*p<'0'||*p>'9')break; int v=0; while(*p>='0'&&*p<='9'){v=v*10+(*p-'0');p++;} par[++n]=v; }
    if(n==0)continue;
    for(int i=1;i<=n;i++){sz[i]=1; if(i>1&&(par[i]<1||par[i]>=i)){fprintf(stderr,"bad parent order\n");return 1;}}
    u64 s=0;
    for(int i=n;i>=2;i--){int a=sz[i]; sz[par[i]]+=a; s+=C[n][k]-C[a][k]-C[n-a][k];}
    cnt++; if(s<mn)mn=s; if(s>mx)mx=s;
    if((long)s<=X)bits[s>>6]|=1ULL<<(s&63);
  }
  FILE*f=fopen(argv[3],"wb"); fwrite(bits,8,nb,f); fclose(f);
  fprintf(stderr,"trees=%ld min=%llu max=%llu\n",cnt,mn,mx);
  return 0;
}
