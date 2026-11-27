// sz2: as sz, plus the minimum of eta over graphs with no u != v having N[u] inside N[v] (Bonamy Lemma 10 case).
// eta(G) = Sz(G) - W(G), Sz = sum_{uv in E} n_u n_v. Input graph6 (2-connected graphs). Usage: ./sz OUTFILE
// Prints a histogram of eta for "unexceptional" graphs (not K_n, K_n^2, K_n^{n-2}), the minimum, and writes graphs with eta <= 2n to OUTFILE as "eta g6".
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MX 32
int n; uint32_t A[MX]; int D[MX][MX];
static int exceptional(int m){ // K_n, or K_{n-1} plus a vertex adjacent to exactly 2 or n-2 of it
 if(m==n*(n-1)/2) return 1;
 for(int v=0;v<n;v++){ int t=__builtin_popcount(A[v]); if(t!=2 && t!=n-2) continue; if(m!=(n-1)*(n-2)/2+t) continue;
  int ok=1; uint32_t all=((1u<<n)-1)&~(1u<<v); for(int u=0;u<n&&ok;u++) if(u!=v && (A[u]&all)!=(all&~(1u<<u))) ok=0; if(ok) return 1; }
 return 0; }
int main(int argc,char**argv){ FILE*out=fopen(argv[1],"w"); char line[256]; long tot=0,exc=0; long mine=1L<<40; char wmin[64]=""; long hist[200]={0}; long mind=1L<<40; char wd[64]=""; long ndf=0; long dhist[400]={0};
 while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; char*s=line; n=s[0]-63; memset(A,0,sizeof A);
  int k=0,m=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++){ int byte=1+k/6,bit=5-k%6; if(((s[byte]-63)>>bit)&1){A[i]|=1u<<j;A[j]|=1u<<i;m++;} k++; }
  long W2=0;
  for(int v=0;v<n;v++){ uint32_t seen=1u<<v, fr=seen; int d=0; D[v][v]=0;
   while(fr){ uint32_t nx=0; for(uint32_t f=fr;f;f&=f-1){int x=__builtin_ctz(f); nx|=A[x];} nx&=~seen; d++; for(uint32_t f=nx;f;f&=f-1){int x=__builtin_ctz(f);D[v][x]=d;} W2+=(long)d*__builtin_popcount(nx); seen|=nx; fr=nx; } }
  tot++; if(exceptional(m)){exc++; continue;}
  long Sz=0; for(int u=0;u<n;u++) for(uint32_t f=A[u]&~((2u<<u)-1);f;f&=f-1){ int v=__builtin_ctz(f); int nu=0,nv=0; for(int w=0;w<n;w++){ if(D[u][w]<D[v][w])nu++; else if(D[v][w]<D[u][w])nv++; } Sz+=(long)nu*nv; }
  long eta=Sz-W2/2; if(eta<200) hist[eta]++;
  int df=1; for(int u=0;u<n&&df;u++){ uint32_t Nu=A[u]|(1u<<u); for(int v=0;v<n;v++) if(v!=u && (Nu & ~(A[v]|(1u<<v)))==0){df=0;break;} }
  if(df){ ndf++; if(eta<400) dhist[eta]++; if(eta<mind){mind=eta; strcpy(wd,line);} }
  if(eta<mine){mine=eta; strcpy(wmin,line);} if(eta<=2*n) fprintf(out,"%ld %s\n",eta,line);
 }
 printf("n=%d graphs %ld exceptional %ld min_eta_unexceptional %ld (%s)  2n-4=%d 2n=%d\nHIST",n,tot,exc,mine,wmin,2*n-4,2*n); for(int i=0;i<200;i++) if(hist[i]&&i<=2*n+6) printf(" %d:%ld",i,hist[i]); printf("\n"); printf("  dominance-free: %ld graphs, min eta %ld (%s); DHIST",ndf,mind,wd); for(int i=0;i<400;i++) if(dhist[i]&&i<=mind+10) printf(" %d:%ld",i,dhist[i]); printf("\n"); fclose(out); }
