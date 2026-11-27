#include <bits/stdc++.h>
using namespace std;
int n; unsigned nb[32]; int best;
void rec(unsigned P,int sz){ if(sz+__builtin_popcount(P)<=best) return; if(!P){best=sz;return;}
  int v=-1,dv=99; for(unsigned t=P;t;t&=t-1){int u=__builtin_ctz(t); int d=__builtin_popcount(nb[u]&P); if(d<dv){dv=d;v=u;}}
  unsigned Nv=nb[v]&P; if(dv==0){ rec(P&~(1u<<v),sz+1); return; }
  rec(P&~(1u<<v)&~Nv,sz+1); for(unsigned t=Nv;t;t&=t-1){int u=__builtin_ctz(t); rec(P&~(1u<<v)&~Nv&~(1u<<u)&~nb[u],sz+2);} if(dv>=2) rec(P&~(1u<<v),sz); }
int main(){ string line; long bad=0,c=0; while(getline(cin,line)){ const char*s=line.c_str(); n=s[0]-63; int bit=0,pos=1; for(int i=0;i<n;i++)nb[i]=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){int v=s[pos]-63;int b=(v>>(5-bit))&1;if(++bit==6){bit=0;pos++;} if(b){nb[i]|=1u<<j;nb[j]|=1u<<i;}}
  best=0; rec((1u<<n)-1,0); int bf=0; for(unsigned S=0;S<(1u<<n);S++){ bool ok=true; for(unsigned t=S;t&&ok;t&=t-1){int u=__builtin_ctz(t); if(__builtin_popcount(nb[u]&S)>1) ok=false;} if(ok) bf=max(bf,__builtin_popcount(S)); }
  c++; if(bf!=best) bad++; } printf("checked %ld mismatches %ld\n",c,bad); }
