// Generalised block search: r left classes, r right classes; left class a and right class a have the same size v_a and
// carry a symmetric design D_a (all with the same n = kappa-lambda, so b^2 = n); diagonal block a,a is P_a or J-P_a;
// off-diagonal blocks are 0 or J. NN^T = n I + rank one  <=>  G = [sum_b R_ab R_a'b / v_b - delta n / v_a] rank one positive
// (scaled by lcm to stay in integers), same for columns. Report >= minval distinct valencies.
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef __int128 L;
struct D{int v,k;};
vector<D> des; int n,r,minval; long found=0, tested=0;
int sz[8], kk[8]; int R[8][8]; ll Lc; // Lc = lcm of sizes
void test(){
  tested++;
  // G_aa' * Lc = sum_b R_ab R_a'b * (Lc/v_b) - delta n*Lc/v_a
  L G[8][8], H[8][8];
  for(int a=0;a<r;a++)for(int c=0;c<r;c++){L s=0; for(int b=0;b<r;b++) s+=(L)R[a][b]*R[c][b]*(Lc/sz[b]); if(a==c) s-=(L)n*(Lc/sz[a]); G[a][c]=s;}
  for(int a=0;a<r;a++)for(int c=0;c<r;c++){ if(G[a][c]<=0) return; if(G[a][c]*G[a][c]!=G[a][a]*G[c][c]) return; }
  // column side: column sums C_ab = R_ab * v_a / v_b (exact: diag blocks square, J blocks: column sum = v_a)
  int C[8][8]; for(int a=0;a<r;a++)for(int b=0;b<r;b++){ if(a==b) C[a][b]=R[a][b]; else C[a][b]= R[a][b]? sz[a]:0; }
  for(int b=0;b<r;b++)for(int d=0;d<r;d++){L s=0; for(int a=0;a<r;a++) s+=(L)C[a][b]*C[a][d]*(Lc/sz[a]); if(b==d) s-=(L)n*(Lc/sz[b]); H[b][d]=s;}
  for(int b=0;b<r;b++)for(int d=0;d<r;d++){ if(H[b][d]<=0) return; if(H[b][d]*H[b][d]!=H[b][b]*H[d][d]) return; }
  set<int> val; vector<int> ld,rd; for(int a=0;a<r;a++){int s=0; for(int b=0;b<r;b++) s+=R[a][b]; ld.push_back(s); val.insert(s);} 
  for(int b=0;b<r;b++){int s=0; for(int a=0;a<r;a++) s+=C[a][b]; rd.push_back(s); val.insert(s);} 
  if((int)val.size()>=minval){ found++; if(found<=30){ printf("FOUND n=%d r=%d vals=%zu sizes:",n,r,val.size()); for(int a=0;a<r;a++) printf(" %d(k%d)",sz[a],kk[a]); printf(" | R:"); for(int a=0;a<r;a++){printf(" ");for(int b=0;b<r;b++) printf("%d,",R[a][b]);} printf(" | left"); for(int x:ld) printf(" %d",x); printf(" right"); for(int x:rd) printf(" %d",x); printf("\n"); fflush(stdout);} }
}
void rows(int a){
  if(a==r){test();return;}
  int off=r-1;
  for(int sgn=0;sgn<2;sgn++) for(int mask=0;mask<(1<<off);mask++){
    int t=0; for(int b=0;b<r;b++){ if(b==a) R[a][b]= sgn? sz[a]-kk[a] : kk[a]; else { R[a][b]= ((mask>>t)&1)? sz[b]:0; t++; } }
    // prune: rows so far must satisfy the left rank-one condition among themselves
    bool ok=true; 
    for(int c=0;c<=a&&ok;c++){ L s=0; for(int b=0;b<r;b++) s+=(L)R[a][b]*R[c][b]*(Lc/sz[b]); if(a==c) s-=(L)n*(Lc/sz[a]); if(s<=0) ok=false; }
    if(ok) for(int c=0;c<a&&ok;c++){ L gac=0,gaa=0,gcc=0; for(int b=0;b<r;b++){gac+=(L)R[a][b]*R[c][b]*(Lc/sz[b]); gaa+=(L)R[a][b]*R[a][b]*(Lc/sz[b]); gcc+=(L)R[c][b]*R[c][b]*(Lc/sz[b]);} gaa-=(L)n*(Lc/sz[a]); gcc-=(L)n*(Lc/sz[c]); if(gac*gac!=gaa*gcc) ok=false; }
    if(ok) rows(a+1);
  }
}
void pick(int a,int start){
  if(a==r){ Lc=1; for(int i=0;i<r;i++) Lc=Lc/__gcd(Lc,(ll)sz[i])*sz[i]; rows(0); return; }
  for(int i=start;i<(int)des.size();i++){ sz[a]=des[i].v; kk[a]=des[i].k; pick(a+1,i); }
}
int main(int argc,char**argv){
  n=atoi(argv[1]); minval=atoi(argv[2]); int rmax=atoi(argv[3]); int vmax=atoi(argv[4]);
  if(n==1){ for(int v=1;v<=vmax;v++) des.push_back({v,1}); }
  if(n==2){ des.push_back({7,3}); }
  if(n==3){ des.push_back({13,4}); des.push_back({11,5}); }
  if(n==4){ des.push_back({21,5}); des.push_back({16,6}); des.push_back({15,7}); }
  if(n==5){ des.push_back({31,6}); des.push_back({19,9}); }
  if(n==6){ des.push_back({23,11}); }
  for(r=1;r<=rmax;r++) pick(0,0);
  fprintf(stderr,"n=%d rmax=%d vmax=%d tested=%ld found=%ld\n",n,rmax,vmax,tested,found);
}
