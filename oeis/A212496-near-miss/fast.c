// Fast b(x) = sum_{k<=x} (-1)^(k-Omega(k))/k = -(T(x)+T(x/2)),  T(y)=sum_{k<=y} lambda(k)/k = sum_d Mw(y/d^2)/d^2,
// Mw(y)=sum_{m<=y} mu(m)/m, from sum_{k<=y} Mw(y/k)/k = 1 (y>=1). O(x^(2/3)) time.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef long double ld; typedef unsigned long long u64;
static u64 X, U; static double *ms; static ld *ML; static u64 NL; static ld *Hs; static u64 HN;
static ld H(u64 n){ if(n<=HN) return Hs[n]; ld x=(ld)n, x2=1/(x*x); return logl(x)+0.57721566490153286060651209L+1/(2*x)-x2/12+x2*x2/120-x2*x2*x2/252; }
static ld Hd(u64 a,u64 b){ // sum_{j=a}^{b} 1/j, a>=1
  if(b<=HN) return Hs[b]-Hs[a-1];
  if(a-1<=HN) return H(b)-Hs[a-1];
  ld A=(ld)(a-1), B=(ld)b; ld l=log1pl((B-A)/A);
  ld cA=1/(2*A)-1/(12*A*A)+1/(120*A*A*A*A), cB=1/(2*B)-1/(12*B*B)+1/(120*B*B*B*B);
  return l + cB - cA;
}
static ld Mw(u64 v,u64 idx){ // value at v=floor(X/idx)
  if(v<=U) return (ld)ms[v]; return ML[idx]; }
int main(int argc,char**argv){ X=strtoull(argv[1],0,10); U=(u64)(pow((double)X,2.0/3.0)*1.0); if(U<1000) U=1000; if(U>X) U=X;
  HN=10000000; Hs=malloc((HN+1)*sizeof(ld)); Hs[0]=0; for(u64 i=1;i<=HN;i++) Hs[i]=Hs[i-1]+1.0L/i;
  // mu sieve to U
  int8_t *mu=malloc(U+1); char *comp=calloc(U+1,1); unsigned *pr=malloc(sizeof(unsigned)*(U/8+1000)); u64 np=0;
  mu[1]=1; for(u64 i=2;i<=U;i++){ if(!comp[i]){ pr[np++]=i; mu[i]=-1; } for(u64 j=0;j<np && i*pr[j]<=U;j++){ comp[i*pr[j]]=1; if(i%pr[j]==0){ mu[i*pr[j]]=0; break; } mu[i*pr[j]]=-mu[i]; } }
  free(comp); free(pr);
  ms=malloc((U+1)*sizeof(double)); ld acc=0; ms[0]=0; for(u64 i=1;i<=U;i++){ acc+= (ld)mu[i]/(ld)i; ms[i]=(double)acc; } free(mu);
  NL = X/U+2; ML=malloc((NL+1)*sizeof(ld));
  for(u64 n=NL; n>=1; n--){ u64 y=X/n; if(y<=U){ ML[n]=ms[y]; continue; }
    ld s=0; u64 k=2;
    while(k<=y){ u64 v=y/k; u64 k2=y/v; ld f = (v<=U)? (ld)ms[v] : ML[n*k]; s += f*Hd(k,k2); k=k2+1; }
    ML[n]=1-s;
  }
  // T(X) and T(X/2)
  ld T1=0, T2=0;
  for(u64 d=1; d*d<=X; d++){ u64 q=d*d; ld w=1.0L/((ld)q); T1 += w*Mw(X/q,q); if(2*q<=X) T2 += w*Mw(X/(2*q),2*q); }
  ld b=-(T1+T2);
  printf("x=%llu U=%llu b(x)=%.18Le S=%.9Lf T(x)=%.18Le\n",X,U,b,b*sqrtl((ld)X),T1);
}
