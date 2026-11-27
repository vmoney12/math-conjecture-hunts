// Exhaustive: all palindromes N <= B whose prime factors are all palindromic primes and Omega(N) = n.
// Small palindromic primes S (< 10^6) from palprimes.txt; large ones are >= 1003001 (7+ digits, odd length).
// Cases: r = number of large prime factors (0, 1, 2); r = 3 impossible when B/10^18 < 2^(n-3).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <gmp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
static u128 P10[40]; static u128 B; static int n, DB; static int S[200], NS; static u128 best=0; static long found=0;
static int ndig(u128 v){ int d=0; while(v){d++; v/=10;} return d; }
static int ispal(u128 v){ char s[50]; int k=0; while(v){ s[k++]='0'+(int)(v%10); v/=10; } for(int i=0;i<k/2;i++) if(s[i]!=s[k-1-i]) return 0; return 1; }
static void pr(u128 v,char*buf){ char s[50]; int k=0; if(!v){strcpy(buf,"0");return;} while(v){ s[k++]='0'+(int)(v%10); v/=10; } for(int i=0;i<k;i++) buf[i]=s[k-1-i]; buf[k]=0; }
static int isprime_u128(u128 v){ char b[50]; pr(v,b); mpz_t z; mpz_init_set_str(z,b,10); int r=mpz_probab_prime_p(z,30); mpz_clear(z); return r; }
static void report(u128 N,const char*how){ char b[50]; pr(N,b); found++; if(!best||N<best) best=N; printf("FOUND n=%d N=%s (%s)\n",n,b,how); fflush(stdout); }
// generate m with Omega = k from S, m <= lim; callback
static u128 *ML; static long NML, CAPML;
static void genm(int k,int start,u128 cur,int h2,int h5,u128 lim){
  if(k==0){ if(NML>=CAPML){CAPML=CAPML?2*CAPML:1024; ML=realloc(ML,CAPML*sizeof(u128));} ML[NML++]=cur; return; }
  for(int i=start;i<NS;i++){ u128 p=S[i]; u128 t=cur; int ok=1; for(int j=0;j<k;j++){ if(t>lim/p){ok=0;break;} t*=p; } if(!ok) break;
    if((p==2&&h5)||(p==5&&h2)) continue; genm(k-1,i,cur*p,h2||p==2,h5||p==5,lim); } }
// r=1 DFS
static u128 M; static int l, D, KMAX;
static u128 revk(u128 v,int k){ u128 r=0; for(int i=0;i<k;i++){ r=r*10+(v%10); v/=10; } return r; }
static void dfs(int k,u128 Xlo){
  u128 Xhi=revk(Xlo,k);
  if(k>=1){ u128 Ylo=(M*Xlo)%P10[k]; u128 need=revk(Ylo,k); u128 xmin=Xhi*P10[l-k]+Xlo, xmax=Xhi*P10[l-k]+(P10[l-k]-1);
    u128 lo=(M*xmin)/P10[D-k], hi=(M*xmax)/P10[D-k]; if(need<lo||need>hi) return; if(M*xmin>B) return; }
  if(k==KMAX){ for(int c=0;c<10;c++){ u128 x=Xhi*P10[k+1]+(u128)c*P10[k]+Xlo; u128 y=M*x; if(y>B) continue; if(ndig(y)!=D||!ispal(y)) continue; if(isprime_u128(x)) report(y,"r=1"); } return; }
  for(int d=0;d<10;d++){ if(k==0&&!(d==1||d==3||d==7||d==9)) continue; dfs(k+1,Xlo+(u128)d*P10[k]); } }
int main(int argc,char**argv){
  n=atoi(argv[1]); B=0; for(char*c=argv[2];*c;c++) B=B*10+(*c-'0'); DB=ndig(B);
  P10[0]=1; for(int i=1;i<40;i++) P10[i]=P10[i-1]*10;
  FILE*f=fopen("palprimes.txt","r"); int p; NS=0; while(fscanf(f,"%d",&p)==1) S[NS++]=p; fclose(f);
  // r = 0
  NML=0; genm(n,0,1,0,0,B); long c0=0; for(long i=0;i<NML;i++) if(ispal(ML[i])){ report(ML[i],"r=0"); } c0=NML; fprintf(stderr,"r=0: %ld smooth candidates\n",c0);
  // r = 1
  NML=0; genm(n-1,0,1,0,0,B/1003001); fprintf(stderr,"r=1: %ld m\n",NML);
  for(long i=0;i<NML;i++){ M=ML[i]; int e=ndig(M); for(l=7; l+e-1<=DB; l+=2){ KMAX=(l-1)/2; for(D=l+e-1;D<=l+e&&D<=DB;D++){ if(D%2==0 && M%11) continue; dfs(0,0);} } }
  // r = 2: large palindromic primes up to limit
  u128 lim2=B/((u128)1003001*1003001); NML=0; if(n>=2) genm(n-2,0,1,0,0,lim2); fprintf(stderr,"r=2: %ld m (m <= %llu)\n",NML,(u64)lim2);
  if(NML){ u128 mmin=ML[0]; for(long i=1;i<NML;i++) if(ML[i]<mmin) mmin=ML[i];
    u128 qmax=B/(mmin*1003001); // generate odd-length palindromic primes in [1003001, qmax]
    long cap=1<<20, nl=0; u64 *LP=malloc(cap*8);
    for(int len=7; P10[len-1]<=qmax; len+=2){ int h=(len+1)/2; for(u64 a=(u64)P10[h-1]; a<(u64)P10[h]; a++){ u64 v=a, t=a/10; while(t){ v=v*10+t%10; t/=10; } if(v>(u64)qmax) break; if(isprime_u128(v)){ if(nl>=cap){cap*=2;LP=realloc(LP,cap*8);} LP[nl++]=v; } } }
    fprintf(stderr,"large pal primes up to %llu: %ld\n",(u64)qmax,nl);
    for(long i=0;i<NML;i++){ u128 m=ML[i]; for(long a=0;a<nl;a++){ u128 mp=m*LP[a]; if(mp*LP[a]>B) break; for(long b=a;b<nl;b++){ u128 N=mp*LP[b]; if(N>B) break; if(ispal(N)) report(N,"r=2"); } } } }
  if(B/((u128)1003001*1003001*1003001) >= ((u128)1<<(n-3)) && n>=3) fprintf(stderr,"WARNING: r=3 not excluded\n");
  char b[50]; pr(best,b); fprintf(stderr,"n=%d B=%s found=%ld min=%s\n",n,argv[2],found,best?b:"none");
}
