// Top Wiener values among graphs on stdin (graph6): keeps the 8 largest distinct values with counts and up to 3 witnesses each.
#include <stdio.h>
#include <string.h>
#define MX 64
#define K 8
typedef long long ll;
int n,adj[MX][MX];
ll val[K]; long cnt[K]; char wit[K][3][200]; int nv=0; long tot=0;
int main(){ char line[4096];
 while(fgets(line,4096,stdin)){ line[strcspn(line,"\n")]=0; char*s=line; n=s[0]-63; memset(adj,0,sizeof adj); int k=0;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){ int byte=1+k/6,bit=5-k%6; if((s[byte]-63)>>bit&1){adj[i][j]=adj[j][i]=1;} k++; }
  ll W=0; for(int a=0;a<n;a++){ int D[MX],q[MX],h=0,t=0; for(int i=0;i<n;i++)D[i]=-1; D[a]=0;q[t++]=a; while(h<t){int x=q[h++]; for(int y=0;y<n;y++) if(adj[x][y]&&D[y]<0){D[y]=D[x]+1;q[t++]=y;}} for(int b=a+1;b<n;b++) W+=D[b]; }
  tot++;
  int p; for(p=0;p<nv;p++) if(val[p]<=W) break;
  if(p<nv && val[p]==W){ if(cnt[p]<3) strcpy(wit[p][cnt[p]],line); cnt[p]++; continue; }
  if(p>=K) continue;
  int last = nv<K? nv : K-1; for(int q=last;q>p;q--){ val[q]=val[q-1]; cnt[q]=cnt[q-1]; memcpy(wit[q],wit[q-1],sizeof wit[q]); }
  val[p]=W; cnt[p]=1; strcpy(wit[p][0],line); if(nv<K) nv++;
 }
 printf("n %d graphs %ld\n",n,tot); for(int p=0;p<nv;p++){ printf("  rank %d W %lld count %ld :",p+1,val[p],cnt[p]); for(int i=0;i<cnt[p]&&i<3;i++) printf(" %s",wit[p][i]); printf("\n"); }
}
