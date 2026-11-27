// Max sigma(T) = sum_{uv in E} (d_u-d_v)^2 over trees with n vertices, max degree exactly D,
// (a) all degrees allowed (1..D), (b) degrees restricted to {1,2,D}.
// Tree DP: best[s][d][f] = max inside a rooted subtree of size s whose root has total degree d (incl. parent edge),
// f = 1 if the subtree contains a degree-D vertex. Parent edge term added at the parent.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define NEG (-(1LL<<60))
int N,D; 
long long *best,*g,*K; // best[s][d][f], g[d][s][f] = max over child of size s, flag f, attached to parent of degree d
#define B(s,d,f) best[((s)*(D+1)+(d))*2+(f)]
#define G(d,s,f) g[((d)*(N+1)+(s))*2+(f)]
#define KK(d,j,t,f) K[(((d)*(D+1)+(j))*(N+1)+(t))*2+(f)]
int allowed[64];
long long run(long long *rootval){
 for(long long i=0;i<(long long)(N+1)*(D+1)*2;i++) best[i]=NEG;
 for(long long i=0;i<(long long)(D+1)*(N+1)*2;i++) g[i]=NEG;
 for(long long i=0;i<(long long)(D+1)*(D+1)*(N+1)*2;i++) K[i]=NEG;
 for(int d=1;d<=D;d++) KK(d,0,0,0)=0;
 for(int s=1;s<=N;s++){
  // knapsack rows for total t=s-1 using items of size <= s-1 (all g known up to s-1)
  int t=s-1;
  for(int d=1;d<=D;d++) for(int j=1;j<=D;j++) for(int f=0;f<2;f++){
    long long bv=NEG;
    for(int sz=1;sz<=t;sz++) for(int f1=0;f1<2;f1++) for(int f2=0;f2<2;f2++){ if((f1|f2)!=f) continue;
      long long a=KK(d,j-1,t-sz,f1), b=G(d,sz,f2); if(a==NEG||b==NEG) continue; if(a+b>bv) bv=a+b; }
    KK(d,j,t,f)=bv; }
  for(int d=1;d<=D;d++){ if(!allowed[d]) continue; for(int f=0;f<2;f++){
    // root of subtree has degree d: d-1 children
    long long v=NEG; int fneed = f;
    if(d==D){ if(f==1){ long long a=KK(d,d-1,t,0),b=KK(d,d-1,t,1); v=a>b?a:b; } }
    else v=KK(d,d-1,t,f);
    B(s,d,f)=v; }}
  // update g for parents of each degree pd with child size s
  for(int pd=1;pd<=D;pd++) for(int f=0;f<2;f++){ long long bv=NEG;
    for(int e=1;e<=D;e++){ long long b=B(s,e,f); if(b==NEG) continue; long long v=b+(long long)(pd-e)*(pd-e); if(v>bv) bv=v; }
    G(pd,s,f)=bv; }
 }
 // root values: root degree d with d children summing to n-1, flag 1 overall
 for(int n=2;n<=N;n++){ long long bv=NEG; for(int d=1;d<=D;d++){ if(!allowed[d]) continue;
    long long a = (d==D)? ( KK(d,d,n-1,0)>KK(d,d,n-1,1)?KK(d,d,n-1,0):KK(d,d,n-1,1) ) : KK(d,d,n-1,1);
    if(a>bv) bv=a; } rootval[n]=bv; }
 return 0;
}
int main(int argc,char**argv){ N=atoi(argv[1]); D=atoi(argv[2]);
 best=malloc(sizeof(long long)*(N+1)*(D+1)*2); g=malloc(sizeof(long long)*(D+1)*(N+1)*2); K=malloc(sizeof(long long)*(D+1)*(D+1)*(N+1)*2);
 long long *all=malloc(sizeof(long long)*(N+1)), *res=malloc(sizeof(long long)*(N+1));
 for(int d=1;d<=D;d++) allowed[d]=1; run(all);
 int X=atoi(argv[3]); for(int d=1;d<=D;d++) allowed[d]=(d==1||d==2||d==D||d==X); run(res);
 for(int n=D+1;n<=N;n++) printf("D %d n %d r %d all %lld restricted %lld %s\n",D,n,n%D,all[n],res[n], all[n]>res[n]?"NEEDS_INTERMEDIATE":"");
}
