// Search for connected bipartite graphs with 4 distinct eigenvalues (= +-theta, +-b) built from r x r block matrices
// whose blocks are 0, J, P, J-P for one symmetric (v,kappa,lambda) design P (n = kappa - lambda).
// Row-sum matrix R; sign pattern E (P:+1, J-P:-1, 0/J:0) must be a weighing matrix W(r,c);
// need (R R^T - c n I) and (R^T R - c n I) rank one with positive entries. Report designs giving >= minval valencies.
#include <bits/stdc++.h>
using namespace std; typedef long long ll;
int v,kap,lam,n,r,c,minval; long found=0, leaves=0;
vector<array<int,8>> opts; // each option: row of block types 0..3 (0:zero,1:J,2:P,3:J-P)
int R[8][8], E[8][8];
int rs(int t){return t==0?0:t==1?v:t==2?kap:v-kap;}
int eps(int t){return t==2?1:t==3?-1:0;}
vector<int> rowsel;
set<string> seen;
void check(){
  leaves++;
  ll M[8][8];
  for(int a=0;a<r;a++)for(int b=0;b<r;b++){ll s=0;for(int t=0;t<r;t++) s+=(ll)R[t][a]*R[t][b]; if(a==b) s-=(ll)c*n; M[a][b]=s;}
  for(int a=0;a<r;a++)for(int b=0;b<r;b++){ if(M[a][b]<=0) return; if(M[a][b]*M[a][b]!=M[a][a]*M[b][b]) return; }
  set<int> ld,rd; for(int a=0;a<r;a++){int s=0,t=0; for(int b=0;b<r;b++){s+=R[a][b]; t+=R[b][a];} ld.insert(s); rd.insert(t);}
  set<int> all=ld; for(int x:rd) all.insert(x);
  if((int)all.size()>=minval){
    // canonical-ish key: sorted rows
    vector<string> rows; for(int a=0;a<r;a++){string s; for(int b=0;b<r;b++) s+=char('0'+ (R[a][b]==0?0:R[a][b]==v?1:R[a][b]==kap?2:3)); rows.push_back(s);} 
    found++;
    if(found<=20){
      printf("FOUND v=%d k=%d l=%d r=%d c=%d valencies=%zu | ",v,kap,lam,r,c,all.size());
      for(int a=0;a<r;a++){for(int b=0;b<r;b++) printf("%c","0JPQ"[R[a][b]==0?0:R[a][b]==v?1:(E[a][b]==1?2:3)]); printf(" ");}
      printf("| left:"); for(int x:ld) printf(" %d",x); printf(" right:"); for(int x:rd) printf(" %d",x);
      ll th2=0; for(int a=0;a<r;a++) th2+=0; printf("\n"); fflush(stdout);
    }
  }
}
void rec(int row,int minopt){
  if(row==r){check();return;}
  for(int o=minopt;o<(int)opts.size();o++){
    auto&op=opts[o];
    // epsilon orthogonality with previous rows
    bool ok=true;
    for(int p=0;p<row&&ok;p++){int s=0; for(int b=0;b<r;b++) s+=eps(op[b])*E[p][b]; if(s) ok=false;}
    if(!ok) continue;
    for(int b=0;b<r;b++){R[row][b]=rs(op[b]);E[row][b]=eps(op[b]);}
    // row rank-one pruning: M_ab = (RR^T)_ab - cn delta
    ll Maa=-(ll)c*n; for(int b=0;b<r;b++) Maa+=(ll)R[row][b]*R[row][b];
    if(Maa<=0) continue;
    for(int p=0;p<row&&ok;p++){ ll Mab=0,Mpp=-(ll)c*n; for(int b=0;b<r;b++){Mab+=(ll)R[row][b]*R[p][b]; Mpp+=(ll)R[p][b]*R[p][b];}
      if(Mab<=0||Mab*Mab!=Maa*Mpp) ok=false; }
    if(!ok) continue;
    rec(row+1,o+1);
  }
}
int main(int argc,char**argv){
  v=atoi(argv[1]);kap=atoi(argv[2]);lam=atoi(argv[3]);n=kap-lam; minval=atoi(argv[4]); int rmax=atoi(argv[5]);
  for(r=2;r<=rmax;r++)for(c=1;c<=r;c++){
    opts.clear(); int tot=1; for(int i=0;i<r;i++) tot*=4;
    for(int x=0;x<tot;x++){ array<int,8> op{}; int y=x,w=0; for(int b=0;b<r;b++){op[b]=y%4;y/=4; if(op[b]>=2) w++;} if(w==c) opts.push_back(op);} 
    rec(0,0);
  }
  fprintf(stderr,"v=%d k=%d l=%d: leaves=%ld found=%ld\n",v,kap,lam,leaves,found);
}
