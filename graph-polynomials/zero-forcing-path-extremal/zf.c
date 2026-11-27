// Boyer et al. Conj 2: z(G;i) <= z(P_n;i) for all graphs G on n vertices, 1<=i<=n. graph6 on stdin (all graphs).
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
int n; unsigned adj[32];
static int closes(unsigned S,unsigned full){
  unsigned B=S; int ch=1;
  while(ch){ch=0; unsigned X=B; while(X){int v=__builtin_ctz(X); X&=X-1; unsigned W=adj[v]&~B; if(W && !(W&(W-1))){B|=W; ch=1;}}}
  return B==full;
}
static unsigned char F[1<<16]; static int ordr[1<<16];
static void counts(long long*z){
  unsigned full=(1u<<n)-1; memset(z,0,sizeof(long long)*33);
  for(int k=0;k<(1<<n);k++){unsigned S=ordr[k]; int f=0; unsigned X=S;
    while(X){int v=__builtin_ctz(X); X&=X-1; if(F[S&~(1u<<v)]){f=1;break;}}
    if(!f) f=closes(S,full); F[S]=f; if(f) z[__builtin_popcount(S)]++;}
}
int main(int argc,char**argv){
  n=atoi(argv[1]);
  int k=0; for(int p=0;p<=n;p++) for(unsigned S=0;S<(1u<<n);S++) if(__builtin_popcount(S)==p) ordr[k++]=S;
  memset(adj,0,sizeof adj); for(int i=0;i+1<n;i++){adj[i]|=1u<<(i+1);adj[i+1]|=1u<<i;}
  long long zp[33]; counts(zp);
  printf("path n=%d:",n); for(int i=0;i<=n;i++) printf(" %lld",zp[i]); printf("\n");
  char s[256]; long long tot=0,viol=0; long long z[33];
  while(fgets(s,256,stdin)){
    memset(adj,0,sizeof adj); int kk=0;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){int b=1+kk/6,bit=5-kk%6; if((s[b]-63)>>bit&1){adj[i]|=1u<<j;adj[j]|=1u<<i;} kk++;}
    counts(z); tot++;
    for(int i=1;i<=n;i++) if(z[i]>zp[i]){viol++; s[strcspn(s,"\n")]=0; printf("VIOL %s i=%d z=%lld path=%lld\n",s,i,z[i],zp[i]); break;}
  }
  fprintf(stderr,"n=%d graphs=%lld violations=%lld\n",n,tot,viol);
}
