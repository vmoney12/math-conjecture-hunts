// Monte Carlo for Lvov-Van Werde Conj 3.1 local factors: X random symmetric 0/1 with diagonal, zeta random 0/1,
// W = [zeta, X zeta, ..., X^{n-1} zeta]. Estimate P(p^2 does not divide det W) for given p; also P(p does not divide det W).
#include <bits/stdc++.h>
using namespace std;
int main(int argc,char**argv){ int n=atoi(argv[1]); int p=atoi(argv[2]); long S=atol(argv[3]); unsigned seed=atoi(argv[4]); int loops=argc>5?atoi(argv[5]):1;
 mt19937_64 rng(seed); long M=(long)p*p; long c0=0,c1=0; // c0: v=0, c1: v=1
 vector<vector<long>> X(n,vector<long>(n)), W(n,vector<long>(n));
 for(long s=0;s<S;s++){
  for(int i=0;i<n;i++) for(int j=i;j<n;j++){ long b=rng()&1; if(i==j&&!loops) b=0; X[i][j]=X[j][i]=b; }
  vector<long> w(n); for(int i=0;i<n;i++) w[i]=rng()&1;
  for(int k=0;k<n;k++){ for(int i=0;i<n;i++) W[i][k]=w[i]; vector<long> u(n,0); for(int i=0;i<n;i++){ long t=0; for(int j=0;j<n;j++) if(X[i][j]) t+=w[j]; u[i]=t%M; } w=u; }
  // full pivot elimination mod p^2
  vector<int> rows(n),cols(n); iota(rows.begin(),rows.end(),0); iota(cols.begin(),cols.end(),0);
  int r=n; int v=0;
  auto A=W;
  while(r>0){ int pi=-1,pj=-1; for(int a=0;a<r&&pi<0;a++) for(int b=0;b<r;b++) if(A[rows[a]][cols[b]]%p!=0){pi=a;pj=b;break;}
    if(pi<0){ if(r>=2) v=2; else { v = (A[rows[0]][cols[0]]%M!=0)?1:2; } break; }
    swap(rows[pi],rows[r-1]); swap(cols[pj],cols[r-1]); int R=rows[r-1],C=cols[r-1]; long piv=A[R][C]%M;
    // inverse of piv mod M
    long inv=1, base=piv, e= (p==2? M/2-1 : (M/p)*(p-1)-1); // phi(M)-1
    while(e){ if(e&1) inv=inv*base%M; base=base*base%M; e>>=1; }
    for(int a=0;a<r-1;a++){ int Ra=rows[a]; long f=A[Ra][C]%M*inv%M; if(!f) continue; for(int b=0;b<r-1;b++){ int Cb=cols[b]; A[Ra][Cb]=((A[Ra][Cb]-f*A[R][Cb])%M+M)%M; } }
    r--; }
  if(v==0) c0++; else if(v==1) c1++;
 }
 double P0=double(c0)/S, P1=double(c0+c1)/S, se=sqrt(P1*(1-P1)/S);
 double cp=(1-pow(p,-2)-pow(p,-3)+pow(p,-4)); for(int k=1;k<40;k++) cp*=1-pow(p,-2.0*k);
 printf("n=%d p=%d loops=%d S=%ld P(p!|det)=%.5f P(p^2!|det)=%.5f +-%.5f conj_c_p=%.5f\n",n,p,loops,S,P0,P1,se,cp); fflush(stdout);
}
