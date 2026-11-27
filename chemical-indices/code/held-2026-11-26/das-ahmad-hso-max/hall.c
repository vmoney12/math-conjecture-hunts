// Over connected graphs (graph6 stdin): overall max HSO; by pendant count p: max HSO + witness;
// by cyclomatic number l: max (do all maximizers have a dominating vertex?) and min (do all minimizers have all degrees in {2,3}?)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define EPS 1e-9
double gmax=-1; char gex[128];
double pmax[64]; long pc[64]; char pex[64][128];
double lmax[700],lmin[700]; long lmaxc[700],lminc[700],lmaxbad[700],lminbad[700]; char lmaxex[700][128],lminex[700][128],lmaxbadex[700][128],lminbadex[700][128];
int main(){char line[512];int N=0;for(int i=0;i<64;i++){pmax[i]=-1;pc[i]=0;}for(int i=0;i<700;i++){lmax[i]=-1;lmin[i]=1e18;lmaxc[i]=lminc[i]=lmaxbad[i]=lminbad[i]=0;}
 while(fgets(line,sizeof line,stdin)){int L=strlen(line);while(L&&line[L-1]=='\n')line[--L]=0;int n=line[0]-63;N=n;int deg[64]={0},eu[2048],ev[2048],me=0;
  int idx=1,cur=0,k=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(k==0){cur=line[idx++]-63;k=6;}int b=(cur>>(k-1))&1;k--;if(b){deg[i]++;deg[j]++;eu[me]=i;ev[me]=j;me++;}}
  double s=0;for(int e=0;e<me;e++){double x=deg[eu[e]],y=deg[ev[e]];double m=x<y?x:y;s+=sqrt(x*x+y*y)/m;}
  int p=0,D=0,dom=0,ok23=1;for(int i=0;i<n;i++){if(deg[i]==1)p++;if(deg[i]>D)D=deg[i];if(deg[i]==n-1)dom=1;if(deg[i]!=2&&deg[i]!=3)ok23=0;}
  int l=me-n+1;
  if(s>gmax+EPS){gmax=s;strcpy(gex,line);}
  if(s>pmax[p]+EPS){pmax[p]=s;pc[p]=1;strcpy(pex[p],line);}else if(fabs(s-pmax[p])<EPS)pc[p]++;
  if(s>lmax[l]+EPS){lmax[l]=s;lmaxc[l]=1;lmaxbad[l]=!dom;strcpy(lmaxex[l],line);if(!dom)strcpy(lmaxbadex[l],line);}else if(fabs(s-lmax[l])<EPS){lmaxc[l]++;if(!dom){lmaxbad[l]++;strcpy(lmaxbadex[l],line);}}
  if(s<lmin[l]-EPS){lmin[l]=s;lminc[l]=1;lminbad[l]=!ok23;strcpy(lminex[l],line);if(!ok23)strcpy(lminbadex[l],line);}else if(fabs(s-lmin[l])<EPS){lminc[l]++;if(!ok23){lminbad[l]++;strcpy(lminbadex[l],line);}}
 }
 double star=(N-1)*sqrt((double)(N-1)*(N-1)+1);
 printf("n=%d overall max %.10f at %s ; star %.10f %s\n",N,gmax,gex,star,gmax>star+EPS?"BEATS STAR":"star ok");
 for(int p=0;p<N;p++)if(pmax[p]>=0)printf(" p=%d max %.10f x%ld %s\n",p,pmax[p],pc[p],pex[p]);
 for(int l=0;l<700;l++)if(lmax[l]>=0)printf(" l=%d max %.10f x%ld nondominating-maximizers %ld %s | min %.10f x%ld minimizers-with-degree-outside-{2,3} %ld %s\n",l,lmax[l],lmaxc[l],lmaxbad[l],lmaxbad[l]?lmaxbadex[l]:"",lmin[l],lminc[l],lminbad[l],lminbad[l]?lminbadex[l]:"");
}
