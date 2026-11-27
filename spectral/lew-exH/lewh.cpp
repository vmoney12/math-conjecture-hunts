// Screen Lew Conj 7.1: eps_k(G) <= ex(k+1;H) for H-free G, |V|>=k.
// Reads graph6 of ALL graphs on n vertices for n = 1..N (concatenated, any order).
// For each H in a fixed list: ex(n;H) = max edges among H-free graphs on n vertices (from the stream),
// best[H][k] = max eps_k over H-free G with |V|>=k (and the argmax).
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std;
struct Hg{string name;int nv;vector<pair<int,int>> e;};
vector<Hg> HS={
 {"P3",3,{{0,1},{1,2}}},{"2K2",4,{{0,1},{2,3}}},{"P4",4,{{0,1},{1,2},{2,3}}},{"K13",4,{{0,1},{0,2},{0,3}}},
 {"P5",5,{{0,1},{1,2},{2,3},{3,4}}},{"K14",5,{{0,1},{0,2},{0,3},{0,4}}},{"chair",5,{{0,1},{0,2},{0,3},{3,4}}},
 {"P3+K2",5,{{0,1},{1,2},{3,4}}},{"3K2",6,{{0,1},{2,3},{4,5}}},
 {"K3",3,{{0,1},{1,2},{0,2}}},{"C4",4,{{0,1},{1,2},{2,3},{3,0}}},{"paw",4,{{0,1},{1,2},{0,2},{2,3}}},
 {"diamond",4,{{0,1},{1,2},{0,2},{1,3},{2,3}}},{"K4",4,{{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}}},
 {"C5",5,{{0,1},{1,2},{2,3},{3,4},{4,0}}},{"bull",5,{{0,1},{1,2},{0,2},{1,3},{2,4}}},
 {"banner",5,{{0,1},{1,2},{2,3},{3,0},{0,4}}},{"house",5,{{0,1},{1,2},{2,3},{3,4},{4,0},{1,4}}},
 {"K23",5,{{0,2},{0,3},{0,4},{1,2},{1,3},{1,4}}},{"bowtie",5,{{0,1},{0,2},{1,2},{0,3},{0,4},{3,4}}},
 {"W4",5,{{0,1},{0,2},{0,3},{0,4},{1,2},{2,3},{3,4},{4,1}}},{"K5",5,{{0,1},{0,2},{0,3},{0,4},{1,2},{1,3},{1,4},{2,3},{2,4},{3,4}}},
 {"K3+K2",5,{{0,1},{1,2},{0,2},{3,4}}},{"2K3",6,{{0,1},{1,2},{0,2},{3,4},{4,5},{3,5}}},
};
int n; bool G[16][16];
int hn; vector<vector<int>> hadj; vector<int> mp; bool used[16];
bool bt(int i){ if(i==hn) return true;
  for(int v=0;v<n;v++){ if(used[v]) continue; bool ok=true;
    for(int j:hadj[i]) if(j<i && !G[v][mp[j]]){ok=false;break;}
    if(!ok) continue; used[v]=1; mp[i]=v; if(bt(i+1)) return true; used[v]=0; }
  return false; }
bool contains(const Hg&H){ if(H.nv>n) return false; hn=H.nv; hadj.assign(hn,{}); for(auto&e:H.e){hadj[e.first].push_back(e.second);hadj[e.second].push_back(e.first);} mp.assign(hn,-1); memset(used,0,sizeof used); return bt(0); }
int main(){ const int NH=HS.size(); const int MAXN=12;
  vector<vector<int>> ex(NH,vector<int>(MAXN+2,-1)); vector<vector<double>> best(NH,vector<double>(MAXN+1,-1e9)); vector<vector<string>> arg(NH,vector<string>(MAXN+1));
  string s; long cnt=0;
  while(getline(cin,s)){ if(s.empty())continue; const char*p=s.c_str(); n=p[0]-63; p++; memset(G,0,sizeof G); int bit=0,val=0,bitsleft=0;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){ if(bitsleft==0){val=*p++-63;bitsleft=6;} bitsleft--; if((val>>bitsleft)&1) G[i][j]=G[j][i]=1; }
    int m=0; Eigen::MatrixXd L=Eigen::MatrixXd::Zero(n,n); for(int i=0;i<n;i++)for(int j=0;j<n;j++) if(G[i][j]){L(i,j)=-1;L(i,i)+=1; if(i<j)m++;}
    Eigen::VectorXd ev=Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd>(L,Eigen::EigenvaluesOnly).eigenvalues();
    vector<double> eps(n+1,0); double acc=0; for(int k=1;k<=n;k++){acc+=ev(n-k); eps[k]=acc-m;}
    for(int h=0;h<NH;h++){ if(contains(HS[h])) continue;
      ex[h][n]=max(ex[h][n],m);
      for(int k=1;k<=n&&k<=MAXN;k++) if(eps[k]>best[h][k]+1e-9){best[h][k]=eps[k];arg[h][k]=s;} }
    cnt++; }
  fprintf(stderr,"%ld graphs\n",cnt);
  for(int h=0;h<NH;h++){ printf("%-8s ex(n):",HS[h].name.c_str()); for(int v=1;v<=MAXN;v++) if(ex[h][v]>=0) printf(" %d",ex[h][v]); printf("\n");
    for(int k=1;k<=MAXN;k++){ if(best[h][k]<-1e8||ex[h][k+1]<0) continue; double d=best[h][k]-ex[h][k+1];
      if(d>1e-9) printf("   VIOLATION k=%d max eps=%.4f ex(%d)=%d graph=%s\n",k,best[h][k],k+1,ex[h][k+1],arg[h][k].c_str());
      else if(d>-1e-9) printf("   equality k=%d eps=%.4f\n",k,best[h][k]); } }
}
