// Search palindromes N = m * x, x an l-digit palindromic prime, N palindrome; m from file (one per line: m omega).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <gmp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
static u128 P10[40]; static u64 M; static int l, D, KMAX; static long leaves=0, hits=0; static int OM;
static u128 revk(u128 v,int k){ u128 r=0; for(int i=0;i<k;i++){ r=r*10+(v%10); v/=10; } return r; }
static int ndig(u128 v){ int d=0; while(v){d++; v/=10;} return d; }
static int ispal(u128 v){ char s[50]; int n=0; while(v){ s[n++]='0'+(int)(v%10); v/=10; } for(int i=0;i<n/2;i++) if(s[i]!=s[n-1-i]) return 0; return 1; }
static void pr(u128 v,char*buf){ char s[50]; int n=0; if(!v){strcpy(buf,"0");return;} while(v){ s[n++]='0'+(int)(v%10); v/=10; } for(int i=0;i<n;i++) buf[i]=s[n-1-i]; buf[n]=0; }
static void dfs(int k,u128 Xlo){
  u128 Xhi=revk(Xlo,k);
  if(k>=1){ u128 Ylo=((u128)M*Xlo)%P10[k]; u128 need=revk(Ylo,k);
    u128 xmin=Xhi*P10[l-k]+Xlo, xmax=Xhi*P10[l-k]+(P10[l-k]-1);
    u128 lo=((u128)M*xmin)/P10[D-k], hi=((u128)M*xmax)/P10[D-k];
    if(need<lo||need>hi) return; }
  if(k==KMAX){ for(int c=0;c<10;c++){ u128 x=Xhi*P10[k+1]+(u128)c*P10[k]+Xlo; u128 y=(u128)M*x; leaves++;
        if(ndig(y)!=D||!ispal(y)) continue;
        char bx[50],by[50]; pr(x,bx); pr(y,by); mpz_t z; mpz_init_set_str(z,bx,10); int pp=mpz_probab_prime_p(z,30); mpz_clear(z);
        if(pp){ hits++; printf("HIT N=%s = %llu * %s  Omega=%d digits=%d\n",by,M,bx,OM+1,D); fflush(stdout);} } return; }
  for(int d=0;d<10;d++){ if(k==0 && !(d==1||d==3||d==7||d==9)) continue; dfs(k+1,Xlo+(u128)d*P10[k]); }
}
int main(int argc,char**argv){
  int lmin=atoi(argv[2]), lmax=atoi(argv[3]); FILE*f=fopen(argv[1],"r");
  P10[0]=1; for(int i=1;i<40;i++) P10[i]=P10[i-1]*10;
  u64 m; int om; long nm=0;
  while(fscanf(f,"%llu %d",&m,&om)==2){ M=m; OM=om; nm++; int e=ndig(m);
    for(l=lmin;l<=lmax;l+=2){ KMAX=(l-1)/2; for(D=l+e-1;D<=l+e;D++){ if(D>38) continue; if(D%2==0 && m%11) continue; dfs(0,0); } } }
  fprintf(stderr,"done: %ld m, leaves=%ld hits=%ld\n",nm,leaves,hits);
}
