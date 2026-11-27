// Hu-Han Problem 6.1: connected signed graphs with s+(Sigma) = n-1 (equality in the lower bound).
// For each connected graph (graph6), fix + on a BFS spanning tree, try all signings of the other edges
// (= one representative per switching class), and print those with s+ = n-1.
#include <Eigen/Dense>
#include <bits/stdc++.h>
using namespace std;
int main(){ string line; long long ng=0, ns=0, ne=0; double gap=1e9; Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es;
  while(getline(cin,line)){ if(line.empty())continue; int n=line[0]-63; vector<vector<int>> a(n,vector<int>(n,0)); int bit=0; size_t p=1;
    for(int j=1;j<n;j++)for(int i=0;i<j;i++){ int c=line[p+bit/6]-63; if((c>>(5-bit%6))&1)a[i][j]=a[j][i]=1; bit++; }
    // BFS tree
    vector<int> par(n,-1),seen(n,0); queue<int>q; q.push(0); seen[0]=1; vector<vector<int>> tree(n,vector<int>(n,0));
    while(!q.empty()){int u=q.front();q.pop(); for(int v=0;v<n;v++) if(a[u][v]&&!seen[v]){seen[v]=1;tree[u][v]=tree[v][u]=1;q.push(v);} }
    vector<pair<int,int>> off; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(a[i][j]&&!tree[i][j]) off.push_back({i,j});
    int k=off.size(); ng++; Eigen::MatrixXd A(n,n);
    for(long long mask=0; mask<(1LL<<k); mask++){ A.setZero(); for(int i=0;i<n;i++)for(int j=0;j<n;j++) if(tree[i][j]) A(i,j)=1;
      for(int e=0;e<k;e++){ double s=((mask>>e)&1)?-1:1; A(off[e].first,off[e].second)=A(off[e].second,off[e].first)=s; }
      es.compute(A,Eigen::EigenvaluesOnly); double sp=0; for(int i=0;i<n;i++){double l=es.eigenvalues()(i); if(l>1e-9) sp+=l*l;}
      ns++; if(fabs(sp-(n-1))>=1e-7) gap=min(gap,sp-(n-1)); if(fabs(sp-(n-1))<1e-7){ ne++; printf("%s %lld %d\n",line.c_str(),mask,k); } } }
  fprintf(stderr,"graphs=%lld signings=%lld equality=%lld mingap=%.6f\n",ng,ns,ne,gap); }
