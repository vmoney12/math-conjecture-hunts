// Extend connected (claw[,net])-free graphs on n vertices by one vertex; print g6 of children.
// usage: ext NETFLAG < parents.g6  (NETFLAG=1: also forbid induced net)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned int U;
static int n; static U adj[32];
static int netflag;
static int readg6(char *s){ int i,j,k=0,x=0,b=0; n=s[0]-63; for(i=0;i<n;i++)adj[i]=0;
  char *p=s+1; int bit=6;
  for(j=1;j<n;j++)for(i=0;i<j;i++){ if(bit==6){x=(*p++)-63;bit=0;} if(x&(32>>bit)){adj[i]|=1u<<j;adj[j]|=1u<<i;} bit++; }
  return n; }
static void writeg6(int m, U *a){ char buf[64]; int p=0; buf[p++]=m+63; int x=0,bit=0,i,j;
  for(j=1;j<m;j++)for(i=0;i<j;i++){ x<<=1; if(a[j]>>i&1)x|=1; bit++; if(bit==6){buf[p++]=x+63;x=0;bit=0;} }
  if(bit){ x<<=(6-bit); buf[p++]=x+63;} buf[p++]='\n'; buf[p]=0; fputs(buf,stdout); }
// does new vertex v with neighbourhood S create a claw?
static int clawv(U S){
  // v centre: 3 pairwise nonadjacent in S
  U t=S; while(t){ int a=__builtin_ctz(t); t&=t-1; U r=t&~adj[a]; while(r){int b=__builtin_ctz(r); r&=r-1; if(r&~adj[b]) return 1;} }
  // v leaf: centre c in S, two nbrs a,b of c not in S, a !~ b
  t=S; while(t){ int c=__builtin_ctz(t); t&=t-1; U r=adj[c]&~S; while(r){int a=__builtin_ctz(r); r&=r-1; if(r&~adj[a]) return 1;} }
  return 0; }
static int netv(U S){
  U all=(1u<<n)-1; U t,r,q,w,z;
  // v pendant at c1 in S; triangle c1 c2 c3, c2,c3 not in S
  t=S; while(t){ int c1=__builtin_ctz(t); t&=t-1; r=adj[c1]&~S; while(r){ int c2=__builtin_ctz(r); r&=r-1; q=r&adj[c2];
      while(q){ int c3=__builtin_ctz(q); q&=q-1;
        U bad1=adj[c1]|(1u<<c1)|S;
        w=adj[c2]&~(bad1|adj[c3]|(1u<<c3));
        while(w){ int s2=__builtin_ctz(w); w&=w-1;
          z=adj[c3]&~(bad1|adj[c2]|(1u<<c2)|adj[s2]|(1u<<s2));
          if(z) return 1; } } } }
  // v triangle vertex c1: c2,c3 in S adjacent; s1 in S\N[c2]\N[c3]; s2 in N(c2)\S\N[c3]\N[s1]; s3 in N(c3)\S\N[c2]\N[s1]\N[s2]
  t=S; while(t){ int c2=__builtin_ctz(t); t&=t-1; q=t&adj[c2]; while(q){ int c3=__builtin_ctz(q); q&=q-1;
      U n2=adj[c2]|(1u<<c2), n3=adj[c3]|(1u<<c3);
      U s1s=S&~n2&~n3; while(s1s){ int s1=__builtin_ctz(s1s); s1s&=s1s-1; U ns1=adj[s1]|(1u<<s1);
        w=adj[c2]&~S&~n3&~ns1; while(w){ int s2=__builtin_ctz(w); w&=w-1; U ns2=adj[s2]|(1u<<s2);
          z=adj[c3]&~S&~n2&~ns1&~ns2; if(z) return 1; } } } }
  (void)all; return 0; }
static int connected_without(int m, U *a, int x){ U all=((1u<<m)-1)&~(1u<<x); if(!all) return 1; U seen=all&(-all), fr=seen;
  while(fr){ int u=__builtin_ctz(fr); fr&=fr-1; U nw=a[u]&all&~seen; seen|=nw; fr|=nw; } return seen==all; }
// accept child only if new vertex m-1 has minimum degree among non-cut vertices
static int canon_ok(int m, U *a){ int dv=__builtin_popcount(a[m-1]); for(int u=0;u<m-1;u++){ int du=__builtin_popcount(a[u]); if(du<dv && connected_without(m,a,u)) return 0; } return 1; }
int main(int argc,char**argv){ netflag=argc>1?atoi(argv[1]):1; char line[256];
  while(fgets(line,256,stdin)){ line[strcspn(line,"\r\n")]=0; if(!line[0])continue; readg6(line);
    U full=(1u<<n); U a[32];
    for(U S=1;S<full;S++){ if(clawv(S))continue; if(netflag&&netv(S))continue;
      int i; for(i=0;i<n;i++) a[i]=adj[i]|((S>>i&1)?(1u<<n):0); a[n]=S; if(canon_ok(n+1,a)) writeg6(n+1,a); } }
  return 0; }
