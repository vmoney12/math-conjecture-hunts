// W(L(G)) for a connected graph given as n, m, edge arrays. Uses d_L(e,f) = 1 + min dist between endpoints (e != f).
#include <stdlib.h>
#include <string.h>
long long wl(int n,int m,const int*eu,const int*ev){
  int *adjs=calloc((size_t)2*m,sizeof(int)),*st=calloc(n+1,sizeof(int)),*deg=calloc(n,sizeof(int));
  for(int i=0;i<m;i++){deg[eu[i]]++;deg[ev[i]]++;}
  for(int i=0;i<n;i++)st[i+1]=st[i]+deg[i];
  int *pos=calloc(n,sizeof(int)); for(int i=0;i<n;i++)pos[i]=st[i];
  for(int i=0;i<m;i++){adjs[pos[eu[i]]++]=ev[i];adjs[pos[ev[i]]++]=eu[i];}
  unsigned short *D=malloc((size_t)n*n*sizeof(unsigned short)); int *q=malloc(n*sizeof(int));
  for(int s=0;s<n;s++){unsigned short*d=D+(size_t)s*n; for(int i=0;i<n;i++)d[i]=65535; d[s]=0;int h=0,t=0;q[t++]=s;
    while(h<t){int x=q[h++];for(int k=st[x];k<st[x+1];k++){int y=adjs[k];if(d[y]==65535){d[y]=d[x]+1;q[t++]=y;}}}
    if(t<n){free(D);return -1;}}
  long long W=0;
  for(int i=0;i<m;i++){const unsigned short*da=D+(size_t)eu[i]*n,*db=D+(size_t)ev[i]*n;
    for(int j=i+1;j<m;j++){int x=da[eu[j]],y=da[ev[j]],z=db[eu[j]],w=db[ev[j]];int mn=x<y?x:y; if(z<mn)mn=z; if(w<mn)mn=w; W+=mn+1;}}
  free(adjs);free(st);free(deg);free(pos);free(D);free(q);return W;}
