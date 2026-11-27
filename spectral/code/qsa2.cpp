#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
int BOUND;
double fb(double di,double mi,double dj,double mj){
  double r;
  switch(BOUND){
   case 44: r=2*((di-1)*(di-1)+(dj-1)*(dj-1)+mi*mj-di*dj); return r<0?-1e300:2+sqrt(r);
   case 46: r=2*(di*di+dj*dj)-16*di*dj/(mi+mj)+4; return r<0?-1e300:2+sqrt(r);
   case 47: return (2*(di*di+dj*dj)-(mi-mj)*(mi-mj))/(di+dj);
  }
  return 0;
}
int k; vector<vector<long long>> B; vector<long long> nn; vector<pair<int,int>> P; vector<int> L;
bool consistent(){ for(auto [i,j]:P){ if((nn[i]*B[i][j])%nn[j])return false; B[j][i]=nn[i]*B[i][j]/nn[j]; if(B[j][i]<1)return false;} return true;}
double score(bool rel){
  vector<double> d(k),m(k);
  for(int i=0;i<k;i++){d[i]=0;for(int j=0;j<k;j++)d[i]+=B[i][j];}
  for(int i=0;i<k;i++){m[i]=0;for(int j=0;j<k;j++)m[i]+=B[i][j]*d[j]; m[i]/=d[i];}
  double best=-1e300;
  for(int i=0;i<k;i++)for(int j=0;j<k;j++)if(B[i][j]>0)best=max(best,fb(d[i],m[i],d[j],m[j]));
  Eigen::MatrixXd M(k,k);
  for(int i=0;i<k;i++)for(int j=0;j<k;j++)M(i,j)=(i==j)?d[i]+B[i][i]:sqrt((double)B[i][j]*B[j][i]);
  Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(M,Eigen::EigenvaluesOnly);
  double q=es.eigenvalues()(k-1);
  double dm=*max_element(d.begin(),d.end());
  return rel?(q-best)/dm:(q-best);
}
int main(int argc,char**argv){
  BOUND=atoi(argv[1]); long long iters=atoll(argv[2]); int restarts=atoi(argv[3]); unsigned seed=atoi(argv[4]); int kmax=atoi(argv[5]); bool rel=argc>6&&atoi(argv[6]);
  mt19937_64 rng(seed); auto U=[&](double a,double b){return a+(b-a)*(rng()%1000000)/1e6;};
  double gbest=-1e18;
  for(int r=0;r<restarts;r++){
    k=2+rng()%(kmax-1); int maxb=vector<int>{6,15,40,100,300}[rng()%5];
    B.assign(k,vector<long long>(k,0)); nn.assign(k,1); P.clear(); L.clear();
    set<pair<int,int>> S; for(int v=1;v<k;v++)S.insert({(int)(rng()%v),v});
    int extra=rng()%3; for(int t=0;t<extra;t++){int a=rng()%k,b=rng()%k; if(a!=b)S.insert({min(a,b),max(a,b)});}
    P.assign(S.begin(),S.end());
    bool tree=(P.size()==(size_t)(k-1));
    for(int i=0;i<k;i++) if(rng()%3==0){L.push_back(i);}
    // init: n_i random, b_ij random until consistent
    for(int tries=0;;tries++){
      for(int i=0;i<k;i++) nn[i]= tree? 1 : 1+rng()%12;
      for(auto [i,j]:P){ if(tree){B[i][j]=1+rng()%maxb; B[j][i]=1+rng()%maxb;} else {long long l=nn[j]/__gcd(nn[i],nn[j]); B[i][j]=l*(1+rng()%max(1LL,(long long)maxb/l));}}
      for(int i:L)B[i][i]=rng()%maxb;
      if(tree||consistent())break;
    }
    double s=score(rel),bs=s; auto bestB=B;
    double T0=rel?0.01:0.1;
    for(long long it=0;it<iters;it++){
      double T=T0*pow(1e-4,(double)it/iters);
      auto oldB=B; auto oldn=nn;
      int c=rng()%10;
      if(c<5){ // change an entry
        int idx=rng()%(P.size()*(tree?2:1)+L.size());
        int i,j;
        if(idx<(int)(P.size()*(tree?2:1))){ auto pr=P[idx%P.size()]; if(tree&&idx>=(int)P.size()){i=pr.second;j=pr.first;} else {i=pr.first;j=pr.second;} }
        else {i=j=L[idx-P.size()*(tree?2:1)];}
        long long step=(rng()%2?1:-1)*(rng()%4==0? (long long)(1+rng()%max(1LL,B[i][j]/3+1)) : 1);
        if(!tree&&i!=j){ long long l=nn[j]/__gcd(nn[i],nn[j]); step*=l; }
        B[i][j]+=step; if(B[i][j]<(i==j?0:1))B[i][j]=(i==j?0:1);
      } else if(c<7 && !tree){ int i=rng()%k; nn[i]=max(1LL,nn[i]+(rng()%2?1:-1)*(1+(long long)(rng()%3))); 
      } else { // scale all
        double t=U(0.85,1.18); for(auto&row:B)for(auto&x:row) if(x>0)x=max(1LL,(long long)llround(x*t));
      }
      if(!tree && !consistent()){B=oldB;nn=oldn;continue;}
      bool ok=true; for(int i=0;i<k;i++){long long dsum=0; for(int j=0;j<k;j++)dsum+=B[i][j]; if(dsum<=0||dsum>5000)ok=false;}
      if(!ok){B=oldB;nn=oldn;continue;}
      double sc=score(rel);
      if(sc>=s || U(0,1)<exp((sc-s)/T)){ s=sc; if(s>bs){bs=s;bestB=B;} } else {B=oldB;nn=oldn;}
    }
    if(bs>gbest){ gbest=bs;
      printf("r=%d k=%d tree=%d score=%.10g B=",r,k,(int)tree,bs); for(int i=0;i<k;i++){printf("[");for(int j=0;j<k;j++)printf("%lld%s",bestB[i][j],j+1<k?",":"");printf("]");} printf("\n"); fflush(stdout);}
  }
  printf("GBEST %.10g\n",gbest);
}
