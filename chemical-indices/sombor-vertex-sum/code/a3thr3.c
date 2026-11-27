// A3 (Milovanovic et al., Contrib. Math. 3 (2021), Conj 3.1) over threshold degree sequences.
// Threshold graphs with m edges, no isolated vertices <-> sets S of distinct positive integers with sum m.
// Vertex p (0..N-1, N=max S+1): deg = #{q in S: q>p} + (p in S ? p : 0).
// Margin(c) = sum_v h(d_v) - m h(1) - h(m), h(x)=x(x+2)/(g(x)+g(0)), g(x)=sqrt((x+1)^2+c^2), c=n-1.
// Checks every integer c from max(N,m+1)-1 up to CMAX(m)=ceil(m(m+2)/2)+2 (beyond it margin<0 by an analytic bound when S2<=m^2+m-2).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long double LD;
int m, S[200], ns; long long cnt; LD worst; int worstc; char worstS[1024];
int degv[400], dcount[400]; double *HT; int CM;
static inline LD h(LD x, LD c){ LD g=sqrtl((x+1)*(x+1)+c*c), g0=sqrtl(1+c*c); return x*(x+2)/(g+g0);}
void eval(){
  int N=S[0]+1; // S sorted decreasing, S[0]=max
  if(ns==1) return; // star
  cnt++;
  int inS[400]={0}; for(int i=0;i<ns;i++) inS[S[i]]=1;
  // distinct degree counts
  for(int i=0;i<=m;i++) dcount[i]=0;
  int greater=ns; long long s2=0;
  for(int p=0;p<N;p++){ if(inS[p]) greater--; // q>p in S count: recompute simply
    int gq=0; for(int i=0;i<ns;i++) if(S[i]>p) gq++;
    int d=gq+(inS[p]?p:0); dcount[d]++; s2+=(long long)d*d; }
  if(s2>(long long)m*m+m-2){ printf("S2 bound fails m=%d\n",m); exit(1);}
  int nd=0; int vals[400], mult[400]; for(int d=1;d<=m;d++) if(dcount[d]){vals[nd]=d;mult[nd]=dcount[d];nd++;}
  int c0=(N>m+1?N:m+1)-1; int cmax=(m*(m+2)+1)/2+2; long long D=(long long)m*m+m-s2; double cs=sqrt((9.0*m+(double)m*m*(m+2)*(m+2))/(2.0*D))+1; if(cs<cmax) cmax=(int)cs; if(cmax<c0) cmax=c0;
  for(int c=c0;c<=cmax;c++){
    double *row=HT+(size_t)c*(m+1); double sum=0; for(int i=0;i<nd;i++) sum+=mult[i]*row[vals[i]];
    LD mg=sum-m*row[1]-row[m];
    if(mg>worst){worst=mg;worstc=c; int o=0; for(int i=0;i<ns;i++) o+=sprintf(worstS+o,"%d,",S[i]);}
    if(mg>-1e-9L){ printf("VIOLATION/near m=%d c=%d margin=%.3Le S=",m,c,mg); for(int i=0;i<ns;i++)printf("%d,",S[i]); printf("\n"); }
  }
}
void rec(int rem, int maxp){ // choose parts decreasing
  if(rem==0){ eval(); return; }
  for(int p=(rem<maxp?rem:maxp);p>=1;p--){ // need remaining sum achievable with distinct parts < p: p(p-1)/2 >= rem-p
    if((long long)p*(p+1)/2<rem) break;
    S[ns++]=p; rec(rem-p,p-1); ns--; }
}
int main(int argc,char**argv){ int m0=atoi(argv[1]), m1=atoi(argv[2]);
  for(m=m0;m<=m1;m++){ CM=(m*(m+2)+1)/2+3; HT=malloc(sizeof(double)*(size_t)(CM+1)*(m+1));
    for(int c=0;c<=CM;c++) for(int d=0;d<=m;d++) HT[(size_t)c*(m+1)+d]=(double)h(d,c);
    cnt=0; worst=-1e30L; ns=0; rec(m,m);
    free(HT); printf("m %d threshold-nonstar %lld worst margin %.6Le at c=%d S=%s\n",m,cnt,worst,worstc,worstS); fflush(stdout);} }
