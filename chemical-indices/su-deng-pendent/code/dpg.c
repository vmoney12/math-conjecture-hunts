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
double FT[256][256]; int SGN=1;
double fidx(const char*ix,double a,double b){
 if(!strcmp(ix,"abs")) return sqrt((a+b-2)/(a+b));
 if(!strcmp(ix,"abc")) return sqrt((a+b-2)/(a*b));
 if(!strcmp(ix,"so")) return sqrt(a*a+b*b);
 if(!strcmp(ix,"rsc")) return sqrt(a+b);
 if(!strcmp(ix,"rr")) return sqrt(a*b);
 if(!strcmp(ix,"hm")) return (a+b)*(a+b);
 if(!strcmp(ix,"go1")) return a+b+a*b;
 if(!strcmp(ix,"rso")) return sqrt((a-1)*(a-1)+(b-1)*(b-1));
 if(!strcmp(ix,"eus")) return sqrt(a*a+b*b+a*b);
 if(!strcmp(ix,"esi")) return (a+b)*sqrt(a*a+b*b);
 if(!strcmp(ix,"randic")) return 1/sqrt(a*b);
 if(!strcmp(ix,"sc")) return 1/sqrt(a+b);
 if(!strcmp(ix,"harm")) return 2/(a+b);
 if(!strcmp(ix,"ga")) return 2*sqrt(a*b)/(a+b);
 if(!strcmp(ix,"ag")) return (a+b)/(2*sqrt(a*b));
 if(!strcmp(ix,"sdd")) return a/b+b/a;
 if(!strcmp(ix,"isi")) return a*b/(a+b);
 if(!strcmp(ix,"m2")) return a*b;
 if(!strcmp(ix,"m1")) return a+b;
 if(!strcmp(ix,"f")) return a*a+b*b;
 if(!strcmp(ix,"aza")) return pow(a*b/(a+b-2),3);
 if(!strcmp(ix,"nk")) return log(a)+log(b);  /* ln of Narumi-Katayama-ish product: sum of ln d over edges */
 if(!strcmp(ix,"albertson")) return fabs(a-b);
 if(!strcmp(ix,"sigma")) return (a-b)*(a-b);
 if(!strcmp(ix,"gg")) return 0;
 if(!strcmp(ix,"sombor_red_abc")) return sqrt(((a-1)*(b-1)));
 if(!strcmp(ix,"ab_gg")) return 0;
 if(!strcmp(ix,"abs_gen")) return 0;
 fprintf(stderr,"unknown index\n"); exit(1);}
double h2(int a,int b){return SGN*FT[a][b];}
int nv; int eu[400],ev[400],ne; int dg[400];
int build_child(int pd,int v,int l); 
void build_kids(int me,int d,int k,int v,int l){ /* k children of vertex me (degree d) total v,l */
  while(k>0){ int code=KB[IK(d,k,v,l)]; int v1=code/(PM+1), l1=code%(PM+1);
    int c=build_child(d,v1,l1); eu[ne]=me; ev[ne]=c; ne++; v-=v1; l-=l1; k--; } }
int build_child(int pd,int v,int l){ int dc=Bc[IB(pd,v,l)]; int me=nv++; dg[me]=dc; if(dc==1) return me; build_kids(me,dc,dc-1,v-1,l); return me; }
int main(int argc,char**argv){ const char*ix=argv[1]; SGN=(argv[2][0]=='x')?-1:1; PM=atoi(argv[3]); N=atoi(argv[4]); D=argc>5?atoi(argv[5]):PM;
 for(int a=1;a<256;a++) for(int b=1;b<256;b++) FT[a][b]=fidx(ix,a,b);
 size_t SK=(size_t)(D+1)*(D+1)*(N+1)*(PM+1), SB=(size_t)(D+1)*(N+1)*(PM+1);
 K=malloc(SK*sizeof(double)); KB=malloc(SK*sizeof(int)); Bv=malloc(SB*sizeof(double)); Bc=malloc(SB*sizeof(int)); F=malloc(SB*sizeof(double));
 for(size_t i=0;i<SK;i++)K[i]=INF; for(size_t i=0;i<SB;i++){Bv[i]=INF;F[i]=INF;}
 for(int V=1;V<=N;V++){
  /* F[.][V] */
  if(V==1) F[IB(1,1,1)]=0;
  for(int d=2;d<=D;d++) if(V-1>=d-1) for(int l=0;l<=PM;l++) F[IB(d,V,l)]=K[IK(d,d-1,V-1,l)];
  /* B[.][V] */
  for(int d=1;d<=D;d++) for(int l=0;l<=PM;l++){ double m=INF; int a=-1; for(int dc=1;dc<=D;dc++){ double x=F[IB(dc,V,l)]; if(x<INF){ x+=h2(d,dc); if(x<m-1e-12){m=x;a=dc;} } } Bv[IB(d,V,l)]=m; Bc[IB(d,V,l)]=a; }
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
   printf("p %d n %d min %.12f E",p,n,SGN*m); for(int e=0;e<ne;e++) printf(" %d-%d",eu[e],ev[e]); printf("\n"); }
}
