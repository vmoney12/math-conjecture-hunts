// A073023: a(n) = #{1 <= x <= n : n^x = 1 (mod x)}.  Cloitre: for n > 100, sum_{k<=n} a(k) > n^(3/2).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
static uint64_t pm(uint64_t b, uint64_t e, uint64_t m){ uint64_t r=1%m; b%=m; while(e){ if(e&1) r=r*b%m; b=b*b%m; e>>=1;} return r; }
static uint64_t g(uint64_t a, uint64_t b){ while(b){uint64_t t=a%b;a=b;b=t;} return a; }
int main(int argc,char**argv){
  uint64_t N=strtoull(argv[1],0,10); uint64_t S=0, first=0;
  for(uint64_t n=1;n<=N;n++){ uint64_t c=1;  // x = 1
    for(uint64_t x=2;x<=n;x++){ if(g(n,x)!=1) continue; if(pm(n,x,x)==1) c++; }
    S+=c;
    if(n<=20) printf("%llu ",(unsigned long long)c);
    if(n==20) printf("\n");
    double b=pow((double)n,1.5);
    if(n>100 && (double)S<=b){ first=n; printf("FIRST n>100 with S(n) <= n^1.5: n=%llu S=%llu n^1.5=%.1f\n",(unsigned long long)n,(unsigned long long)S,b); fflush(stdout); }
    if(n%2000==0){ printf("n=%llu S=%llu ratio S/n^1.5=%.4f\n",(unsigned long long)n,(unsigned long long)S,(double)S/b); fflush(stdout); }
  }
}
