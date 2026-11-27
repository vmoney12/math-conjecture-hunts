// (ii)-only checker: ./t2 N a1 b1 [a2 b2 ...]; for each (a,b): n<=N with no x^2+y^2+z^2+w^2=n (x,y,z,w>=0) and a x^4+b y^3 z a square
// reports fails for "any", "w>0", "z>0" variants
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef uint64_t u64;
static unsigned char q64[64],q63[63],q65[65],q11[11];
static inline int issq(u64 E){ if(!q64[E&63]) return 0; if(!q63[E%63]||!q65[E%65]||!q11[E%11]) return 0;
  u64 r=(u64)sqrtl((long double)E); while(r*r>E) r--; while((r+1)*(r+1)<=E) r++; return r*r==E; }
static u64 isqrt64(u64 n){ u64 r=(u64)sqrtl((long double)n); while(r*r>n) r--; while((r+1)*(r+1)<=n) r++; return r; }
int main(int argc,char**argv){
  u64 N=strtoull(argv[1],0,10);
  for(u64 i=0;i<64;i++) q64[i*i%64]=1; for(u64 i=0;i<63;i++) q63[i*i%63]=1; for(u64 i=0;i<65;i++) q65[i*i%65]=1; for(u64 i=0;i<11;i++) q11[i*i%11]=1;
  u64 W=N/64+2; u64 *B0=malloc(8*W),*B1=malloc(8*W); u64 xm=isqrt64(N);
  for(int k=2;k+1<argc;k+=2){ u64 a=strtoull(argv[k],0,10), b=strtoull(argv[k+1],0,10);
    memset(B0,0,8*W); memset(B1,0,8*W); // B0: z>=0 good triples; B1: z>=1 good triples
    #pragma omp parallel for schedule(dynamic,1)
    for(u64 x=0;x<=xm;x++){ u64 ax4=a*x*x*x*x; for(u64 y=0;x*x+y*y<=N;y++){ u64 base=x*x+y*y, by3=b*y*y*y; u64 E=ax4;
        for(u64 z=0;base+z*z<=N;z++,E+=by3) if(issq(E)){ u64 m=base+z*z; __atomic_fetch_or(&B0[m>>6],1ULL<<(m&63),__ATOMIC_RELAXED); if(z) __atomic_fetch_or(&B1[m>>6],1ULL<<(m&63),__ATOMIC_RELAXED);} } }
    u64 f[3]={0,0,0}; u64 fl[3][40];
    for(u64 n=1;n<=N;n++){ int g0=0,g1=0,g2=0; for(u64 w=0;w*w<=n;w++){ u64 m=n-w*w; int b0=(B0[m>>6]>>(m&63))&1, b1=(B1[m>>6]>>(m&63))&1; if(b0) g0=1; if(b0&&w>0) g1=1; if(b1) g2=1; if(g0&&g1&&g2) break; }
      if(!g0){ if(f[0]<40) fl[0][f[0]]=n; f[0]++; } if(!g1){ if(f[1]<40) fl[1][f[1]]=n; f[1]++; } if(!g2){ if(f[2]<40) fl[2][f[2]]=n; f[2]++; } }
    const char*nm[3]={"any","w>0","z>0"};
    for(int v=0;v<3;v++){ printf("(a,b)=(%llu,%llu) %s n<=%llu fails=%llu:",(unsigned long long)a,(unsigned long long)b,nm[v],(unsigned long long)N,(unsigned long long)f[v]); for(u64 i=0;i<f[v]&&i<40;i++) printf(" %llu",(unsigned long long)fl[v][i]); printf("\n"); }
    fflush(stdout); }
  return 0; }
