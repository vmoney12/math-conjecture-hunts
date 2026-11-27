// Fingerprint G^{(m)}_T (Liu-Tang) for trees from `gentreeg -p` (1-indexed parent arrays).
// usage: lt m outfile [find dupfile]   ; writes 16-byte fingerprints (two evaluations mod 2^61-1)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64; typedef unsigned __int128 u128;
static const u64 P=(1ULL<<61)-1;
static inline u64 mulm(u64 a,u64 b){ u128 r=(u128)a*b; u64 lo=(u64)(r&P), hi=(u64)(r>>61); u64 s=lo+hi; if(s>=P)s-=P; return s; }
static inline u64 addm(u64 a,u64 b){ u64 s=a+b; if(s>=P)s-=P; return s; }
static int m; static u64 X[2][8], Y[2], Z[2][8];
static u64 W[2][8][8]; // edge weight table
static void setup(void){ u64 seed=0x9E3779B97F4A7C15ULL;
  for(int k=0;k<2;k++){ for(int i=1;i<=m;i++){ seed=seed*6364136223846793005ULL+1442695040888963407ULL; X[k][i]=(seed>>3)%P; seed=seed*6364136223846793005ULL+1442695040888963407ULL; Z[k][i]=(seed>>3)%P; }
    seed=seed*6364136223846793005ULL+1442695040888963407ULL; Y[k]=(seed>>3)%P; X[k][0]=1;
    for(int a=0;a<=m;a++)for(int b=0;b<=m;b++) W[k][a][b]= (a==0&&b==0)?1:(a==b?Z[k][a]:Y[k]); } }
static int n, par[64]; static u64 f[64][8];
static void eval(u64 out[2]){ for(int k=0;k<2;k++){
    for(int v=0;v<n;v++) for(int s=0;s<=m;s++) f[v][s]=X[k][s];
    for(int v=n-1;v>=1;v--){ int p=par[v]; for(int s=0;s<=m;s++){ u64 acc=0; for(int t=0;t<=m;t++) acc=addm(acc,mulm(W[k][s][t],f[v][t])); f[p][s]=mulm(f[p][s],acc);} }
    u64 tot=0; for(int s=0;s<=m;s++) tot=addm(tot,f[0][s]); out[k]=tot; } }
static int parse(char*line){ n=0; char*t=strtok(line," \n"); while(t){ par[n]=atoi(t)-1; n++; t=strtok(NULL," \n"); } return n; }
static int cmp16(const void*a,const void*b){ const u64*x=a,*y=b; if(x[0]!=y[0]) return x[0]<y[0]?-1:1; if(x[1]!=y[1]) return x[1]<y[1]?-1:1; return 0; }
int main(int argc,char**argv){ m=atoi(argv[1]); setup(); char line[512], keep[512];
  u64 *dups=NULL; long nd=0;
  if(argc>3){ FILE*d=fopen(argv[3],"r"); dups=malloc(16*1000000); u64 a,b; char ln[256]; while(fgets(ln,256,d)){ if(sscanf(ln,"%lx %lx",&a,&b)==2){dups[2*nd]=a;dups[2*nd+1]=b;nd++;} } fclose(d); qsort(dups,nd,16,cmp16);
    while(fgets(line,512,stdin)){ if(line[0]=='>')continue; strcpy(keep,line); keep[strcspn(keep,"\n")]=0; parse(line); u64 o[2]; eval(o); if(bsearch(o,dups,nd,16,cmp16)) printf("%016lx %016lx %s\n",o[0],o[1],keep); } return 0; }
  FILE*out=fopen(argv[2],"wb"); long cnt=0; u64 buf[2*4096]; int bi=0;
  while(fgets(line,512,stdin)){ if(line[0]=='>')continue; parse(line); eval(buf+2*bi); bi++; cnt++; if(bi==4096){ fwrite(buf,16,bi,out); bi=0; } }
  if(bi) fwrite(buf,16,bi,out); fclose(out); fprintf(stderr,"trees %ld\n",cnt); return 0; }
