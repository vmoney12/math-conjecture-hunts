// Davies-Kang Conj A (univariate): lambda Z'(l)/Z(l) >= sum_u l/(1+(d_u+1)l) for all l>0.
// N(l) = l Z' D - Z R, D = prod(1+(d_u+1)l), R = l sum_u D/(1+(d_u+1)l). Flags graphs where N has a coefficient sign change.
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
typedef __int128 I;
int n; unsigned adj[32]; long long ic[33];
void cnt(unsigned avail,int sz){ // count independent sets by size
  if(!avail){ic[sz]++;return;}
  int v=__builtin_ctz(avail); cnt(avail&~(1u<<v),sz); cnt(avail&~(1u<<v)&~adj[v],sz+1);
}
void mul1(I*p,int*deg,long long c){ // p *= (1+c l)
  for(int i=*deg+1;i>0;i--) p[i]+=c*p[i-1]; (*deg)++;
}
int main(){
  char s[256]; long long tot=0,flag=0,desc0=0; 
  while(fgets(s,256,stdin)){
    int len=strlen(s); while(len&&(s[len-1]=='\n'||s[len-1]=='\r'))s[--len]=0;
    n=s[0]-63; memset(adj,0,sizeof adj); int k=0;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){int b=1+k/6, bit=5-k%6; if((s[b]-63)>>bit&1){adj[i]|=1u<<j;adj[j]|=1u<<i;} k++;}
    memset(ic,0,sizeof ic); cnt((1u<<n)-1,0);
    int deg[32]; for(int i=0;i<n;i++)deg[i]=__builtin_popcount(adj[i]);
    I D[70]={0}; int dD=0; D[0]=1; for(int i=0;i<n;i++) mul1(D,&dD,deg[i]+1);
    I R[70]={0}; // R = l * sum_u prod_{w!=u}
    for(int u=0;u<n;u++){ I P[70]={0}; int dP=0; P[0]=1; for(int w=0;w<n;w++) if(w!=u) mul1(P,&dP,deg[w]+1); for(int i=0;i<=dP;i++) R[i+1]+=P[i]; }
    I N[80]={0}; int a=0; for(int i=0;i<=n;i++) if(ic[i]) a=i;
    for(int i=0;i<=a;i++) for(int j=0;j<=dD;j++){ N[i+j]+=(I)i*ic[i]*D[j]; }
    for(int i=0;i<=a;i++) for(int j=0;j<=n;j++){ N[i+j]-=(I)ic[i]*R[j]; }
    int top=a+n; int ch=0, last=0, lo=-1; 
    for(int i=0;i<=top;i++){ if(N[i]==0) continue; int sg=N[i]>0?1:-1; if(lo<0) lo=i; if(last&&sg!=last) ch++; last=sg; }
    tot++; if(ch==0) desc0++; 
    if(ch>0 || (lo>=0 && N[lo]<0)){ flag++; printf("FLAG %s ch=%d lo=%d\n",s,ch,lo); }
  }
  fprintf(stderr,"total %lld nochange %lld flagged %lld\n",tot,desc0,flag);
}
