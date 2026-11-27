// Independent check: build the graph for (p, L) from the level rule, BFS all distances,
// compute Mo from the n_u, n_v counts and from transmissions. Prints p L n Mo1 Mo2.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc,char**argv){ int P=atoi(argv[1]); int extra=atoi(argv[2]);
 for(int p=7;p<=P;p+=2){ int k = (p%4==3)? (p-7)/4 : (p-9)/4; int L0=6; while(L0/2<2*k+3) L0+=4;
  for(int e=0;e<=extra;e++){ int L=L0+4*e;
   // level types: 0 = single vertex, 1 = K2, 2 = 2K1
   int *ty=malloc(L*sizeof(int)); for(int h=0;h<L;h++) ty[h]=(h%2==0)?1:0;
   ty[0]=0; ty[L-1]=1; if(p%4==3) ty[L-2]=2; for(int q=2;q<=2*k;q+=2) ty[q]=2;
   int *first=malloc((L+1)*sizeof(int)); int n=0; for(int h=0;h<L;h++){ first[h]=n; n+= ty[h]==0?1:2; } first[L]=n;
   int *lev=malloc(n*sizeof(int)); for(int h=0;h<L;h++) for(int x=first[h];x<first[h+1];x++) lev[x]=h;
   char *adj=calloc((size_t)n*n,1);
   for(int h=0;h<L;h++){ int g=(h+1)%L;
     if(ty[h]==1) adj[first[h]*n+first[h]+1]=adj[(first[h]+1)*n+first[h]]=1;
     for(int a=first[h];a<first[h+1];a++) for(int b=first[g];b<first[g+1];b++) adj[a*n+b]=adj[b*n+a]=1; }
   int *D=malloc((size_t)n*n*sizeof(int)); int *q=malloc(n*sizeof(int));
   for(int s=0;s<n;s++){ int *d=D+(size_t)s*n; for(int i=0;i<n;i++) d[i]=-1; d[s]=0; int hd=0,tl=0; q[tl++]=s;
     while(hd<tl){ int u=q[hd++]; for(int v=0;v<n;v++) if(adj[u*n+v]&&d[v]<0){ d[v]=d[u]+1; q[tl++]=v; } }
     if(tl!=n){ printf("disconnected\n"); return 1; } }
   long mo1=0,mo2=0,m=0; long *tr=calloc(n,sizeof(long)); for(int u=0;u<n;u++) for(int w=0;w<n;w++) tr[u]+=D[(size_t)u*n+w];
   for(int u=0;u<n;u++) for(int v=u+1;v<n;v++) if(adj[u*n+v]){ m++; int nu=0,nv=0;
     for(int w=0;w<n;w++){ int du=D[(size_t)u*n+w], dv=D[(size_t)v*n+w]; if(du<dv) nu++; else if(dv<du) nv++; }
     mo1+=labs(nu-nv); mo2+=labs(tr[u]-tr[v]); }
   printf("p=%d L=%d n=%d m=%ld Mo_counts=%ld Mo_trans=%ld %s\n",p,L,n,m,mo1,mo2,(mo1==p&&mo2==p)?"OK":"FAIL");
   free(ty);free(first);free(lev);free(adj);free(D);free(q);free(tr); } }
 return 0; }
