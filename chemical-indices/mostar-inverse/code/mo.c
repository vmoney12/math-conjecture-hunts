// Mostar index Mo(G)=sum_{uv in E}|n_u-n_v| = sum_{uv in E}|Tr(u)-Tr(v)|, computed both ways for checking.
// Input graph6 on stdin. Usage: ./mo L   prints every graph with odd Mo <= L as "Mo g6 maxdeg mindeg tri";
// at the end prints a histogram of Mo values 0..63 (count of graphs) and the number of graphs read.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MX 64
int n; uint64_t A[MX]; int D[MX][MX];
int main(int argc,char**argv){ int L=atoi(argv[1]); char line[8192]; long hist[64]={0}; long tot=0, oddcnt=0, mism=0;
 while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; char*s=line; n=s[0]-63; memset(A,0,sizeof A);
  int k=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++){ int byte=1+k/6,bit=5-k%6; if(((s[byte]-63)>>bit)&1){A[i]|=1ULL<<j;A[j]|=1ULL<<i;} k++; }
  tot++; long Tr[MX]; int ok=1;
  for(int v=0;v<n;v++){ uint64_t seen=1ULL<<v, fr=seen; int d=0; long t=0; for(int i=0;i<n;i++)D[v][i]=-1; D[v][v]=0;
   while(fr){ uint64_t nx=0; for(uint64_t f=fr;f;f&=f-1){int x=__builtin_ctzll(f); nx|=A[x];} nx&=~seen; d++; for(uint64_t f=nx;f;f&=f-1){int x=__builtin_ctzll(f);D[v][x]=d;} t+=(long)d*__builtin_popcountll(nx); seen|=nx; fr=nx; }
   if(__builtin_popcountll(seen)!=n){ok=0;break;} Tr[v]=t; }
  if(!ok) continue;
  long mo=0, mo2=0; int maxd=0,mind=99,tri=0;
  for(int u=0;u<n;u++){ int dg=__builtin_popcountll(A[u]); if(dg>maxd)maxd=dg; if(dg<mind)mind=dg;
   for(uint64_t f=A[u]&~((2ULL<<u)-1);f;f&=f-1){ int v=__builtin_ctzll(f); long x=Tr[u]-Tr[v]; mo+= x<0?-x:x;
    int nu=0,nv=0; for(int w=0;w<n;w++){ if(D[u][w]<D[v][w])nu++; else if(D[v][w]<D[u][w])nv++; } mo2+= nu>nv?nu-nv:nv-nu;
    if(A[u]&A[v]) tri=1; } }
  if(mo!=mo2) mism++;
  if(mo<64) hist[mo]++;
  if((mo&1) && mo<=L){ oddcnt++; printf("MO %ld %s maxdeg %d mindeg %d tri %d\n",mo,line,maxd,mind,tri); }
 }
 printf("TOTAL %ld graphs, odd<=L %ld, mismatches %ld\nHIST",tot,oddcnt,mism); for(int i=0;i<64;i++) if(hist[i]) printf(" %d:%ld",i,hist[i]); printf("\n");
}
