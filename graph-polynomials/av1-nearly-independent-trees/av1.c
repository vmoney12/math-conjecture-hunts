// av_1(T) = S_1/sigma_1 over vertex subsets inducing exactly one edge; trees from gentreeg -p
#include <stdio.h>
#include <string.h>
typedef long long L; typedef __int128 I;
typedef struct{L c0,s0,c1,s1;} R; // (count,sizesum) for 0 edges and 1 edge
static R mul(R a,R b){R r; r.c0=a.c0*b.c0; r.s0=a.c0*b.s0+a.s0*b.c0;
  r.c1=a.c0*b.c1+a.c1*b.c0; r.s1=a.c0*b.s1+a.s0*b.c1+a.c1*b.s0+a.s1*b.c0; return r;}
static R add(R a,R b){R r={a.c0+b.c0,a.s0+b.s0,a.c1+b.c1,a.s1+b.s1};return r;}
static R yy(R a){R r={0,0,a.c0,a.s0};return r;}
static R tt(R a){R r={a.c0,a.s0+a.c0,a.c1,a.s1+a.c1};return r;}
int main(){
  char s[512]; int n=0; long long cnt=0, ties=0; L bS=0,bC=1; char best[512]="";
  int par[64], ch[64][64], nc[64];
  while(fgets(s,512,stdin)){
    n=0; char*q=s; int x,o; while(sscanf(q,"%d%n",&x,&o)==1){par[n++]=x; q+=o;}
    memset(nc,0,sizeof nc); for(int i=1;i<n;i++){int p=par[i]-1; ch[p][nc[p]++]=i;}
    R in[64],out[64];
    for(int v=n-1;v>=0;v--){ // children have larger index in gentreeg parent arrays? not guaranteed -> use recursion order below
    }
    // compute order by BFS
    int ord[64],h=0,t=0; ord[t++]=0; while(h<t){int v=ord[h++]; for(int k=0;k<nc[v];k++) ord[t++]=ch[v][k];}
    for(int idx=n-1;idx>=0;idx--){int v=ord[idx]; R A={1,0,0,0},B={1,0,0,0};
      for(int k=0;k<nc[v];k++){int c=ch[v][k]; A=mul(A,add(out[c],yy(in[c]))); B=mul(B,add(out[c],in[c]));}
      in[v]=tt(A); out[v]=B;}
    R T=add(in[0],out[0]); cnt++;
    I lhs=(I)T.s1*bC, rhs=(I)bS*T.c1;
    if(cnt==1||lhs>rhs){bS=T.s1;bC=T.c1;ties=1;strcpy(best,s);} else if(lhs==rhs) ties++;
  }
  best[strcspn(best,"\n")]=0;
  printf("n=%d trees=%lld max av1=%lld/%lld=%.9f ties=%lld e.g. %s\n",n,cnt,bS,bC,(double)bS/bC,ties,best);
}
