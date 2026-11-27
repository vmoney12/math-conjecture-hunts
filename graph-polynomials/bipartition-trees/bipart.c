/* Bipartition polynomial hash for trees (sparse6 on stdin).
   B(T;x,y,z) = sum_W x^{|W|} prod_{u not in W} (1 + y((1+z)^{d_W(u)} - 1)), evaluated mod p=2^61-1 at 2 fixed random points.
   Output: one line per tree: "h1 h2" in hex. */
#include <stdio.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64; typedef unsigned __int128 u128;
static const u64 P=(1ULL<<61)-1;
static inline u64 mulm(u64 a,u64 b){ u128 r=(u128)a*b; u64 lo=(u64)(r&P), hi=(u64)(r>>61); u64 s=lo+hi; if(s>=P) s-=P; return s; }
static inline u64 addm(u64 a,u64 b){ u64 s=a+b; if(s>=P) s-=P; return s; }
#define MAXN 64
static int n, deg[MAXN], adjl[MAXN][MAXN];
static int parse_s6(const char*s){
  if(s[0]!=':') return -1; int i=1; n=s[i++]-63; if(n>62||n<1) return -1;
  int k=0; while((1<<k)<n) k++;
  memset(deg,0,sizeof deg); int v=0,cur=0,bits=0,ne=0;
  for(;;){ if(bits==0){ if(!s[i]||s[i]=='\n') break; cur=s[i++]-63; bits=6; } bits--; int b=(cur>>bits)&1; int x=0,ok=1;
    for(int j=0;j<k;j++){ if(bits==0){ if(!s[i]||s[i]=='\n'){ok=0;break;} cur=s[i++]-63; bits=6; } bits--; x=(x<<1)|((cur>>bits)&1); }
    if(!ok) break; if(b) v++; if(v>=n) break;
    if(x>v) v=x; else { adjl[x][deg[x]++]=v; adjl[v][deg[v]++]=x; ne++; } }
  return ne; }
static u64 X,Y,Z, H[MAXN+2];
static u64 IN[MAXN], O0[MAXN], O1[MAXN];
static void dfs(int v,int par){
  u64 q[MAXN+1]; int dq=0; q[0]=1; u64 pin=X;
  for(int t=0;t<deg[v];t++){ int c=adjl[v][t]; if(c==par) continue; dfs(c,v);
    pin=mulm(pin, addm(IN[c],O1[c]));
    /* q *= (O0[c] + t IN[c]) */
    q[dq+1]=0; for(int j=dq+1;j>=1;j--) q[j]=addm(mulm(q[j],O0[c]), mulm(q[j-1],IN[c])); q[0]=mulm(q[0],O0[c]); dq++; }
  IN[v]=pin; u64 a=0,b=0; for(int k=0;k<=dq;k++){ a=addm(a,mulm(q[k],H[k])); b=addm(b,mulm(q[k],H[k+1])); } O0[v]=a; O1[v]=b; }
static u64 evalB(u64 x,u64 y,u64 z){ X=x;Y=y;Z=z; u64 pw=1, zz=addm(1,z); for(int d=0;d<=MAXN+1;d++){ H[d]=addm(1, mulm(y, addm(pw, P-1))); pw=mulm(pw,zz); }
  dfs(0,-1); return addm(IN[0],O0[0]); }
int main(int argc,char**argv){ char line[4096];
  const u64 pts[2][3]={{0x1d2c3b4a59687712ULL%P,0x0f1e2d3c4b5a6978ULL%P,0x13579bdf2468ace0ULL%P},{0x0a1b2c3d4e5f6071ULL%P,0x1122334455667788ULL%P,0x0123456789abcdefULL%P}};
  int plain = argc>1; /* print value for small test points given in argv: x y z */
  while(fgets(line,sizeof line,stdin)){ int L=strlen(line); while(L&&(line[L-1]=='\n'||line[L-1]=='\r')) line[--L]=0; if(!L) continue;
    if(parse_s6(line)!=n-1){ fprintf(stderr,"bad\n"); continue; }
    if(plain){ unsigned long long x,y,z; sscanf(argv[1],"%llu",&x); sscanf(argv[2],"%llu",&y); sscanf(argv[3],"%llu",&z); printf("%llu\n",(unsigned long long)evalB(x,y,z)); continue; }
    u64 h1=evalB(pts[0][0],pts[0][1],pts[0][2]), h2=evalB(pts[1][0],pts[1][1],pts[1][2]);
    printf("%016llx%016llx\n",(unsigned long long)h1,(unsigned long long)h2); }
  return 0; }
