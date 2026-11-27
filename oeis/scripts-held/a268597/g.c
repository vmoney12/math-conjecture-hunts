// A268597: smallest x with (x-1) mod phi(x) = n; conjecture a(n) > 0 for all n.
// Witnesses (each checked in check.py): n = 0: x = 1.  n + 1 = 2^b (b >= 1): x = 2^(b+1).
// n + 1 = 2^b p^j (b >= 1, p odd prime): x = 2^b p^(j+1).   n even, n + 1 = p prime: x = p^2.
// n even, n + 2 = p + q (p < q odd primes, (p-2)(q-2) > 1): x = p q.
// n odd, n + 1 = 2^b m (b >= 1, m odd), m + 1 = p + q with 5 <= p < q: x = 2^b p q.
// This program checks, for every n <= N, that one witness applies; prints any n with none.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static uint8_t *bits; static long LIM;
static inline int isp(long v){ if(v<2) return 0; if(v==2) return 1; if(!(v&1)) return 0; return !(bits[v>>4]>>((v>>1)&7)&1); }
static long ppow_odd(long m){ // is m an odd prime power? return the prime or 0
  if(m<3) return 0; long p=0; for(long d=3; d*d<=m; d+=2) if(m%d==0){ p=d; break; } if(!p) return m;
  while(m%p==0) m/=p; return m==1?p:0; }
int main(int argc,char**argv){ long N=atol(argv[1]); LIM=N+3;
  bits=calloc(LIM/16+2,1); // bit set = odd composite
  for(long i=3;i*i<=LIM;i+=2) if(!(bits[i>>4]>>((i>>1)&7)&1)) for(long j=i*i;j<=LIM;j+=2*i) bits[j>>4]|=(uint8_t)(1u<<((j>>1)&7));
  long bad=0, maxp=0;
  for(long n=0;n<=N;n++){ int ok=0;
    if(n==0) ok=1;
    else if(n%2==0){ if(isp(n+1)) ok=1; else { long E=n+2; for(long p=3;2*p<E;p+=2) if(isp(p)&&isp(E-p)&&(p-2)*(E-p-2)>1){ ok=1; if(p>maxp) maxp=p; break; } } }
    else { long m=n+1; while(!(m&1)) m>>=1;
      if(m==1) ok=1;
      else if(isp(m)) ok=1;
      else { long E=m+1; for(long p=5;2*p<E;p+=2) if(isp(p)&&isp(E-p)){ ok=1; break; }
             if(!ok && ppow_odd(m)) ok=1; } }
    if(!ok){ bad++; printf("NO WITNESS n=%ld\n",n); fflush(stdout); } }
  printf("DONE N=%ld no-witness=%ld (max smallest p, even case: %ld)\n",N,bad,maxp);
}
