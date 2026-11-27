// Reed's conjecture check: chi(G) <= ceil((Delta+1+omega)/2) for graph6 input.
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#define MAXV 32
int n; uint32_t A[MAXV];
int parse(const char*s){ int nn=s[0]-63; int bit=5; const char*p=s+1; memset(A,0,sizeof A);
  for(int j=1;j<nn;j++) for(int i=0;i<j;i++){ if(bit<0){p++;bit=5;} if(((*p-63)>>bit)&1){A[i]|=1u<<j;A[j]|=1u<<i;} bit--; } return nn; }
int omega_best;
void bk(uint32_t R,int rs,uint32_t P,uint32_t X){ if(!P&&!X){ if(rs>omega_best) omega_best=rs; return; }
  if(rs+__builtin_popcount(P)<=omega_best) return;
  uint32_t PX=P|X; int u=__builtin_ctz(PX); uint32_t cand=P&~A[u];
  while(cand){ int v=__builtin_ctz(cand); cand&=cand-1; bk(R|1u<<v,rs+1,P&A[v],X&A[v]); P&=~(1u<<v); X|=1u<<v; } }
int col[MAXV];
int kcol(int v,int k){ if(v==n) return 1; uint32_t used=0; for(int u=0;u<v;u++) if(A[v]>>u&1) used|=1u<<col[u];
  for(int c=0;c<k;c++) if(!(used>>c&1)){ col[v]=c; if(kcol(v+1,k)) return 1; } return 0; }
int main(){ char line[1024]; long cnt=0, exact=0, viol=0;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\r\n")]=0; if(!line[0]) continue; n=parse(line); cnt++;
    int D=0; for(int i=0;i<n;i++){ int d=__builtin_popcount(A[i]); if(d>D) D=d; }
    omega_best=0; bk(0,0,(n==32?0xffffffffu:((1u<<n)-1)),0); int w=omega_best;
    int bound=(D+1+w+1)/2;
    // greedy upper bound (largest-first order is not needed: just natural order)
    int g=0; for(int v=0;v<n;v++){ uint32_t used=0; for(int u=0;u<v;u++) if(A[v]>>u&1) used|=1u<<col[u]; int c=0; while(used>>c&1) c++; col[v]=c; if(c+1>g) g=c+1; }
    if(g<=bound) continue;
    exact++;
    if(!kcol(0,bound)){ viol++; printf("VIOLATION %s D=%d w=%d bound=%d\n",line,D,w,bound); fflush(stdout); }
  }
  fprintf(stderr,"graphs %ld, needed exact coloring %ld, violations %ld\n",cnt,exact,viol); return 0; }
