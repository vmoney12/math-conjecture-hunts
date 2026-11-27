// Diaz-Julio-Rojo Conj 1 (arXiv 1804.06335): for connected non-transmission-regular G,
// B9 = 2W/(n-1) + sqrt((n-2)/(n-1) (||L||_F^2 - (2W)^2/(n-1))) is smaller than
// B3 = max Tr + sqrt(||D||_F^2 - sum Tr^2/n). Report graphs with B9 >= B3.
#include <cstdio>
#include <string>
#include <iostream>
#include <cmath>
using namespace std; typedef unsigned long long u64;
int n; u64 adj[64];
void parse(const string& s){ n=s[0]-63; for(int i=0;i<n;i++)adj[i]=0; int bit=0; size_t p=1;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){ int c=s[p+bit/6]-63; int b=(c>>(5-bit%6))&1; if(b){adj[i]|=1ULL<<j;adj[j]|=1ULL<<i;} bit++; } }
int main(){ string line; long long cnt=0,ntr=0,bad=0; int d[64][64]; double worst=-1e9; string wl;
  while(getline(cin,line)){ if(line.empty())continue; parse(line); cnt++;
    for(int s=0;s<n;s++){ u64 seen=1ULL<<s, fr=seen; int lev=0; d[s][s]=0;
      while(fr){ lev++; u64 nx=0; u64 f=fr; while(f){int v=__builtin_ctzll(f); f&=f-1; nx|=adj[v];} nx&=~seen; seen|=nx; fr=nx; u64 g=nx; while(g){int v=__builtin_ctzll(g); g&=g-1; d[s][v]=lev;} } }
    long long tr[64], W2=0, sd2=0, st2=0, mx=0, mn=1LL<<60; for(int i=0;i<n;i++){ long long s=0; for(int j=0;j<n;j++){ s+=d[i][j]; sd2+=d[i][j]*d[i][j]; } tr[i]=s; W2+=s; st2+=s*s; mx=max(mx,s); mn=min(mn,s);} 
    if(mx==mn){ ntr++; continue; }
    double L2 = (double)(st2 + sd2);
    double B9 = (double)W2/(n-1) + sqrt((double)(n-2)/(n-1)*(L2 - (double)W2*W2/(n-1)));
    double B3 = (double)mx + sqrt((double)sd2 - (double)st2/n);
    double diff=B9-B3; if(diff>worst){worst=diff; wl=line;}
    if(diff>=-1e-12){ bad++; if(bad<=20) printf("BAD %s B9=%.9f B3=%.9f\n",line.c_str(),B9,B3); }
  }
  printf("n=%d graphs=%lld TR=%lld violations=%lld max(B9-B3)=%.9f at %s\n",n,cnt,ntr,bad,worst,wl.c_str());
}
