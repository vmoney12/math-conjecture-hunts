// l-apex trees: l = min |A| such that G - A is a tree (connected, n-|A|-1 edges). For each l, max W over connected graphs on stdin (graph6), with witnesses.
#include <stdio.h>
#include <string.h>
#define MX 16
#define LMAX 10
typedef long long ll;
int n; unsigned nb[MX];
int istree(unsigned keep){ int k=__builtin_popcount(keep); if(k==0) return 0; int e=0; for(int i=0;i<n;i++) if(keep>>i&1) e+=__builtin_popcount(nb[i]&keep); e/=2; if(e!=k-1) return 0;
 unsigned seen=1u<<__builtin_ctz(keep), fr=seen; while(fr){ unsigned nf=0; for(int i=0;i<n;i++) if(fr>>i&1) nf|=nb[i]&keep; nf&=~seen; seen|=nf; fr=nf; } return seen==keep; }
int apexnum(){ unsigned full=(1u<<n)-1; for(int k=0;k<=n;k++){ // subsets A of size k
  unsigned A=(1u<<k)-1; if(k==0){ if(istree(full)) return 0; continue; }
  while(A<=full){ if(istree(full&~A)) return k; unsigned c=A&-A, r=A+c; A=(((r^A)>>2)/c)|r; } } return n; }
int main(){ char line[512]; ll best[LMAX+1]; long cnt[LMAX+1]; char wit[LMAX+1][4][64]; for(int i=0;i<=LMAX;i++){best[i]=-1;cnt[i]=0;}
 while(fgets(line,512,stdin)){ line[strcspn(line,"\n")]=0; char*s=line; n=s[0]-63; memset(nb,0,sizeof nb); int k=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){ int byte=1+k/6,bit=5-k%6; if((s[byte]-63)>>bit&1){nb[i]|=1u<<j; nb[j]|=1u<<i;} k++; }
  ll W=0; for(int a=0;a<n;a++){ int D[MX]; for(int i=0;i<n;i++)D[i]=-1; D[a]=0; unsigned fr=1u<<a, seen=fr; int dd=0; while(fr){ dd++; unsigned nf=0; for(int i=0;i<n;i++) if(fr>>i&1) nf|=nb[i]; nf&=~seen; for(int i=0;i<n;i++) if(nf>>i&1) D[i]=dd; seen|=nf; fr=nf; } for(int b=a+1;b<n;b++) W+=D[b]; }
  ll mn=best[1]; for(int l=1;l<=6&&l<=n;l++) if(best[l]<mn) mn=best[l];
  if(W<mn) continue;
  int l=apexnum(); if(l>LMAX) continue;
  if(W>best[l]){best[l]=W;cnt[l]=0;}
  if(W==best[l]){ if(cnt[l]<4) strcpy(wit[l][cnt[l]],line); cnt[l]++; }
 }
 for(int l=0;l<=LMAX;l++) if(best[l]>=0){ printf("n %d l %d maxW %lld count %ld :",n,l,best[l],cnt[l]); for(int i=0;i<cnt[l]&&i<4;i++) printf(" %s",wit[l][i]); printf("\n"); }
}
