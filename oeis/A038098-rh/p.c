// A038098 (Sun 2015): pi(n^k)/n^k strictly decreasing in n >= 2 for each k > 2.
// Segmented odd-only sieve to X; record pi at every n^k <= X for k = 2..12; compare pi(m^k)*n^k vs pi(n^k)*m^k exactly (128-bit).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
int main(int c,char**v){ u64 X=atoll(v[1]);
 // targets: all n^k <= X, k=2..12
 int K=12; u64 *tg[13]; int nt[13]; u64 *pv[13];
 for(int k=2;k<=K;k++){ int cnt=0; for(u64 n=2;;n++){ u128 t=1; for(int j=0;j<k;j++) t*=n; if(t>X) break; cnt++; } nt[k]=cnt; tg[k]=malloc(8*(cnt+1)); pv[k]=malloc(8*(cnt+1));
   for(int i=0;i<cnt;i++){ u64 n=i+2; u128 t=1; for(int j=0;j<k;j++) t*=n; tg[k][i]=(u64)t; } }
 u64 sq=1; while(sq*sq<=X) sq++; char*sm=calloc(sq+1,1); u64*ps=malloc(8*sq); long np=0;
 for(u64 i=2;i<=sq;i++) if(!sm[i]){ ps[np++]=i; for(u64 j=i*i;j<=sq;j+=i) sm[j]=1; }
 u64 S=1<<25; char*seg=malloc(S); // segment over odd numbers: index i -> lo+2i
 int ptr[13]; for(int k=2;k<=K;k++) ptr[k]=0;
 u64 pi=1; // count 2
 // handle targets < 3: 4 is first target, fine
 for(u64 lo=3; lo<=X; lo+=2*S){ u64 hi=lo+2*S-2; if(hi>X) hi=X; u64 len=(hi-lo)/2+1; memset(seg,1,len);
   for(long i=1;i<np;i++){ u64 p=ps[i]; if(p*p>hi) break; u64 st=p*p; if(st<lo){ st=((lo+p-1)/p)*p; if(!(st&1)) st+=p; } for(u64 j=st;j<=hi;j+=2*p) seg[(j-lo)/2]=0; }
   for(u64 i=0;i<len;i++){ u64 x=lo+2*i; // before counting x, record targets in [x-1, x) i.e. targets t with t < x and t >= x-2? handle: targets t: pi(t) = count of primes <= t
     // process targets equal to x-1 (even) first
     for(int k=2;k<=K;k++) while(ptr[k]<nt[k] && tg[k][ptr[k]]<x){ pv[k][ptr[k]]=pi; ptr[k]++; }
     if(seg[i]) pi++;
     for(int k=2;k<=K;k++) while(ptr[k]<nt[k] && tg[k][ptr[k]]==x){ pv[k][ptr[k]]=pi; ptr[k]++; } }
 }
 for(int k=2;k<=K;k++) while(ptr[k]<nt[k]){ pv[k][ptr[k]]=pi; ptr[k]++; }
 printf("pi(X)=%llu (X=%llu)\n",(unsigned long long)pi,(unsigned long long)X);
 for(int k=2;k<=K;k++){ long fails=0; int shown=0;
   for(int i=0;i+1<nt[k];i++){ // compare n=i+2 and n+1
     u128 lhs=(u128)pv[k][i+1]*tg[k][i], rhs=(u128)pv[k][i]*tg[k][i+1]; // pi((n+1)^k)/(n+1)^k < pi(n^k)/n^k  <=> lhs < rhs
     if(!(lhs<rhs)){ fails++; if(shown<8){ printf("k=%d fails at n=%d: pi(%llu)=%llu, pi(%llu)=%llu\n",k,i+2,(unsigned long long)tg[k][i],(unsigned long long)pv[k][i],(unsigned long long)tg[k][i+1],(unsigned long long)pv[k][i+1]); shown++; } } }
   printf("k=%d: n from 2 to %d, fails=%ld\n",k,nt[k]+1,fails); }
}
