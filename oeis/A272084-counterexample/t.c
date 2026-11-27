// A272084 (Sun 2016): a(n) = #{(x,y,z,w) in N^4 : z<w, n = x^2+y^2+z^2+w^2, 4x^2+5y^2+20zw a square}.
// (i) a(n)>0 for n>0; a(n)=1 only for n = 2^k q (q in {1,3,7}) or 4^k m (m in {21,30,38,62,70,77,142,217,237,302,382,406,453,670}).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef uint64_t u64; typedef int64_t i64;
static unsigned char q64[64],q63[63],q65[65],q11[11];
static inline int issq(u64 E){ if(!q64[E&63]||!q63[E%63]||!q65[E%65]||!q11[E%11]) return 0; u64 r=(u64)sqrtl((long double)E); while(r*r>E) r--; while((r+1)*(r+1)<=E) r++; return r*r==E; }
static int listed(u64 n){ u64 m=n; while(m%2==0) m/=2; if(m==1||m==3||m==7) return 1; static const u64 L[14]={21,30,38,62,70,77,142,217,237,302,382,406,453,670};
  m=n; while(m%4==0) m/=4; for(int i=0;i<14;i++) if(m==L[i]) return 1; return 0; }
int main(int argc,char**argv){ u64 N=strtoull(argv[1],0,10);
  for(u64 i=0;i<64;i++) q64[i*i%64]=1; for(u64 i=0;i<63;i++) q63[i*i%63]=1; for(u64 i=0;i<65;i++) q65[i*i%65]=1; for(u64 i=0;i<11;i++) q11[i*i%11]=1;
  static const int DATA[100]={1,1,1,1,2,1,1,1,2,3,3,1,2,1,2,1,3,3,2,2,1,2,3,1,3,4,4,1,4,1,2,1,3,3,3,2,2,1,2,3,5,4,2,3,3,3,2,1,2,6,6,2,3,2,2,1,3,4,4,2,3,1,6,1,5,3,4,3,4,1,4,3,4,8,4,2,1,3,2,2,5,4,4,1,6,3,6,2,5,6,7,3,2,2,2,1,3,5,9,3};
  int mism=0; for(u64 n=1;n<=100;n++){ int c=0; for(u64 x=0;x*x<=n;x++) for(u64 y=0;x*x+y*y<=n;y++) for(u64 z=0;x*x+y*y+2*z*z<=n;z++) for(u64 w=z+1;x*x+y*y+z*z+w*w<=n;w++) if(x*x+y*y+z*z+w*w==n && issq(4*x*x+5*y*y+20*z*w)) c++; if(c!=DATA[n-1]) { mism++; printf("DATA mismatch n=%llu ours %d page %d\n",(unsigned long long)n,c,DATA[n-1]); } }
  printf("DATA a(1..100) mismatches: %d\n",mism); fflush(stdout);
  unsigned char*C=calloc(N+1,1); u64 xm=(u64)sqrtl((long double)N);
  #pragma omp parallel for schedule(dynamic,1)
  for(u64 x=0;x<=xm;x++) for(u64 y=0;x*x+y*y<=N;y++){ u64 b=x*x+y*y; u64 A=4*x*x+5*y*y;
    for(u64 z=0;b+2*z*z+2*z+1<=N;z++) for(u64 w=z+1;b+z*z+w*w<=N;w++) if(issq(A+20*z*w)){ u64 m=b+z*z+w*w; unsigned char v=__atomic_load_n(&C[m],__ATOMIC_RELAXED); while(v<2 && !__atomic_compare_exchange_n(&C[m],&v,v+1,0,__ATOMIC_RELAXED,__ATOMIC_RELAXED)); } }
  u64 zeros=0,ones=0,extra=0,miss=0; printf("zeros:"); for(u64 n=1;n<=N;n++){ if(C[n]==0){ zeros++; if(zeros<30) printf(" %llu",(unsigned long long)n);} } printf("\n");
  printf("a(n)=1 not on the list:"); for(u64 n=1;n<=N;n++){ if(C[n]==1){ ones++; if(!listed(n)){ extra++; if(extra<40) printf(" %llu",(unsigned long long)n);} } else if(listed(n)){ miss++; if(miss<20) printf(" [listed but a(n)>=2 or 0: %llu]",(unsigned long long)n);} }
  printf("\nN=%llu zeros=%llu ones=%llu extra=%llu listed-but-not-1=%llu\n",(unsigned long long)N,(unsigned long long)zeros,(unsigned long long)ones,(unsigned long long)extra,(unsigned long long)miss); return 0; }
