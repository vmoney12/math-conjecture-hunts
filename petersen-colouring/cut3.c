/* Read graph6 skeletons; print those with no edge cut of size 1 or 2 and whose only 3-edge-cuts
   isolate a single degree-3 vertex (see cut3.py for why). */
#include <stdio.h>
#include <string.h>
int n, m, ea[64], eb[64], deg[32], par[32];
int fnd(int x){ while(par[x]!=x){ par[x]=par[par[x]]; x=par[x]; } return x; }
int ncomp(int s1,int s2,int s3,int *small){
  for(int v=0;v<n;v++) par[v]=v;
  for(int i=0;i<m;i++){ if(i==s1||i==s2||i==s3) continue; int a=fnd(ea[i]),b=fnd(eb[i]); if(a!=b) par[a]=b; }
  int cnt=0, sz[32]={0};
  for(int v=0;v<n;v++){ int r=fnd(v); if(sz[r]==0) cnt++; sz[r]++; }
  *small=-1;
  if(cnt==2){ for(int v=0;v<n;v++) if(sz[fnd(v)]==1) *small=v; }
  return cnt;
}
int main(){
  char s[256];
  while(fgets(s,sizeof s,stdin)){
    int L=strlen(s); while(L&&(s[L-1]=='\n'||s[L-1]=='\r')) s[--L]=0;
    if(!L) continue;
    n=s[0]-63; m=0; memset(deg,0,sizeof deg);
    int idx=0, p=1, bit=5, cur=s[1]-63;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){
      if(bit<0){ p++; cur=s[p]-63; bit=5; }
      if((cur>>bit)&1){ ea[m]=i; eb[m]=j; m++; deg[i]++; deg[j]++; }
      bit--; idx++;
    }
    int good=1, sm;
    for(int a=0;a<m&&good;a++){
      if(ncomp(a,-1,-1,&sm)>1){good=0;break;}
      for(int b=a+1;b<m&&good;b++){
        if(ncomp(a,b,-1,&sm)>1){good=0;break;}
        for(int c=b+1;c<m;c++){
          int k=ncomp(a,b,c,&sm);
          if(k==1) continue;
          if(k==2 && sm>=0 && deg[sm]==3) continue;
          good=0; break;
        }
      }
    }
    if(good) puts(s);
  }
  return 0;
}
