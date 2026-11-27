// A308656 family: n = (2^a * B^b)^2 + f(c) + g(d), a,b>=0, c,d in Z, f(k)=k(a1 k+b1)/d1, g(k)=k(a2 k+b2)/d2.
// Usage: ./p2 B1 B2 a1 b1 d1 s1 a2 b2 d2 s2 N  (powers (B1^a*B2^b)^2; s=1: variable >= 0 only, s=2: all integers)   -> prints ZERO n for every 1<=n<=N with no representation.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
typedef long long ll; typedef unsigned long long u64;
static uint64_t *Bs;
static int cmpu(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b;return x<y?-1:x>y;}
#define GB(i) ((Bs[(i)>>6]>>((i)&63))&1ULL)
static u64 *vals(ll a,ll b,ll d,int sg,u64 N,u64*cnt){ u64 cap=1<<20,n=0; u64*v=malloc(cap*8);
  for(int s=0;s<sg;s++) for(ll k=(s?-1:0);;k+=(s?-1:1)){ ll t=k*(a*k+b); if(t%d){fprintf(stderr,"nonint\n");exit(1);} t/=d; if(t<0){fprintf(stderr,"neg\n");exit(1);} if((u64)t>N) break; if(n==cap){cap*=2;v=realloc(v,cap*8);} v[n++]=t; }
  *cnt=n; return v; }
int main(int c,char**v){
  u64 B1=atoll(v[1]),B=atoll(v[2]); ll a1=atoll(v[3]),b1=atoll(v[4]),d1=atoll(v[5]); int s1=atoi(v[6]); ll a2=atoll(v[7]),b2=atoll(v[8]),d2=atoll(v[9]); int s2=atoi(v[10]); u64 N=strtoull(v[11],0,10);
  u64 n1,n2; u64 *F=vals(a1,b1,d1,s1,N,&n1), *G=vals(a2,b2,d2,s2,N,&n2);
  qsort(G,n2,8,cmpu); Bs=calloc(N/64+2,8);
  #pragma omp parallel for schedule(dynamic,64)
  for(u64 i=0;i<n1;i++){ u64 f=F[i]; for(u64 j=0;j<n2;j++){ u64 m=f+G[j]; if(m>N) break; __atomic_fetch_or(&Bs[m>>6],1ULL<<(m&63),__ATOMIC_RELAXED);} }
  u64 P[4096]; int np=0; for(u64 x=1;x*x<=N;x*=B1) for(u64 y=x;y*y<=N;y*=B) P[np++]=y*y;
  // sort P ascending
  for(int i=0;i<np;i++) for(int j=i+1;j<np;j++) if(P[j]<P[i]){u64 t=P[i];P[i]=P[j];P[j]=t;}
  printf("forms P=(%llu^a*%llu^b)^2 f=k(%lldk+%lld)/%lld s=%d g=k(%lldk+%lld)/%lld s=%d N=%llu np=%d\n",B1,B,a1,b1,d1,s1,a2,b2,d2,s2,N,np);
  printf("first30:"); for(u64 n=1;n<=30;n++){ int r=0; for(int i=0;i<np&&P[i]<=n;i++) for(u64 x=0;x<n1;x++) if(F[x]<=n) for(u64 y=0;y<n2;y++) if(G[y]<=n && P[i]+F[x]+G[y]==n) r++; printf(" %d",r);} printf("\n");
  u64 z=0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:z)
  for(u64 blk=0;blk<=(N>>24);blk++){ u64 lo=blk<<24,hi=lo+(1ULL<<24); if(lo<1) lo=1; if(hi>N+1) hi=N+1;
    for(u64 n=lo;n<hi;n++){ int ok=0; for(int i=0;i<np&&P[i]<=n;i++) if(GB(n-P[i])){ok=1;break;}
      if(!ok){ z++;
        #pragma omp critical
        printf("ZERO n=%llu\n",n);} } }
  printf("DONE zeros=%llu\n",z);
}
