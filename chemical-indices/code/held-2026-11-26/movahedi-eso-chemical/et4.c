// Trees on stdin (graph6). Per leaf count l: ESO min/max over all trees, ESO max over chemical trees (maxdeg<=4),
// and cGA max/min over chemical trees. Counts ties within 1e-9 and keeps one graph6 each.
#include <stdio.h>
#include <string.h>
#include <math.h>
#define MX 40
typedef struct {double v; long c; char g[80];} R;
R emin[MX],emax[MX],cemax[MX],cgmax[MX],cgmin[MX]; long cnt[MX],ccnt[MX],d4c=0; R d4min;
void upd(R*r,double v,const char*g,int mx){ if(r->c==0 || (mx? v>r->v+1e-9 : v<r->v-1e-9)){r->v=v;r->c=1;strcpy(r->g,g);} else if(fabs(v-r->v)<=1e-9) r->c++; }
int main(){char line[512];int n=0,deg[MX];
 while(fgets(line,sizeof line,stdin)){int L=strlen(line);while(L&&line[L-1]=='\n')line[--L]=0;n=line[0]-63;memset(deg,0,sizeof deg);
  int eu[MX],ev[MX],me=0,idx=1,cur=0,nb=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(nb==0){cur=line[idx++]-63;nb=6;}int b=(cur>>(nb-1))&1;nb--;if(b){deg[i]++;deg[j]++;eu[me]=i;ev[me]=j;me++;}}
  int l=0,D=0;for(int i=0;i<n;i++){if(deg[i]==1)l++;if(deg[i]>D)D=deg[i];}
  double e=0,cg=0;for(int k=0;k<me;k++){double x=deg[eu[k]],y=deg[ev[k]];e+=(x+y)*sqrt(x*x+y*y);double X=x>y?x:y,Y=x>y?y:x;cg+=sqrt(X*X-Y*Y)/X;}
  cnt[l]++;upd(&emin[l],e,line,0);upd(&emax[l],e,line,1);
  if(D<=4){ccnt[l]++;upd(&cemax[l],e,line,1);upd(&cgmax[l],cg,line,1);upd(&cgmin[l],cg,line,0);} if(D==4){d4c++;upd(&d4min,e,line,0);}
 }
 if(d4c) printf("n=%d D4 trees=%ld ESOmin %.10f x%ld %s\n",n,d4c,d4min.v,d4min.c,d4min.g);
 for(int l=0;l<MX;l++) if(cnt[l]){
  printf("n=%d l=%d trees=%ld ESOmin %.10f x%ld %s ESOmax %.10f x%ld %s",n,l,cnt[l],emin[l].v,emin[l].c,emin[l].g,emax[l].v,emax[l].c,emax[l].g);
  if(ccnt[l]) printf(" chem=%ld chemESOmax %.10f x%ld %s cGAmax %.10f x%ld %s cGAmin %.10f x%ld %s",ccnt[l],cemax[l].v,cemax[l].c,cemax[l].g,cgmax[l].v,cgmax[l].c,cgmax[l].g,cgmin[l].v,cgmin[l].c,cgmin[l].g);
  printf("\n");}
}
