// Kemeny edge-derivative conjectures (Albright et al., arXiv 2211.01495)
// For each connected graph (graph6 on stdin): normalized Laplacian L, M = sum_{lambda>0} v v^T / lambda^2,
// dK/d{x,y} = -tr(M dL) for every pair x<y (edge: weight +t; non-edge: new edge of weight t).
// dlambda/d{x,y} = (1-l)(v_x^2/d_x + v_y^2/d_y) - 2 v_x v_y / sqrt(d_x d_y), simple eigenvalues only.
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int main(int argc,char**argv){
  char buf[256]; long cnt=0;
  double bestMax=-1e18,bestMin=1e18,bestL=-1e18;
  string gMax,gMin,gL; int pMax[2],pMin[2],pL[2]; double lamL=0; int adjMax=0,adjMin=0,adjL=0;
  vector<string> tieMax,tieMin,tieL;
  while(fgets(buf,sizeof buf,stdin)){
    int len=strlen(buf); while(len&&(buf[len-1]=='\n'||buf[len-1]=='\r')) buf[--len]=0;
    int n=buf[0]-63; vector<vector<int>> a(n,vector<int>(n,0));
    int k=0; for(int j=1;j<n;j++) for(int i=0;i<j;i++){ int byte=1+k/6, bit=5-k%6; if((buf[byte]-63)>>bit&1){a[i][j]=a[j][i]=1;} k++; }
    vector<double> d(n,0); for(int i=0;i<n;i++) for(int j=0;j<n;j++) d[i]+=a[i][j];
    bool iso=false; for(int i=0;i<n;i++) if(d[i]==0) iso=true; if(iso) continue;
    Eigen::MatrixXd L(n,n); for(int i=0;i<n;i++) for(int j=0;j<n;j++) L(i,j)=(i==j?1.0:0.0)-a[i][j]/sqrt(d[i]*d[j]);
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(L);
    auto ev=es.eigenvalues(); auto V=es.eigenvectors();
    int nz=0; for(int i=0;i<n;i++) if(ev(i)<1e-9) nz++;
    bool conn=(nz==1);
    cnt++;
    if(conn){
      Eigen::MatrixXd M=Eigen::MatrixXd::Zero(n,n);
      for(int i=0;i<n;i++) if(ev(i)>1e-9) M+=V.col(i)*V.col(i).transpose()/(ev(i)*ev(i));
      for(int x=0;x<n;x++) for(int y=x+1;y<n;y++){
        // dL entries
        double tr=0;
        // (x,y) entry: -1/sqrt(dx dy) + a_xy * 0.5/sqrt(dx dy)*(1/dx+1/dy)
        double exy=-1.0/sqrt(d[x]*d[y]) + a[x][y]*0.5/sqrt(d[x]*d[y])*(1.0/d[x]+1.0/d[y]);
        tr+=2*M(x,y)*exy;
        for(int v=0;v<n;v++){
          if(v!=y && a[x][v]){ double e=0.5/sqrt(d[x]*d[v])*(1.0/d[x]); tr+=2*M(x,v)*e; }
          if(v!=x && a[y][v]){ double e=0.5/sqrt(d[y]*d[v])*(1.0/d[y]); tr+=2*M(y,v)*e; }
        }
        // careful: entry (x,v) with v==y handled in exy; entries (x,v),(v,x) symmetric -> factor 2
        double dK=-tr;
        char tag[64]; snprintf(tag,64,"%s %d %d %d",buf,x,y,a[x][y]);
        if(dK>bestMax+1e-9){bestMax=dK;tieMax.clear();}
        if(dK>bestMax-1e-9 && tieMax.size()<10) tieMax.push_back(tag);
        if(dK<bestMin-1e-9){bestMin=dK;tieMin.clear();}
        if(dK<bestMin+1e-9 && tieMin.size()<10) tieMin.push_back(tag);
      }
    }
    for(int i=0;i<n;i++){
      bool simple=true; if(i>0&&fabs(ev(i)-ev(i-1))<1e-7) simple=false; if(i<n-1&&fabs(ev(i+1)-ev(i))<1e-7) simple=false;
      if(!simple) continue; double l=ev(i);
      for(int x=0;x<n;x++) for(int y=x+1;y<n;y++){
        double vx=V(x,i),vy=V(y,i);
        double dl=(1-l)*(vx*vx/d[x]+vy*vy/d[y])-2*vx*vy/sqrt(d[x]*d[y]);
        char tag[96]; snprintf(tag,96,"%s %d %d %d lam=%.6f conn=%d",buf,x,y,a[x][y],l,(int)conn);
        if(dl>bestL+1e-9){bestL=dl;tieL.clear();}
        if(dl>bestL-1e-9 && tieL.size()<10) tieL.push_back(tag);
      }
    }
  }
  printf("graphs %ld\nmax dK %.9f\n",cnt,bestMax); for(auto&s:tieMax) printf("  %s\n",s.c_str());
  printf("min dK %.9f\n",bestMin); for(auto&s:tieMin) printf("  %s\n",s.c_str());
  printf("max dlambda %.9f\n",bestL); for(auto&s:tieL) printf("  %s\n",s.c_str());
}
