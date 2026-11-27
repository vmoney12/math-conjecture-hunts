// A007406 (Eldar-Ordowski): for composite n > 3, gcd(n, num(H2_{n-1})) = 1, H2_N = sum_{k<=N} 1/k^2.
// Reduction: a counterexample exists iff for some prime q >= 5 and M >= 1, q^3 | num(H2_M); every such M descends from
// some M0 < q with q^2 | num(H2_M0). Scan all M0 < q mod q^3 and print those with q^2 | H2_M0 (and flag q^3).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
int main(int argc,char**argv){ uint64_t Q0=strtoull(argv[1],0,10), Q1=strtoull(argv[2],0,10);
  char *c=calloc(Q1+1,1); for(uint64_t i=2;i*i<=Q1;i++) if(!c[i]) for(uint64_t j=i*i;j<=Q1;j+=i) c[j]=1;
  uint64_t nq=0, n2=0;
  for(uint64_t q=(Q0<5?5:Q0); q<Q1; q++){ if(c[q]) continue; nq++;
    uint64_t q2=q*q, m=q2*q; uint64_t A=0,B=1;
    for(uint64_t M=1;M<q;M++){ uint64_t M2=(M*M)%m; A=(uint64_t)(((u128)A*M2 + B)%m); B=(uint64_t)((u128)B*M2%m);
      if(A%q2==0){ n2++; printf("q=%llu M0=%llu q^3:%d\n",(unsigned long long)q,(unsigned long long)M,(int)(A==0)); fflush(stdout);} }
  }
  printf("DONE q in [%llu,%llu): primes %llu, pairs with q^2 | H2_M0: %llu\n",(unsigned long long)Q0,(unsigned long long)Q1,(unsigned long long)nq,(unsigned long long)n2);
}
