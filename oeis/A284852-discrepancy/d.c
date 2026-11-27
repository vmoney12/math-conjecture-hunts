// A284852: positions of 0 in fixed point of 0->01, 1->0100. Kimberling: -2 < n r - a(n) < 2, r=(3+sqrt3)/3.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int argc,char**argv){ long MAXL=atol(argv[1]); unsigned char*a=malloc(MAXL+8),*b=malloc(MAXL+8); long la=1; a[0]=0;
 while(1){ long lb=0; for(long i=0;i<la && lb<MAXL;i++){ if(a[i]==0){b[lb++]=0; if(lb<MAXL)b[lb++]=1;} else { b[lb++]=0; if(lb<MAXL)b[lb++]=1; if(lb<MAXL)b[lb++]=0; if(lb<MAXL)b[lb++]=0; } }
   unsigned char*t=a;a=b;b=t; if(lb==la)break; la=lb; if(la>=MAXL)break; }
 // first terms check
 long n=0; long double r=(3.0L+sqrtl(3.0L))/3.0L, mx=-1e9, mn=1e9; long amx=0,amn=0;
 for(long i=0;i<la;i++) if(a[i]==0){ n++; long pos=i+1; if(n<=12)printf("%ld,",pos); long double d=n*r-pos; if(d>mx){mx=d;amx=n;} if(d<mn){mn=d;amn=n;} }
 printf("\nlength %ld zeros %ld  max %.12Lf at n=%ld  min %.12Lf at n=%ld\n",la,n,mx,amx,mn,amn); }
