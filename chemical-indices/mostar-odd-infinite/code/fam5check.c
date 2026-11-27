// Independent check of the index-5 family: for L = 6t+3, levels h = 0..L-1 around a cycle, consecutive levels completely joined.
// Base: K2 when h = 0 mod 3, K1 otherwise. Changes: level 0 -> K3, level m-1 -> 2K1, level m -> K2 (m = (L-1)/2).
// Builds the graph, BFS all distances, computes Mo from the n_u, n_v counts and from transmissions, and the maximum degree.
#include <stdio.h>
#include <stdlib.h>
int main(int argc,char**argv){ int LMAX=atoi(argv[1]); int bad=0,cnt=0;
 for(int L=9;L<=LMAX;L+=6){ int m=(L-1)/2;
   int *wt=malloc(L*sizeof(int)), *cl=malloc(L*sizeof(int)); // weight, clique (1) or independent (0)
   for(int h=0;h<L;h++){ if(h%3==0){wt[h]=2;cl[h]=1;} else {wt[h]=1;cl[h]=1;} }
   wt[0]=3; cl[0]=1; wt[m-1]=2; cl[m-1]=0; wt[m]=2; cl[m]=1;
   int *first=malloc((L+1)*sizeof(int)); int n=0; for(int h=0;h<L;h++){first[h]=n; n+=wt[h];} first[L]=n;
   char *adj=calloc((size_t)n*n,1);
   for(int h=0;h<L;h++){ int g=(h+1)%L;
     if(cl[h]) for(int a=first[h];a<first[h+1];a++) for(int b=a+1;b<first[h+1];b++) adj[(size_t)a*n+b]=adj[(size_t)b*n+a]=1;
     for(int a=first[h];a<first[h+1];a++) for(int b=first[g];b<first[g+1];b++) adj[(size_t)a*n+b]=adj[(size_t)b*n+a]=1; }
   int *D=malloc((size_t)n*n*sizeof(int)), *q=malloc(n*sizeof(int));
   for(int s=0;s<n;s++){ int *d=D+(size_t)s*n; for(int i=0;i<n;i++) d[i]=-1; d[s]=0; int hd=0,tl=0; q[tl++]=s;
     while(hd<tl){int u=q[hd++]; for(int v=0;v<n;v++) if(adj[(size_t)u*n+v]&&d[v]<0){d[v]=d[u]+1;q[tl++]=v;}}
     if(tl!=n){printf("disconnected\n");return 1;} }
   long mo1=0,mo2=0,e=0; int maxdeg=0; long *tr=calloc(n,sizeof(long));
   for(int u=0;u<n;u++){ int dg=0; for(int w=0;w<n;w++){tr[u]+=D[(size_t)u*n+w]; dg+=adj[(size_t)u*n+w];} if(dg>maxdeg)maxdeg=dg; }
   for(int u=0;u<n;u++) for(int v=u+1;v<n;v++) if(adj[(size_t)u*n+v]){ e++; int nu=0,nv=0;
     for(int w=0;w<n;w++){int du=D[(size_t)u*n+w],dv=D[(size_t)v*n+w]; if(du<dv)nu++; else if(dv<du)nv++;}
     mo1+=labs(nu-nv); mo2+=labs(tr[u]-tr[v]); }
   int ok=(mo1==5&&mo2==5&&maxdeg==4&&n==4*L/3+2); cnt++; if(!ok) bad++;
   printf("L=%d n=%d m=%ld Mo_counts=%ld Mo_trans=%ld maxdeg=%d %s\n",L,n,e,mo1,mo2,maxdeg,ok?"OK":"FAIL");
   free(wt);free(cl);free(first);free(adj);free(D);free(q);free(tr); }
 printf("graphs %d, failures %d\n",cnt,bad); return 0; }
