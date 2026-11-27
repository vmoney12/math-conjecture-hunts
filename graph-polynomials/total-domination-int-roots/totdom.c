/* Total domination polynomial D_t(G,x) for graph6 input (n<=20): d_k = #k-sets S with N(S)=V (open nbhds).
   Flags: NONUNIMODAL, INTROOT r (integer root not in {-3,-2,-1,0}). Counts non-LC. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef __int128 i128;
static uint32_t cov[1<<20];
int main(int argc,char**argv){
  char line[512]; long long tot=0,nonuni=0,nonlc=0,introot=0,skipped=0;
  int printall = argc>1 && !strcmp(argv[1],"all");
  while(fgets(line,sizeof line,stdin)){
    int n=line[0]-63; if(n<1||n>20) continue;
    uint32_t adj[20]={0}; int bit=0; const char*p=line+1;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){int b=((p[bit/6]-63)>>(5-bit%6))&1;bit++;if(b){adj[i]|=1u<<j;adj[j]|=1u<<i;}}
    int iso=0; for(int v=0;v<n;v++) if(!adj[v]) iso=1;
    if(iso){skipped++; continue;}
    tot++;
    long long d[21]={0}; uint32_t full=(1u<<n)-1; cov[0]=0;
    for(uint32_t S=1;S<=full;S++){ cov[S]=cov[S&(S-1)]|adj[__builtin_ctz(S)]; if(cov[S]==full) d[__builtin_popcount(S)]++; }
    int lo=0; while(lo<=n && d[lo]==0) lo++;
    int peak=lo; while(peak<n && d[peak+1]>=d[peak]) peak++;
    int bad=0; for(int k=peak;k<n;k++) if(d[k+1]>d[k]) bad=1;
    int lcbad=0; for(int k=lo+1;k<n;k++) if((i128)d[k]*d[k]<(i128)d[k-1]*d[k+1]) lcbad=1;
    /* internal zeros? */
    int hi=n; while(hi>lo && d[hi]==0) hi--; for(int k=lo;k<=hi;k++) if(d[k]==0) bad=1;
    if(lcbad) nonlc++;
    /* integer roots r<=-4: r must divide d[lo]; Cauchy bound 1+max d_k/d_hi */
    long long bound=1; for(int k=lo;k<hi;k++){ long long q=d[k]/d[hi]+2; if(q>bound) bound=q; }
    int rootfound=0; long long rr=0;
    for(long long r=4;r<=bound;r++){ if(d[lo]%r) continue; i128 v=0; for(int k=hi;k>=lo;k--) v=v*(-r)+d[k]; if(v==0){rootfound=1; rr=-r; break;} }
    if(bad||rootfound||printall){
      if(bad) nonuni++; if(rootfound) introot++;
      line[strcspn(line,"\n")]=0;
      printf("%s%s%s%lld |",line,bad?" NONUNIMODAL":"",rootfound?" INTROOT ":" ",rr);
      for(int k=0;k<=n;k++) printf(" %lld",d[k]); printf("\n");
    }
  }
  fprintf(stderr,"graphs=%lld (skipped with isolated vertex %lld) nonunimodal=%lld nonLC=%lld introot=%lld\n",tot,skipped,nonuni,nonlc,introot);
  return 0;
}
