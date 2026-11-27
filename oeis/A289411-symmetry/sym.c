// A289411: a(n) = sum_{j<=n} sign(ds(5j) - ds(j)). Check a(m-i) = a(m+i), m = 10^k/2 - 1, i = 0..m, by direct prefix sums.
#include <stdio.h>
#include <stdlib.h>
static int ds(unsigned long long x){ int s=0; while(x){ s+=x%10; x/=10; } return s; }
int main(int argc,char**argv){ int K=atoi(argv[1]);
  for(int k=1;k<=K;k++){ long long N=1; for(int t=0;t<k;t++) N*=10; long long m=N/2-1;
    int *a=malloc(sizeof(int)*(N)); long long acc=0;
    for(long long j=0;j<N;j++){ int d=ds(5ULL*j)-ds(j); acc+= (d>0)-(d<0); a[j]=(int)acc; }
    long long bad=0; for(long long i=0;i<=m;i++) if(a[m-i]!=a[m+i]){ if(bad<5) printf("k=%d FAIL i=%lld\n",k,i); bad++; }
    printf("k=%d m=%lld a(m)=%d a(N-1)=%d fails=%lld\n",k,m,a[m],a[N-1],bad); free(a); }
}
