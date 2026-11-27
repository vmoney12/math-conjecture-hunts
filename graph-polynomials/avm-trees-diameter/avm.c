/* avm: average size of maximal matchings of trees read as gentreeg -p parent arrays (1-based, root parent 0).
   Tree DP with (count, total size) pairs:
     A(v): v matched to a child;  B(v): v unmatched, all children matched (parent must be matched);
     C(v): v left for its parent (children in A or B).
   Leaf: A=0, B=(1,0), C=(1,0).  B(v)=prod A(c);  C(v)=prod (A(c)+B(c));
     A(v)=sum_c0 [C(c0) * prod_{c!=c0} (A(c)+B(c))] with +1 edge.  Total = A(root)+B(root).
   Reports per input: minimum avm (exact), number of trees attaining it, a minimizer, and the avm of the spider
   S_n(1^{n-d},(d-1)^1) (center with n-d pendant leaves and one path of length d-1); argument: d. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef unsigned __int128 u128;
typedef struct { u128 c, s; } P;
static P mul(P a, P b){ P r; r.c=a.c*b.c; r.s=a.s*b.c+a.c*b.s; return r; }
static P add(P a, P b){ P r; r.c=a.c+b.c; r.s=a.s+b.s; return r; }
static P addedge(P a){ a.s+=a.c; return a; }
#define MAXN 64
static int par[MAXN+1], n;
static P eval(void){
  static P A[MAXN+1],B[MAXN+1],C[MAXN+1]; static int head[MAXN+1], nxt[MAXN+1];
  for(int v=1;v<=n;v++) head[v]=0;
  for(int v=n;v>=2;v--){ nxt[v]=head[par[v]]; head[par[v]]=v; }
  for(int v=n;v>=1;v--){
    P one={1,0}, zero={0,0};
    P prodA=one, prodAB=one; int k=0; P ch[MAXN]; P ab[MAXN];
    for(int c=head[v];c;c=nxt[c]){ prodA=mul(prodA,A[c]); ab[k]=add(A[c],B[c]); ch[k]=C[c]; k++; }
    for(int i=0;i<k;i++) prodAB=mul(prodAB,ab[i]);
    P a=zero;
    if(k){ /* prefix/suffix products of ab */
      P pre[MAXN+1], suf[MAXN+1]; pre[0]=one; for(int i=0;i<k;i++) pre[i+1]=mul(pre[i],ab[i]); suf[k]=one; for(int i=k-1;i>=0;i--) suf[i]=mul(suf[i+1],ab[i]);
      for(int i=0;i<k;i++) a=add(a, addedge(mul(ch[i], mul(pre[i],suf[i+1])))); }
    A[v]=a; B[v]=prodA; C[v]=prodAB; }
  return add(A[1],B[1]); }
static int lt(P x, P y){ return x.s*y.c < y.s*x.c; }   /* avm(x) < avm(y) */
static int eq(P x, P y){ return x.s*y.c == y.s*x.c; }
static void pr128(u128 v){ char b[64]; int i=63; b[i]=0; if(!v){ printf("0"); return; } while(v){ b[--i]='0'+(int)(v%10); v/=10; } printf("%s",b+i); }
int main(int argc,char**argv){
  int d = argc>1? atoi(argv[1]) : -1;
  char line[4096], minline[4096]=""; P best={0,0}; long long cnt=0, ties=0; int first=1; int N=0;
  while(fgets(line,sizeof line,stdin)){
    int k=0; char*p=line; char*e;
    while(1){ long x=strtol(p,&e,10); if(e==p) break; par[++k]=(int)x; p=e; }
    if(k==0) continue; n=k; N=n; cnt++;
    P r=eval();
    if(first || lt(r,best)){ best=r; ties=1; strcpy(minline,line); first=0; }
    else if(eq(r,best)) ties++; }
  /* spider: vertex 1 center; vertices 2..n-d+1 leaves; path n-d+2 .. n of length d-1 hanging from 1 */
  P sp={0,0};
  if(d>=2 && N>d){ n=N; for(int v=2; v<=n-d+1; v++) par[v]=1; par[n-d+2]=1; for(int v=n-d+3; v<=n; v++) par[v]=v-1; sp=eval(); }
  int L=strlen(minline); while(L && (minline[L-1]=='\n')) minline[--L]=0;
  printf("n=%d d=%d trees=%lld min_avm=", N, d, cnt); pr128(best.s); printf("/"); pr128(best.c);
  printf(" (%.9f) attained_by=%lld minimizer=[%s] spider_avm=", (double)best.s/(double)best.c, ties, minline); pr128(sp.s); printf("/"); pr128(sp.c);
  printf(" spider_is_min=%s unique=%s\n", (sp.c && eq(sp,best))? "yes":"NO", ties==1? "yes":"NO");
  return 0; }
