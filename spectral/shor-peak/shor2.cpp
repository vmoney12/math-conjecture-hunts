// Shor's conjecture (Collins 1985; Hogben-Reinhart survey Conj 2.10; Wagner 2021 Conj 2.7):
// for every tree T on n vertices the peak of d_k = |delta_k|/2^(n-k-2), k = 0..n-2,
// (delta_k = coeff of x^k in det(D - xI)) lies in [floor(n/2), ceil((1-1/sqrt5) n)].
// Reads graph6 trees. long double eigenvalues, then expand the product.
#include <Eigen/Dense>
#include <cstdio>
#include <string>
#include <iostream>
#include <cmath>
#include <map>
using namespace std; typedef unsigned long long u64; typedef long double ld;
int n; u64 adj[64];
void parse(const string& s){ n=s[0]-63; for(int i=0;i<n;i++)adj[i]=0; int bit=0; size_t p=1;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){ int c=s[p+bit/6]-63; int b=(c>>(5-bit%6))&1; if(b){adj[i]|=1ULL<<j;adj[j]|=1ULL<<i;} bit++; } }
int main(){ string line; long long cnt=0; map<int,long long> hist; ld minmargin=1e9; string mmline; ld rlow=-1, rhigh=-1; string rlowl, rhighl; int d[64][64];
  typedef Eigen::Matrix<ld,Eigen::Dynamic,Eigen::Dynamic> M; M A; Eigen::SelfAdjointEigenSolver<M> es; int lo=0,hi=0;
  while(getline(cin,line)){ if(line.empty())continue; parse(line); if(cnt==0){ A.resize(n,n); lo=n/2; hi=(int)ceill((1.0L-1.0L/sqrtl(5.0L))*n);} cnt++;
    for(int s=0;s<n;s++){ u64 seen=1ULL<<s, fr=seen; int lev=0; d[s][s]=0;
      while(fr){ lev++; u64 nx=0; u64 f=fr; while(f){int v=__builtin_ctzll(f); f&=f-1; nx|=adj[v];} nx&=~seen; seen|=nx; fr=nx; u64 g=nx; while(g){int v=__builtin_ctzll(g); g&=g-1; d[s][v]=lev;} } }
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)A(i,j)=d[i][j];
    es.compute(A,Eigen::EigenvaluesOnly); ld c[66]; for(int k=0;k<=n;k++)c[k]=0; c[0]=1; // c = prod (x - lam), c[k] coeff of x^k after loop
    int deg=0; for(int i=0;i<n;i++){ ld lam=es.eigenvalues()[i]; for(int k=deg+1;k>=0;k--){ ld v=(k>0?c[k-1]:0) - lam*c[k]; c[k]=v; } deg++; }
    // after loop c[k] holds coefficient of x^k
    int p=0; ld best=-1, second=-1; for(int k=0;k<=n-2;k++){ ld dk=fabsl(c[k])/powl(2.0L,n-k-2); if(dk>best){second=best;best=dk;p=k;} else if(dk>second) second=dk; }
    { ld dl=fabsl(c[lo-1])/powl(2.0L,n-(lo-1)-2); ld r=dl/best; if(r>rlow){rlow=r; rlowl=line;} if(hi+1<=n-2){ ld dh=fabsl(c[hi+1])/powl(2.0L,n-(hi+1)-2); ld r2=dh/best; if(r2>rhigh){rhigh=r2; rhighl=line;} } }
    hist[p]++; ld margin=(best-second)/best; if(margin<minmargin){minmargin=margin; mmline=line;}
    if(p<lo||p>hi) printf("OUT p=%d %s\n",p,line.c_str());
  }
  printf("n=%d trees=%lld range=[%d,%d] minmargin=%.3Le (%s)\nhist:",n,cnt,lo,hi,minmargin,mmline.c_str()); for(auto&h:hist)printf(" %d:%lld",h.first,h.second); printf("\n"); printf("RLOW %.9Lf %s\nRHIGH %.9Lf %s\n",rlow,rlowl.c_str(),rhigh,rhighl.c_str());
}
