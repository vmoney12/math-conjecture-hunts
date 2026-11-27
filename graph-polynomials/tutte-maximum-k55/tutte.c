// Tutte-max check: read graphs (same n,m), compute Tutte coefficients, compare with target graph (first line given as argv[1] graph6)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll; typedef __int128 i128;
#define MAXN 10
#define MAXM 46
int n; unsigned adj[16];
void parse(const char*s){ n=s[0]-63; memset(adj,0,sizeof adj); const char*p=s+1; int bit=5; int v=*p-63;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){ if(bit<0){p++;v=*p-63;bit=5;} if((v>>bit)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;} bit--; } }
static ll binom[MAXM+1][MAXM+1];
static ll C[1<<MAXN][MAXM+1]; static int E[1<<MAXN];
static ll Z[1<<MAXN][MAXN+1][MAXM+1];
// T[i][j] coefficient of x^i y^j
void tutte(i128 T[MAXN+1][MAXM+1], int *mm){ unsigned full=(1u<<n)-1; int m=0;
 for(unsigned S=0;S<=full;S++){ int e=0; for(int i=0;i<n;i++) if(S>>i&1) e+=__builtin_popcount(adj[i]&S); E[S]=e/2; }
 m=E[full]; *mm=m;
 for(unsigned S=1;S<=full;S++){ int lo=__builtin_ctz(S); for(int k=0;k<=m;k++) C[S][k]=(k<=E[S])?binom[E[S]][k]:0;
   unsigned R=S&~(1u<<lo); for(unsigned B=R;;B=(B-1)&R){ unsigned Bl=B|(1u<<lo); if(Bl!=S){ unsigned rest=S&~Bl; int er=E[rest];
        for(int a=0;a<=E[Bl];a++) if(C[Bl][a]) for(int b=0;b<=er;b++) C[S][a+b]-=C[Bl][a]*binom[er][b]; } if(B==0)break; } }
 // Z[S][c][k]: sum over spanning subgraphs of G[S] (edges inside S only, as union of blocks) with c components and k edges
 memset(Z[0],0,sizeof Z[0]); Z[0][0][0]=1;
 for(unsigned S=1;S<=full;S++){ memset(Z[S],0,sizeof Z[S]); int lo=__builtin_ctz(S); unsigned R=S&~(1u<<lo);
   for(unsigned B=R;;B=(B-1)&R){ unsigned Bl=B|(1u<<lo); unsigned rest=S&~Bl;
     for(int a=0;a<=E[Bl];a++) if(C[Bl][a]) for(int c=0;c<n;c++) for(int b=0;b+a<=m;b++) if(Z[rest][c][b]) Z[S][c+1][a+b]+=C[Bl][a]*Z[rest][c][b];
     if(B==0)break; } }
 // T(x,y)=sum_{c,k} Z[c][k] (x-1)^{c-1} (y-1)^{k-n+c}   (connected G)
 memset(T,0,sizeof(i128)*(MAXN+1)*(MAXM+1));
 for(int c=1;c<=n;c++) for(int k=0;k<=m;k++){ ll z=Z[full][c][k]; if(!z) continue; int a=c-1, b=k-n+c; if(b<0){ fprintf(stderr,"neg\n"); exit(1);} 
   for(int i=0;i<=a;i++) for(int j=0;j<=b;j++){ i128 t=(i128)z*binom[a][i]*binom[b][j]; if((a-i+b-j)&1) t=-t; T[i][j]+=t; } }
}
int main(int argc,char**argv){ for(int i=0;i<=MAXM;i++){binom[i][0]=1; for(int j=1;j<=i;j++) binom[i][j]=binom[i-1][j-1]+(j<=i-1?binom[i-1][j]:0);} 
 static i128 T0[MAXN+1][MAXM+1], T1[MAXN+1][MAXM+1]; int m0,m1; parse(argv[1]); tutte(T0,&m0);
 if(argc>2){ for(int i=0;i<=MAXN;i++)for(int j=0;j<=MAXM;j++) if(T0[i][j]) printf("%+lld x^%d y^%d ",(ll)T0[i][j],i,j); printf("\n"); return 0;} long tot=0,beaten=0,incomparable=0; char buf[256];
 static i128 Dd[MAXN+3][MAXM+3], P[MAXN+3][MAXM+3]; long notle=0, badDiv=0;
 while(fgets(buf,256,stdin)){ buf[strcspn(buf,"\n")]=0; parse(buf); tutte(T1,&m1); tot++;
   memset(Dd,0,sizeof Dd); memset(P,0,sizeof P);
   for(int i=0;i<=MAXN;i++)for(int j=0;j<=MAXM;j++) Dd[i][j]=T0[i][j]-T1[i][j];
   for(int a=MAXN;a>=0;a--) for(int b=MAXM;b>=0;b--) P[a][b]=P[a][b+1]+P[a+1][b]-Dd[a+1][b+1];
   int ok=1; for(int i=0;i<=MAXN;i++)for(int j=0;j<=MAXM;j++){ i128 r=(i>0?P[i-1][j]:0)+(j>0?P[i][j-1]:0)-((i>0&&j>0)?P[i-1][j-1]:0); if(r!=Dd[i][j]) ok=0; }
   if(!ok){ badDiv++; continue; }
   int neg=0; for(int i=0;i<=MAXN;i++)for(int j=0;j<=MAXM;j++) if(P[i][j]<0) neg=1;
   if(neg){ notle++; if(notle<=5){ printf("NOT below target: %s negative P coeffs:",buf); for(int i=0;i<=MAXN;i++)for(int j=0;j<=MAXM;j++) if(P[i][j]<0) printf(" x^%dy^%d:%lld",i,j,(ll)P[i][j]); printf("\n");} } }
 printf("division_failures=%ld graphs_not_below_target=%ld\n",badDiv,notle);
 printf("target=%s n=%d m=%d compared=%ld graphs_exceeding_some_coeff=%ld\n",argv[1],n,m0,tot,beaten); }
