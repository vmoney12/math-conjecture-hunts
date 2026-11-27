// A058077: a(n)=C(p(n+1),p(n)). Masad: if a(n+1) has the same number of digits as a(n) and a(n+1)>a(n) (n>1) then gaps equal.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <primesieve.h>
typedef unsigned long long u64;
static long double L10(u64 q,u64 g){ long double s=0; for(u64 i=0;i<g;i++) s+=log10l((long double)(q-i)/(long double)(i+1)); return s; }
int main(int c,char**v){ u64 P=strtoull(v[1],0,10);
  primesieve_iterator it; primesieve_init(&it);
  u64 p0=primesieve_next_prime(&it), p1=primesieve_next_prime(&it), p2;
  u64 n=1; long double Lprev=L10(p1,p1-p0); u64 viol=0, amb=0, hyp=0;
  while((p2=primesieve_next_prime(&it))<=P){
    long double L=L10(p2,p2-p1); // a(n+1)
    long double fl=floorl(Lprev), fl2=floorl(L);
    int ambig = (fabsl(L-Lprev)<1e-9) || (fabsl(Lprev-roundl(Lprev))<1e-9) || (fabsl(L-roundl(L))<1e-9);
    if(ambig){ amb++; if(amb<=20) printf("AMBIG n=%llu p=%llu,%llu,%llu\n",n,p0,p1,p2); }
    if(n>1 && fl==fl2 && L>Lprev){ hyp++; if(p2-p1!=p1-p0){ viol++; if(viol<=30) printf("VIOLATION n=%llu primes %llu %llu %llu gaps %llu %llu\n",n,p0,p1,p2,p1-p0,p2-p1);} }
    p0=p1; p1=p2; Lprev=L; n++;
  }
  printf("DONE up to p(n+2)<=%llu: n checked=%llu hypothesis holds %llu times, violations=%llu, ambiguous=%llu\n",P,n-1,hyp,viol,amb);
  primesieve_free_iterator(&it); }
