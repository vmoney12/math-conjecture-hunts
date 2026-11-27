// Components: each = (design (v,kappa) with n = kappa-lambda, weighing pattern E_j of order r_j, weight c_j), c_j*n_j = b2 for all j.
// Blocks inside a component: eps=+1 -> P, -1 -> J-P, 0 -> 0 or J. Between components: 0 or J.
// Need left Gram G (sum_b R_ab R_a'b / q_b - delta b2/p_a) and right Gram H rank one, positive. Count valencies.
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef __int128 L;
int b2, rmax, minval; long tested=0, found=0;
struct Des{int v,k,n;}; vector<Des> des;
vector<vector<vector<int>>> W[5][5]; // W[r][c] list of patterns
int r; int sz[10], kap[10], E[10][10], R[10][10]; ll Lc;
void genW(int rr,int c){
  vector<int> cur(rr*rr); long tot=1; for(int i=0;i<rr*rr;i++) tot*=3;
  for(long x=0;x<tot;x++){ long y=x; for(int i=0;i<rr*rr;i++){cur[i]=(int)(y%3)-1;y/=3;}
    bool ok=true; for(int a=0;a<rr&&ok;a++)for(int b=0;b<rr&&ok;b++){int s=0; for(int t=0;t<rr;t++) s+=cur[a*rr+t]*cur[b*rr+t]; if(s!=(a==b?c:0)) ok=false;}
    if(ok){ vector<vector<int>> m(rr,vector<int>(rr)); for(int a=0;a<rr;a++)for(int b=0;b<rr;b++) m[a][b]=cur[a*rr+b]; W[rr][c].push_back(m);} }
}
int rsum(int a,int b,int choice){ // choice: for eps!=0 ignored; else 0 or 1 (J)
  if(E[a][b]==1) return kap[b]; if(E[a][b]==-1) return sz[b]-kap[b]; return choice? sz[b]:0; }
L gl(int a,int c){ L s=0; for(int b=0;b<r;b++) s+=(L)R[a][b]*R[c][b]*(Lc/sz[b]); if(a==c) s-=(L)b2*(Lc/sz[a]); return s; }
void final(){
  tested++;
  int C[10][10]; for(int a=0;a<r;a++)for(int b=0;b<r;b++) C[a][b]= (E[a][b]!=0)? R[a][b] : (R[a][b]? sz[a]:0);
  L H[10][10];
  for(int b=0;b<r;b++)for(int d=0;d<r;d++){L s=0; for(int a=0;a<r;a++) s+=(L)C[a][b]*C[a][d]*(Lc/sz[a]); if(b==d) s-=(L)b2*(Lc/sz[b]); H[b][d]=s;}
  for(int b=0;b<r;b++)for(int d=0;d<r;d++){ if(H[b][d]<=0) return; if(H[b][d]*H[b][d]!=H[b][b]*H[d][d]) return; }
  set<int> val; vector<int> ld,rd; for(int a=0;a<r;a++){int s=0; for(int b=0;b<r;b++) s+=R[a][b]; ld.push_back(s); val.insert(s);} for(int b=0;b<r;b++){int s=0; for(int a=0;a<r;a++) s+=C[a][b]; rd.push_back(s); val.insert(s);} 
  if((int)val.size()>=minval){ found++; if(found<=40){ printf("FOUND b2=%d r=%d vals=%zu |",b2,r,val.size()); for(int a=0;a<r;a++) printf(" %d/%d",sz[a],kap[a]); printf(" | E,R:"); for(int a=0;a<r;a++){printf(" ");for(int b=0;b<r;b++) printf("%c%d,",E[a][b]>0?'+':E[a][b]<0?'-':'0',R[a][b]);} printf(" | L"); for(int x:ld) printf(" %d",x); printf(" R"); for(int x:rd) printf(" %d",x); printf("\n"); fflush(stdout);} }
}
void rows(int a){
  if(a==r){final();return;}
  vector<int> zs; for(int b=0;b<r;b++) if(E[a][b]==0) zs.push_back(b);
  for(int mask=0;mask<(1<<zs.size());mask++){
    for(int b=0;b<r;b++) if(E[a][b]) R[a][b]=rsum(a,b,0);
    for(size_t t=0;t<zs.size();t++) R[a][zs[t]]= ((mask>>t)&1)? sz[zs[t]]:0;
    L gaa=gl(a,a); if(gaa<=0) continue; bool ok=true;
    for(int c=0;c<a&&ok;c++){ L g=gl(a,c); if(g<=0||g*g!=gaa*gl(c,c)) ok=false; }
    if(ok) rows(a+1);
  }
}
// enumerate multisets of components
struct Comp{int d; int rr; int c; int w;}; // design index, order, weight, pattern index
vector<Comp> chosen;
void place(){
  // build E, sz, kap
  r=0; for(auto&cp:chosen) r+=cp.rr; if(r==0||r>rmax) return;
  for(int a=0;a<r;a++)for(int b=0;b<r;b++) E[a][b]=0;
  int off=0; for(auto&cp:chosen){ auto&m=W[cp.rr][cp.c][cp.w]; for(int a=0;a<cp.rr;a++){ sz[off+a]=des[cp.d].v; kap[off+a]=des[cp.d].k; for(int b=0;b<cp.rr;b++) E[off+a][off+b]=m[a][b]; } off+=cp.rr; }
  Lc=1; for(int i=0;i<r;i++) Lc=Lc/__gcd(Lc,(ll)sz[i])*sz[i];
  rows(0);
}
vector<Comp> allc;
void rec(int start,int used){
  if(used>0) place();
  for(int i=start;i<(int)allc.size();i++){ if(used+allc[i].rr>rmax) continue; chosen.push_back(allc[i]); rec(i,used+allc[i].rr); chosen.pop_back(); }
}
int main(int argc,char**argv){
  b2=atoi(argv[1]); minval=atoi(argv[2]); rmax=atoi(argv[3]); int vmax=atoi(argv[4]);
  for(int rr=1;rr<=4;rr++)for(int c=1;c<=rr;c++) genW(rr,c);
  // designs: trivial (v,1,0) n=1 for v=1..vmax; nontrivial with known existence
  for(int v=1;v<=vmax;v++) des.push_back({v,1,1});
  int nt[][3]={{7,3,1},{13,4,1},{11,5,2},{21,5,1},{16,6,2},{15,7,3},{31,6,1},{19,9,4},{23,11,5},{57,8,1},{37,9,2},{25,9,3},{27,13,6},{73,9,1},{45,12,3},{40,13,4},{36,15,6},{31,15,7},{91,10,1}};
  for(auto&x:nt) des.push_back({x[0],x[1],x[1]-x[2]});
  for(int d=0;d<(int)des.size();d++) for(int rr=1;rr<=4;rr++) for(int c=1;c<=rr;c++){ if(c*des[d].n!=b2) continue; for(int w=0;w<(int)W[rr][c].size();w++) allc.push_back({d,rr,c,w}); }
  fprintf(stderr,"b2=%d components=%zu\n",b2,allc.size());
  rec(0,0);
  fprintf(stderr,"b2=%d rmax=%d vmax=%d tested=%ld found=%ld\n",b2,rmax,vmax,tested,found);
}
