// read graph6 from stdin; evaluate q - max_e f for bounds 44,46 (and controls); print top gaps
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int n; int A[64][64];
bool parse(const string&s){
  int p=0; n=s[p++]-63; if(n==63){return false;}
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)A[i][j]=0;
  int bit=0; int byte=0; int idx=p;
  for(int j=1;j<n;j++)for(int i=0;i<j;i++){
    if(bit==0){byte=s[idx++]-63;bit=6;}
    bit--; if((byte>>bit)&1){A[i][j]=A[j][i]=1;}
  }
  return true;
}
double f44(double di,double mi,double dj,double mj){double r=2*((di-1)*(di-1)+(dj-1)*(dj-1)+mi*mj-di*dj);return r<0?-1e300:2+sqrt(r);}
double f46(double di,double mi,double dj,double mj){double r=2*(di*di+dj*dj)-16*di*dj/(mi+mj)+4;return r<0?-1e300:2+sqrt(r);}
double f38(double di,double mi,double dj,double mj){double r=2*(di-1)*(di-1)+2*(dj-1)*(dj-1);return 2+sqrt(r);}
double f47(double di,double mi,double dj,double mj){return (2*(di*di+dj*dj)-(mi-mj)*(mi-mj))/(di+dj);}
int main(int argc,char**argv){
  string s; vector<pair<double,string>> best[4]; double mx[4]={-1e9,-1e9,-1e9,-1e9}; long cnt=0; long eqc[4]={0,0,0,0};
  Eigen::MatrixXd Q;
  while(getline(cin,s)){
    if(!parse(s))continue; cnt++;
    vector<double> d(n,0),m(n,0);
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)d[i]+=A[i][j];
    for(int i=0;i<n;i++){for(int j=0;j<n;j++)if(A[i][j])m[i]+=d[j]; m[i]/=d[i];}
    Q.resize(n,n); for(int i=0;i<n;i++)for(int j=0;j<n;j++)Q(i,j)=(i==j)?d[i]:A[i][j];
    Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(Q,Eigen::EigenvaluesOnly);
    double q=es.eigenvalues()(n-1);
    double mf[4]={-1e300,-1e300,-1e300,-1e300};
    for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(A[i][j]){
      mf[0]=max(mf[0],f44(d[i],m[i],d[j],m[j]));
      mf[1]=max(mf[1],f46(d[i],m[i],d[j],m[j]));
      mf[2]=max(mf[2],f38(d[i],m[i],d[j],m[j]));
      mf[3]=max(mf[3],f47(d[i],m[i],d[j],m[j]));
    }
    for(int b=0;b<4;b++){ double g=q-mf[b]; if(g>-1e-9){eqc[b]++;continue;}
      if(g>mx[b]-1e-12){ if(g>mx[b]+1e-9)best[b].clear(); mx[b]=max(mx[b],g); if(best[b].size()<5)best[b].push_back({g,s});}
    }
  }
  const char*nm[4]={"44","46","38(valid)","47"};
  printf("graphs=%ld\n",cnt);
  for(int b=0;b<4;b++){printf("bound %s equality-ish=%ld max nonzero gap %.12g :",nm[b],eqc[b],mx[b]); for(auto&p:best[b])printf(" %s",p.second.c_str()); printf("\n");}
}
