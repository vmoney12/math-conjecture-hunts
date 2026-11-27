// Dankelmann (MATCH 96 (2026) 731-751) question: is D(G) <= D(P_n^3) (sorted distance lists, elementwise) for every
// maximal planar G of order n? Equivalent: for every t, #pairs at distance >= t in G <= same count in P_n^3.
// Input graph6. Prints a line for each G where some t violates it, and a summary with Harary and hyper-Wiener checks.
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#define MX 64
int main(){ char line[512]; long tot=0,viol=0,eqseq=0,harV=0,wwV=0; int n=0; long P[MX+1]; double HP=0, WWP=0; int pn=-1;
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; if(!line[0])continue; n=line[0]-63;
    uint64_t A[MX]; memset(A,0,sizeof A); int k=0;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){ int byte=1+k/6,bit=5-k%6; if(((line[byte]-63)>>bit)&1){A[i]|=1ULL<<j;A[j]|=1ULL<<i;} k++; }
    if(pn!=n){ pn=n; memset(P,0,sizeof P); HP=0; WWP=0; long c[MX+1]={0};
      for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){ int d=(j-i+2)/3; c[d]++; HP+=1.0/d; WWP+=(d+(double)d*d)/2; }
      for(int t=MX;t>=1;t--) P[t]=(t<MX?P[t+1]:0)+c[t]; }
    long c[MX+1]={0}; double H=0,WW=0;
    for(int v=0;v<n;v++){ uint64_t seen=1ULL<<v, fr=seen; int d=0;
      while(fr){ uint64_t nx=0; for(uint64_t f=fr;f;f&=f-1) nx|=A[__builtin_ctzll(f)]; nx&=~seen; d++; int cnt=__builtin_popcountll(nx);
        if(v<n) c[d]+=cnt; seen|=nx; fr=nx; } }
    for(int d=1;d<=MX;d++){ c[d]/=2; if(c[d]){ H+=c[d]*(1.0/d); WW+=c[d]*(d+(double)d*d)/2; } }
    long G[MX+2]; G[MX+1]=0; for(int t=MX;t>=1;t--) G[t]=G[t+1]+c[t];
    tot++; int bad=0, same=1; for(int t=1;t<=MX;t++){ if(G[t]>P[t]) bad=1; if(G[t]!=P[t]) same=0; }
    if(same) eqseq++;
    if(bad){ viol++; printf("VIOL n=%d %s  G:",n,line); for(int t=2;t<=MX&&(G[t]||P[t]);t++) printf(" >=%d:%ld/%ld",t,G[t],P[t]); printf("\n"); }
    if(H < HP-1e-9) harV++; if(WW > WWP+1e-9) wwV++;
  }
  printf("n=%d graphs=%ld violating=%ld same_sequence_as_P^3=%ld Harary_below_P3=%ld hyperWiener_above_P3=%ld\n",n,tot,viol,eqseq,harV,wwV);
}
