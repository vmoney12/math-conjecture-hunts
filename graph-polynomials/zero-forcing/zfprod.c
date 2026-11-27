#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
static ll *P[10]; static int cnt[10];
static int unimodal(ll *z,int L){ int i0=0; while(i0<L && z[i0]==0) i0++; int peak=0; for(int i=i0+1;i<L;i++){ if(z[i]<z[i-1]) peak=1; else if(peak && z[i]>z[i-1]) return 0; } return 1; }
int main(){ char fn[64];
  for(int n=1;n<=9;n++){ sprintf(fn,"zc_%d.txt",n); FILE*f=fopen(fn,"r"); int cap=1<<16; P[n]=malloc(sizeof(ll)*(n+1)*cap); int c=0; ll v;
    while(fscanf(f,"%lld",&v)==1){ P[n][c*(n+1)]=v; for(int i=1;i<=n;i++) fscanf(f,"%lld",&P[n][c*(n+1)+i]); c++; } cnt[n]=c; fclose(f); }
  for(int N=2;N<=18;N++){ long long pairs=0, bad=0;
    for(int a=1;a<=9;a++){ int b=N-a; if(b<a||b>9) continue;
      for(int i=0;i<cnt[a];i++) for(int j=(a==b?i:0);j<cnt[b];j++){ ll z[20]={0}; ll *p=&P[a][i*(a+1)], *q=&P[b][j*(b+1)];
        for(int s=0;s<=a;s++) if(p[s]) for(int t=0;t<=b;t++) z[s+t]+=p[s]*q[t];
        pairs++; if(!unimodal(z,N+1)){ if(bad<3){ printf("N=%d a=%d b=%d Z=",N,a,b); for(int k=0;k<=N;k++) printf(" %lld",z[k]); printf("  p="); for(int s=0;s<=a;s++) printf(" %lld",p[s]); printf("  q="); for(int t=0;t<=b;t++) printf(" %lld",q[t]); printf("\n"); } bad++; } } }
    printf("N=%d pairs %lld nonunimodal %lld\n",N,pairs,bad); fflush(stdout); }
  return 0; }
