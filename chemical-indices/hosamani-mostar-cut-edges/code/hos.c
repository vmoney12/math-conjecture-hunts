// For each connected graph (graph6 on stdin): k = number of cut edges (bridges), mu = m-n+1, Mo two ways.
// Tracks max and min Mo for each (k) and for each (k,mu); prints one witness graph each. Compares with Hosamani (arXiv 2604.06839) bounds.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MX 32
int n; uint32_t A[MX]; int D[MX][MX];
static int connected_without(int a,int b){ uint32_t seen=1u, fr=1u; while(fr){ uint32_t nx=0; for(uint32_t f=fr;f;f&=f-1){int x=__builtin_ctz(f); uint32_t ad=A[x]; if(x==a) ad&=~(1u<<b); if(x==b) ad&=~(1u<<a); nx|=ad;} nx&=~seen; seen|=nx; fr=nx;} return __builtin_popcount(seen)==n; }
long mxk[MX],mnk[MX]; char wmx[MX][64],wmn[MX][64]; long mxkm[MX][64]; char wmxkm[MX][64][64]; long cnt[MX];
int main(){ char line[256]; long tot=0, mism=0; for(int i=0;i<MX;i++){mxk[i]=-1;mnk[i]=1L<<40; for(int j=0;j<64;j++)mxkm[i][j]=-1;}
 while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; char*s=line; n=s[0]-63; memset(A,0,sizeof A);
  int k=0,m=0; for(int j=1;j<n;j++)for(int i=0;i<j;i++){ int byte=1+k/6,bit=5-k%6; if(((s[byte]-63)>>bit)&1){A[i]|=1u<<j;A[j]|=1u<<i;m++;} k++; }
  long Tr[MX]; int ok=1;
  for(int v=0;v<n;v++){ uint32_t seen=1u<<v, fr=seen; int d=0; long t=0; D[v][v]=0;
   while(fr){ uint32_t nx=0; for(uint32_t f=fr;f;f&=f-1){int x=__builtin_ctz(f); nx|=A[x];} nx&=~seen; d++; for(uint32_t f=nx;f;f&=f-1){int x=__builtin_ctz(f);D[v][x]=d;} t+=(long)d*__builtin_popcount(nx); seen|=nx; fr=nx; }
   if(__builtin_popcount(seen)!=n){ok=0;break;} Tr[v]=t; }
  if(!ok) continue; tot++;
  long mo=0,mo2=0; int br=0;
  for(int u=0;u<n;u++) for(uint32_t f=A[u]&~((2u<<u)-1);f;f&=f-1){ int v=__builtin_ctz(f); long x=Tr[u]-Tr[v]; mo+= x<0?-x:x;
    int nu=0,nv=0; for(int w=0;w<n;w++){ if(D[u][w]<D[v][w])nu++; else if(D[v][w]<D[u][w])nv++; } mo2+= nu>nv?nu-nv:nv-nu;
    if(!connected_without(u,v)) br++; }
  if(mo!=mo2) mism++;
  int mu=m-n+1; cnt[br]++;
  if(mo>mxk[br]){mxk[br]=mo; strcpy(wmx[br],line);} if(mo<mnk[br]){mnk[br]=mo; strcpy(wmn[br],line);}
  if(mu<64 && mo>mxkm[br][mu]){mxkm[br][mu]=mo; strcpy(wmxkm[br][mu],line);}
 }
 printf("n=%d graphs %ld mismatches %ld\n",n,tot,mism);
 for(int b=0;b<n;b++) if(cnt[b]){ long t31=(long)b*(n-2)+(long)(n-b-1)*b; long t41=0; for(int i=1;i<=b;i++){ long x=n-2*((n-b-1)/2+i); t41+= x<0?-x:x; }
   printf("k=%d count %ld  maxMo %ld (Thm3.1 bound %ld)%s  %s   minMo %ld (Thm4.1 value %ld)%s  %s\n",b,cnt[b],mxk[b],t31, mxk[b]>t31?" VIOLATED":"", wmx[b], mnk[b],t41, mnk[b]!=t41?" DIFFERS":"", wmn[b]);
   for(int mu=0;mu<64;mu++) if(mxkm[b][mu]>=0){ long t51=t31+(long)mu*(n-3); if(mxkm[b][mu]>t51) printf("   k=%d mu=%d maxMo %ld > Thm5.1 bound %ld  %s\n",b,mu,mxkm[b][mu],t51,wmxkm[b][mu]); } }
}
