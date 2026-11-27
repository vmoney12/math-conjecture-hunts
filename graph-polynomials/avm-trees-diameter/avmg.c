/* avmg: average size of maximal matchings for graphs in graph6 (from geng). Enumerates all matchings by recursion
   over edges; a matching is maximal iff every edge has a matched endpoint. Prints the minimum and maximum avm
   (exact fractions), how many graphs attain each, and one graph for each. Optional args: P Q  -> also report how the
   minimum compares with the fraction P/Q given for this n (e.g. Zhang's bicyclic bound (4n-11)/(2n-5)). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef unsigned long long u64;
static int n, m, eu[64], ev[64];
static u64 cnt, tot;
static void rec(int i, u64 used, int size){
  if(i==m){ for(int j=0;j<m;j++) if(!((used>>eu[j])&1) && !((used>>ev[j])&1)) return; cnt++; tot+=size; return; }
  rec(i+1, used, size);
  if(!((used>>eu[i])&1) && !((used>>ev[i])&1)) rec(i+1, used | (1ULL<<eu[i]) | (1ULL<<ev[i]), size+1);
}
static int parse(const char*s){ int i=0; n=s[i++]-63; if(n>40) return -1; m=0; int bit=0,c=0;
  for(int j=1;j<n;j++) for(int a=0;a<j;a++){ if(bit==0){c=s[i++]-63;bit=6;} bit--; if((c>>bit)&1){ eu[m]=a; ev[m]=j; m++; } } return 0; }
int main(int argc,char**argv){
  long long P = argc>2? atoll(argv[1]) : 0, Q = argc>2? atoll(argv[2]) : 0;
  char line[256], minl[256]="", maxl[256]=""; u64 bc=0,bs=0, xc=0,xs=0; long long nmin=0,nmax=0,cntg=0,below=0,equal=0; int first=1;
  while(fgets(line,sizeof line,stdin)){ int L=strlen(line); while(L&&(line[L-1]=='\n'||line[L-1]=='\r')) line[--L]=0; if(!L||parse(line)) continue;
    cnt=0; tot=0; rec(0,0,0); cntg++;
    unsigned __int128 a=(unsigned __int128)tot, b=(unsigned __int128)cnt;
    if(Q){ unsigned __int128 l=a*(unsigned __int128)Q, r=(unsigned __int128)P*b; if(l<r){ below++; if(below<=20) printf("BELOW_BOUND %s avm=%llu/%llu\n",line,tot,cnt); } else if(l==r){ equal++; printf("EQUALS_BOUND %s avm=%llu/%llu\n",line,tot,cnt); } }
    if(first){ bc=xc=cnt; bs=xs=tot; nmin=nmax=1; strcpy(minl,line); strcpy(maxl,line); first=0; continue; }
    unsigned __int128 l=a*bc, r=(unsigned __int128)bs*b;
    if(l<r){ bc=cnt; bs=tot; nmin=1; strcpy(minl,line); } else if(l==r) nmin++;
    l=a*xc; r=(unsigned __int128)xs*b;
    if(l>r){ xc=cnt; xs=tot; nmax=1; strcpy(maxl,line); } else if(l==r) nmax++; }
  printf("SUMMARY n=%d graphs=%lld min_avm=%llu/%llu (%.9f) attained=%lld by %s max_avm=%llu/%llu (%.9f) attained=%lld by %s",n,cntg,bs,bc,(double)bs/bc,nmin,minl,xs,xc,(double)xs/xc,nmax,maxl);
  if(Q) printf(" bound=%lld/%lld below=%lld equal=%lld", P,Q,below,equal);
  printf("\n"); return 0; }
