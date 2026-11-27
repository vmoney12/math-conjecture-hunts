/* exact min ABS over all trees with n vertices and p leaves, n<=N, p<=PM, by rooted tree DP.
   F[d][v][l]: rooted subtree whose root has degree d in the tree (parent edge counted), v vertices, l leaves (root counted if d==1).
   B[d][v][l] = min_dc F[dc][v][l] + h(d+dc)  (child hanging from parent of degree d)
   K[d][k][v][l] = min total of k children (multiset) for parent degree d.
   tree: min_d K[d][d][n-1][p]. Backpointers rebuild one minimizer; prints edge list. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define INF 1e300
int N,PM,D;
double *K; int *KB; double *Bv; int *Bc; double *F;
#define IK(d,k,v,l) ((((size_t)(d)*(D+1)+(k))*(N+1)+(v))*(PM+1)+(l))
#define IB(d,v,l) (((size_t)(d)*(N+1)+(v))*(PM+1)+(l))
double h(int s){return sqrt((s-2.0)/s);}
int nv; int eu[400],ev[400],ne; int dg[400];
int build_child(int pd,int v,int l); 
void build_kids(int me,int d,int k,int v,int l){ /* k children of vertex me (degree d) total v,l */
  while(k>0){ int code=KB[IK(d,k,v,l)]; int v1=code/(PM+1), l1=code%(PM+1);
    int c=build_child(d,v1,l1); eu[ne]=me; ev[ne]=c; ne++; v-=v1; l-=l1; k--; } }
int build_child(int pd,int v,int l){ int dc=Bc[IB(pd,v,l)]; int me=nv++; dg[me]=dc; if(dc==1) return me; build_kids(me,dc,dc-1,v-1,l); return me; }
int main(int argc,char**argv){ PM=atoi(argv[1]); N=atoi(argv[2]); D=argc>3?atoi(argv[3]):PM;
 size_t SK=(size_t)(D+1)*(D+1)*(N+1)*(PM+1), SB=(size_t)(D+1)*(N+1)*(PM+1);
 K=malloc(SK*sizeof(double)); KB=malloc(SK*sizeof(int)); Bv=malloc(SB*sizeof(double)); Bc=malloc(SB*sizeof(int)); F=malloc(SB*sizeof(double));
 for(size_t i=0;i<SK;i++)K[i]=INF; for(size_t i=0;i<SB;i++){Bv[i]=INF;F[i]=INF;}
 for(int V=1;V<=N;V++){
  /* F[.][V] */
  if(V==1) F[IB(1,1,1)]=0;
  for(int d=2;d<=D;d++) if(V-1>=d-1) for(int l=0;l<=PM;l++) F[IB(d,V,l)]=K[IK(d,d-1,V-1,l)];
  /* B[.][V] */
  for(int d=1;d<=D;d++) for(int l=0;l<=PM;l++){ double m=INF; int a=-1; for(int dc=1;dc<=D;dc++){ double x=F[IB(dc,V,l)]; if(x<INF){ x+=h(d+dc); if(x<m-1e-12){m=x;a=dc;} } } Bv[IB(d,V,l)]=m; Bc[IB(d,V,l)]=a; }
  /* K[d][k][V] */
  for(int d=1;d<=D;d++){
   for(int l=0;l<=PM;l++){ K[IK(d,1,V,l)]=Bv[IB(d,V,l)]; KB[IK(d,1,V,l)]=V*(PM+1)+l; }
   for(int k=2;k<=d && k<=V;k++) for(int l=0;l<=PM;l++){ double m=INF; int a=-1;
     for(int v1=1;v1<=V-(k-1);v1++) for(int l1=0;l1<=l;l1++){ double b=Bv[IB(d,v1,l1)]; if(b>=INF) continue; double c=K[IK(d,k-1,V-v1,l-l1)]; if(c>=INF) continue; if(b+c<m-1e-12){m=b+c;a=v1*(PM+1)+l1;} }
     K[IK(d,k,V,l)]=m; KB[IK(d,k,V,l)]=a; }
  }
 }
 for(int p=3;p<=PM;p++) for(int n=p+1;n<=N;n++){ double m=INF; int bd=-1; for(int d=2;d<=D;d++){ if(n-1<d) continue; double x=K[IK(d,d,n-1,p)]; if(x<m-1e-12){m=x;bd=d;} }
   if(m>=INF) continue; nv=1; ne=0; dg[0]=bd; build_kids(0,bd,bd,n-1,p);
   printf("p %d n %d min %.12f E",p,n,m); for(int e=0;e<ne;e++) printf(" %d-%d",eu[e],ev[e]); printf("\n"); }
}
