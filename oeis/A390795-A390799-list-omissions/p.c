// Sun (Nov 2025), practical-number variables. S = {m >= 0: m = 0 or 2m practical}; T = {0} U {(p-1)/2: p odd prime}.
// mode 1, A390795: n = t^4 + x^2 + 2y^2 + 3z^2, t in T, x,y,z in S.           Conj: a(n) > 0 for all n >= 0 (checked n <= 2e5).
// mode 2, A390799: n = t^4 + 2s^2 + u^2 + 3v^2, t,s in T, u in S (u > 0), v in S. Conj: a(n) > 0 for all n > 0 (checked n <= 2e5).
// Usage: ./p mode N [n0]. Prints first 40 terms, the n <= min(N,2e5) with a(n) = 1, then ZERO/ONE for n in [n0, N] (a(n) counted up to 2).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64; typedef unsigned char u8;
static int *spf; 
static int practical(long n){ if(n==1) return 1; if(n&1) return 0; long m=n; double sig=1; // sigma of prefix
  while(m>1){ long p=spf[m]; if(p>sig+1) return 0; long pk=1,s=1; while(m%p==0){m/=p; pk*=p; s+=pk;} sig*=s; } return 1; }
static int cmp(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b;return x<y?-1:x>y;}
int main(int argc,char**argv){
  int mode=atoi(argv[1]); u64 N=strtoull(argv[2],0,10); u64 n0=argc>3?strtoull(argv[3],0,10):0;
  long M=(long)(2*sqrtl((long double)N))+10; spf=calloc(M+1,sizeof(int));
  for(long i=2;i<=M;i++) if(!spf[i]) for(long j=i;j<=M;j+=i) if(!spf[j]) spf[j]=i;
  long R=(long)sqrtl((long double)N)+2; int *Sv=malloc(sizeof(int)*(R+1)); int ns=0; for(long m=0;m<=R;m++) if(m==0||practical(2*m)) Sv[ns++]=m;
  int *Tv=malloc(sizeof(int)*(R+1)); int nt=0; Tv[nt++]=0; for(long q=3;q<=2*R+1&&q<=M;q+=2) if(spf[q]==q) Tv[nt++]=(q-1)/2;
  fprintf(stderr,"mode %d N=%llu |S cap sqrtN|=%d |T|=%d\n",mode,N,ns,nt);
  u8 *c2=calloc(N+1,1); // mode1: #(x,y) in S^2 with x^2+2y^2=m ; mode2: #(u,v), u in S\{0}, v in S, u^2+3v^2=m  (saturated at 255)
  int A=(mode==1)?1:1, Bc=(mode==1)?2:3;
  for(int i=0;i<ns;i++){ u64 a=(u64)Sv[i]*Sv[i]; if(a>N) break; if(mode==2&&Sv[i]==0) continue;
    for(int j=0;j<ns;j++){ u64 v=a+(u64)Bc*Sv[j]*Sv[j]; if(v>N) break; if(c2[v]<255) c2[v]++; } }
  (void)A;
  // w list: mode1 t^4 + 3z^2 (t in T, z in S); mode2 t^4 + 2s^2 (t,s in T)
  u64 cap=1<<26; u64 *W=malloc(8*cap); u64 nw=0;
  for(int i=0;i<nt;i++){ u64 t4=(u64)Tv[i]*Tv[i]*Tv[i]*Tv[i]; if(t4>N) break;
    if(mode==1){ for(int j=0;j<ns;j++){ u64 w=t4+3ULL*Sv[j]*Sv[j]; if(w>N) break; W[nw++]=w; } }
    else { for(int j=0;j<nt;j++){ u64 w=t4+2ULL*Tv[j]*Tv[j]; if(w>N) break; W[nw++]=w; } } }
  qsort(W,nw,8,cmp); fprintf(stderr,"w values: %llu\n",nw);
  // exact small counts
  u64 Ns=N<200000?N:200000; int *a=calloc(Ns+1,sizeof(int));
  for(u64 k=0;k<nw&&W[k]<=Ns;k++) for(u64 n=W[k];n<=Ns;n++) a[n]+=c2[n-W[k]];
  printf("first40:"); for(int n=(mode==1?0:1);n<(mode==1?40:41);n++) printf(" %d",a[n]); printf("\n");
  printf("a(n)=1 for n<=%llu:",Ns); for(u64 n=(mode==1?0:1);n<=Ns;n++) if(a[n]==1) printf(" %llu",n); printf("\n");
  printf("a(n)=0 for n<=%llu:",Ns); for(u64 n=(mode==1?0:1);n<=Ns;n++) if(a[n]==0) printf(" %llu",n); printf("\n"); fflush(stdout);
  if(n0<=Ns) n0=Ns+1;
  const u64 B=1<<20; u64 nb=(N>=n0)?(N-n0)/B+1:0; u64 zeros=0, ones=0; u64 maxw=0;
  #pragma omp parallel reduction(+:zeros,ones)
  { u64 *L=malloc(8*B); u8 *cnt=malloc(B);
    #pragma omp for schedule(dynamic,1)
    for(u64 bi=0;bi<nb;bi++){ u64 lo=n0+bi*B, hi=lo+B-1; if(hi>N) hi=N; int nl=0;
      for(u64 n=lo;n<=hi;n++){ L[nl++]=n; cnt[n-lo]=0; }
      u64 k; for(k=0;k<nw&&nl>0;k++){ u64 w=W[k]; int m=0; if(w>hi) break;
        for(int t=0;t<nl;t++){ u64 n=L[t]; if(n>=w){ int c=cnt[n-lo]+c2[n-w]; cnt[n-lo]=c>2?2:c; } if(cnt[n-lo]<2) L[m++]=n; }
        nl=m; }
      #pragma omp critical
      { if(k>maxw) maxw=k; for(int t=0;t<nl;t++){ u64 n=L[t]; if(cnt[n-lo]==0){zeros++; printf("ZERO %llu\n",n);} else {ones++; printf("ONE %llu\n",n);} } fflush(stdout); }
    } }
  printf("DONE mode=%d n=%llu..%llu zeros=%llu ones=%llu max_w_used=%llu of %llu\n",mode,n0,N,zeros,ones,maxw,nw);
}
