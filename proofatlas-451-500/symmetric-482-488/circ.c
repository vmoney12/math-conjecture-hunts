// Emit connected circulant graphs C_n(S), one per multiplier class, n in [lo,hi], as graph6. S subset of {1..n/2}.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int gcd(int a,int b){ while(b){int t=a%b;a=b;b=t;} return a; }
int main(int argc,char**argv){ int lo=atoi(argv[1]), hi=atoi(argv[2]); int mindeg=argc>3?atoi(argv[3]):0;
  for(int n=lo;n<=hi;n++){ int h=n/2; int units[64],nu=0; for(int u=2;u<=h;u++) if(gcd(u,n)==1) units[nu++]=u;
    long cnt=0;
    for(uint64_t m=1;m<(1ull<<h);m++){ // bit i-1 <-> element i
      int g=n, deg=0; for(int i=1;i<=h;i++) if(m>>(i-1)&1){ g=gcd(g,i); deg+= (2*i==n)?1:2; }
      if(g!=1) continue; if(deg<mindeg) continue;
      int canon=1; for(int k=0;k<nu&&canon;k++){ uint64_t mm=0; int u=units[k]; for(int i=1;i<=h;i++) if(m>>(i-1)&1){ int x=(u*i)%n; if(x>h) x=n-x; mm|=1ull<<(x-1);} if(mm<m) canon=0; }
      if(!canon) continue; cnt++;
      // graph6
      putchar(n+63); int bit=5, cur=0; 
      for(int j=1;j<n;j++) for(int i=0;i<j;i++){ int d=j-i; if(d>h) d=n-d; int e=(m>>(d-1))&1; cur|=e<<bit; bit--; if(bit<0){ putchar(cur+63); cur=0; bit=5; } }
      if(bit!=5) putchar(cur+63); putchar('\n');
    }
    fprintf(stderr,"n=%d circulants %ld\n",n,cnt);
  }
  return 0; }
