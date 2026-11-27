// DRSO = sum over edges sqrt((du/dv)^2+(dv/du)^2); FDRSO = sum sqrt((du/dv)^4+(dv/du)^4).
// Reads graph6 from stdin (n<=16). Tracks min/max of DRSO and FDRSO with counts and one example each.
#include <stdio.h>
#include <string.h>
#include <math.h>
int main(int argc,char**argv){
  char line[256]; double mn[3]={1e300,1e300,1e300},mx[3]={-1,-1,-1}; long cmn[3]={0},cmx[3]={0},N=0;
  char exmn[3][256],exmx[3][256];
  while(fgets(line,sizeof line,stdin)){
    int n=line[0]-63; int adj[16][16]; memset(adj,0,sizeof adj); int deg[16]={0};
    int k=0,bit=0; const char*p=line+1; int x=0;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){ if(bit==0){x=*p++-63;bit=6;} bit--; if((x>>bit)&1){adj[i][j]=adj[j][i]=1;deg[i]++;deg[j]++;} }
    double s[3]={0,0,0};
    for(int j=1;j<n;j++)for(int i=0;i<j;i++) if(adj[i][j]){ double r=(double)deg[i]/deg[j]; double r2=r*r; s[0]+=sqrt(r2+1/r2); s[1]+=sqrt(r2*r2+1/(r2*r2)); s[2]+=r+1/r; }
    N++;
    for(int t=0;t<3;t++){
      double tol=1e-9*(1+s[t]);
      if(s[t]<mn[t]-tol){mn[t]=s[t];cmn[t]=1;strcpy(exmn[t],line);} else if(fabs(s[t]-mn[t])<=tol)cmn[t]++;
      if(s[t]>mx[t]+tol){mx[t]=s[t];cmx[t]=1;strcpy(exmx[t],line);} else if(fabs(s[t]-mx[t])<=tol)cmx[t]++;
    }
  }
  const char*nm[3]={"DRSO","FDRSO","SDD"};
  for(int t=0;t<3;t++){exmn[t][strcspn(exmn[t],"\n")]=0;exmx[t][strcspn(exmx[t],"\n")]=0;
    printf("%s graphs %ld min %.10f cmin %ld exmin %s max %.10f cmax %ld exmax %s\n",nm[t],N,mn[t],cmn[t],exmn[t],mx[t],cmx[t],exmx[t]);}
}
