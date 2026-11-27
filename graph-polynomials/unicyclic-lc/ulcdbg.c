// independence polynomial log-concavity / unimodality for connected unicyclic graphs (graph6 on stdin)
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
typedef long long L;
int n, nb[32][32], dg[32], rem[32], seen[32];
L fin[32][33], fout[32][33]; int din[32], dout[32];
static void pmul(L*a,int*da,L*b,int db){L r[33]={0}; for(int i=0;i<=*da;i++) if(a[i]) for(int j=0;j<=db;j++) r[i+j]+=a[i]*b[j]; *da+=db; memcpy(a,r,sizeof(L)*(*da+1));}
static int skipu=-1,skipv=-1;
static int adjok(int a,int b){return !((a==skipu&&b==skipv)||(a==skipv&&b==skipu));}
// DP on the forest of non-removed vertices, edge skipu-skipv deleted
static void forest(L*res,int*dres){
  memset(seen,0,sizeof seen); res[0]=1; *dres=0; for(int i=1;i<33;i++) res[i]=0;
  int st[32],par[32],ord[32];
  for(int r=0;r<n;r++){ if(rem[r]||seen[r]) continue;
    int t=0,h=0; ord[t++]=r; seen[r]=1; par[r]=-1;
    while(h<t){int v=ord[h++]; for(int q=0;q<dg[v];q++){int w=nb[v][q]; if(rem[w]||seen[w]||!adjok(v,w)) continue; seen[w]=1; par[w]=v; ord[t++]=w;}}
    for(int idx=t-1;idx>=0;idx--){int v=ord[idx];
      L A[33]={1},B[33]={0,1}; int dA=0,dB=1; // A: v out, B: v in (times x)
      for(int q=0;q<dg[v];q++){int w=nb[v][q]; if(rem[w]||par[w]!=v||!adjok(v,w)) continue;
        L s[33]; int ds=dout[w]>din[w]?dout[w]:din[w]; for(int i=0;i<=ds;i++) s[i]=(i<=dout[w]?fout[w][i]:0)+(i<=din[w]?fin[w][i]:0);
        pmul(A,&dA,s,ds); pmul(B,&dB,fout[w],dout[w]);}
      memcpy(fout[v],A,sizeof(L)*(dA+1)); dout[v]=dA; memcpy(fin[v],B,sizeof(L)*(dB+1)); din[v]=dB; }
    L s[33]; int ds=dout[r]>din[r]?dout[r]:din[r]; for(int i=0;i<=ds;i++) s[i]=(i<=dout[r]?fout[r][i]:0)+(i<=din[r]?fin[r][i]:0);
    pmul(res,dres,s,ds);
  }
}
int main(){
  char s[256]; long long tot=0,nonlc=0,nonuni=0; double minr=1e9; char ming[256]=""; int mink=0;
  while(fgets(s,256,stdin)){
    s[strcspn(s,"\n")]=0; n=s[0]-63; memset(dg,0,sizeof dg); int kk=0;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){int b=1+kk/6,bit=5-kk%6; if((s[b]-63)>>bit&1){nb[i][dg[i]++]=j;nb[j][dg[j]++]=i;} kk++;}
    // strip leaves to find cycle
    int d2[32],gone[32]={0}; memcpy(d2,dg,sizeof d2); int changed=1;
    while(changed){changed=0; for(int v=0;v<n;v++) if(!gone[v]&&d2[v]<=1){gone[v]=1;changed=1; for(int q=0;q<dg[v];q++) d2[nb[v][q]]--;}}
    int u=-1,v=-1; for(int a=0;a<n&&u<0;a++) if(!gone[a]) for(int q=0;q<dg[a];q++) if(!gone[nb[a][q]]){u=a;v=nb[a][q];break;}
    skipu=u; skipv=v;
    L P[33],Q[33]; int dP,dQ;
    memset(rem,0,sizeof rem); forest(P,&dP);
    memset(rem,0,sizeof rem); rem[u]=rem[v]=1; for(int q=0;q<dg[u];q++) rem[nb[u][q]]=1; for(int q=0;q<dg[v];q++) rem[nb[v][q]]=1;
    forest(Q,&dQ);
    for(int i=0;i<=dQ;i++) P[i+2]-=Q[i];
    int a=0; for(int i=0;i<=32;i++) if(i<=dP+2 && P[i]) a=i;
    tot++; if(getenv("DBG")){for(int i=0;i<=a;i++) printf("%lld ",P[i]); printf("\n"); continue;}
    int lcfail=0; for(int k=1;k<a;k++){ __int128 l=(__int128)P[k]*P[k], r=(__int128)P[k-1]*P[k+1]; double rr=(double)l/(double)r; if(rr<minr){minr=rr;strcpy(ming,s);mink=k;} if(l<r) lcfail=1;}
    int up=1,uf=0; for(int k=1;k<=a;k++){ if(P[k]<P[k-1]) up=0; else if(!up && P[k]>P[k-1]) uf=1;}
    if(lcfail){nonlc++; printf("NONLC %s uni=%d :",s,!uf); for(int i=0;i<=a;i++) printf(" %lld",P[i]); printf("\n");}
    if(uf){nonuni++; printf("NONUNI %s\n",s);}
  }
  printf("total %lld nonLC %lld nonUni %lld minratio %.9f at k=%d %s\n",tot,nonlc,nonuni,minr,mink,ming);
}
