// Gadget search for Jerline-Michaelraj (non-tree): H >= D + 5/3 - n/2 and H/D >= 1/2 + 2/(3(n-2)), n>=7.
// G0 from graph6 on stdin (connected, k vertices, m0>=k). Attach pendant paths of length a at u and b at v.
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#define MX 16
int k, adj[MX][MX], deg[MX], dist[MX][MX], m0;
int parse(char*s){int n=s[0]-63; k=n; memset(adj,0,sizeof adj); int bit=0; char*p=s+1;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){int byte=bit/6, off=5-bit%6; if((p[byte]-63)>>off&1){adj[i][j]=adj[j][i]=1;} bit++;}
 m0=0; for(int i=0;i<n;i++){deg[i]=0;for(int j=0;j<n;j++)deg[i]+=adj[i][j]; m0+=deg[i];} m0/=2; return n;}
void bfs(){for(int s=0;s<k;s++){int q[MX],h=0,t=0;for(int i=0;i<k;i++)dist[s][i]=-1;dist[s][s]=0;q[t++]=s;
 while(h<t){int x=q[h++];for(int y=0;y<k;y++)if(adj[x][y]&&dist[s][y]<0){dist[s][y]=dist[s][x]+1;q[t++]=y;}}}}
double pathH(int du,int a){ if(a==0) return 0; if(a==1) return 2.0/(du+1); return 2.0/(du+2)+(a-2)/2.0+2.0/3;}
int main(int argc,char**argv){ char line[256]; int A[]={0,1,2,3,4,5,6,8,11,15,25,60,300}; int NA=13;
 double best1=1e9,best2=1e9; char bg1[64]="",bg2[64]=""; int bu1,bv1,ba1,bb1,bu2,bv2,ba2,bb2; long cnt=0;
 while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line); if(m0<k) continue; bfs();
  int diam0=0, ecc[MX]; for(int i=0;i<k;i++){ecc[i]=0;for(int j=0;j<k;j++)if(dist[i][j]>ecc[i])ecc[i]=dist[i][j]; if(ecc[i]>diam0)diam0=ecc[i];}
  for(int u=0;u<k;u++)for(int v=u;v<k;v++)for(int ia=0;ia<NA;ia++)for(int ib=0;ib<NA;ib++){
    int a=A[ia], b=A[ib]; if(u==v && b>0) continue;
    int dd[MX]; for(int i=0;i<k;i++)dd[i]=deg[i]; if(a>0)dd[u]++; if(b>0)dd[v]++;
    double H=0; for(int i=0;i<k;i++)for(int j=i+1;j<k;j++)if(adj[i][j])H+=2.0/(dd[i]+dd[j]);
    H+=pathH(dd[u],a)+pathH(dd[v],b);
    int n=k+a+b; if(n<7) continue;
    int D=diam0; if(a+ecc[u]>D)D=a+ecc[u]; if(b+ecc[v]>D)D=b+ecc[v]; if(u!=v && a+b+dist[u][v]>D)D=a+b+dist[u][v];
    double s1=H-D-5.0/3+n/2.0, s2=H/D-0.5-2.0/(3*(n-2)); cnt++;
    if(s1<best1){best1=s1;strcpy(bg1,line);bu1=u;bv1=v;ba1=a;bb1=b;}
    if(s2<best2){best2=s2;strcpy(bg2,line);bu2=u;bv2=v;ba2=a;bb2=b;}
  }}
 printf("evals %ld\nmin s1 %.10f g=%s u=%d v=%d a=%d b=%d\nmin s2 %.10f g=%s u=%d v=%d a=%d b=%d\n",cnt,best1,bg1,bu1,bv1,ba1,bb1,best2,bg2,bu2,bv2,ba2,bb2);}
