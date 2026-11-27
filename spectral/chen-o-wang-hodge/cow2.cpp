// Chen-O-Wang check: nu_k = lambda_max(L_k^up) of the clique complex.
// nu_0 = largest Laplacian eigenvalue, nu_1 = lambda_max(B2 B2^T), nu_2 = lambda_max(B3 B3^T).
// Reads graph6 from stdin. Args: n, do2 (0/1).
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std; using namespace Eigen;
int n; bool adj[16][16];
bool parse(const string&s){ if(s.empty())return false; int N=s[0]-63; if(N!=n) return false; int k=0;
 for(int j=1;j<N;j++)for(int i=0;i<j;i++){int byte=1+k/6,bit=5-k%6; bool b=((s[byte]-63)>>bit)&1; adj[i][j]=adj[j][i]=b; k++;} for(int i=0;i<N;i++)adj[i][i]=0; return true;}
double lmax(const MatrixXd&M){ if(M.rows()==0) return 0; SelfAdjointEigenSolver<MatrixXd> es(M,EigenvaluesOnly); return es.eigenvalues()(M.rows()-1);}
int main(int argc,char**argv){ n=atoi(argv[1]); int do2=atoi(argv[2]); string line; long cnt=0,viol1=0,viol2=0,eq1=0; double worst1=-1e9,worst2=-1e9; string w1,w2;
 while(getline(cin,line)){ if(!parse(line)) continue; cnt++;
  vector<pair<int,int>> E; map<pair<int,int>,int> eid; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(adj[i][j]){eid[{i,j}]=E.size();E.push_back({i,j});}
  int m=E.size(); MatrixXd L=MatrixXd::Zero(n,n); for(auto&e:E){L(e.first,e.first)++;L(e.second,e.second)++;L(e.first,e.second)--;L(e.second,e.first)--;}
  double nu0=lmax(L);
  vector<array<int,3>> T; for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)if(adj[a][b])for(int c=b+1;c<n;c++)if(adj[a][c]&&adj[b][c])T.push_back({a,b,c});
  int t=T.size(); if(t==0) continue;
  MatrixXd B2=MatrixXd::Zero(m,t); map<array<int,3>,int> tid;
  for(int k=0;k<t;k++){auto[a,b,c]=T[k]; tid[T[k]]=k; B2(eid[{b,c}],k)+=1; B2(eid[{a,c}],k)-=1; B2(eid[{a,b}],k)+=1;}
  double nu1 = (m<=t)? lmax(B2*B2.transpose()) : lmax(B2.transpose()*B2);
  double d1=nu1-nu0;
  if(fabs(d1)<1e-7){ auto conn=[&](bool comp){ vector<int> seen(n,0); vector<int> st={0}; seen[0]=1; int c=1; while(!st.empty()){int u=st.back(); st.pop_back(); for(int v=0;v<n;v++) if(v!=u && (adj[u][v]^comp) && !seen[v]){seen[v]=1;c++;st.push_back(v);}} return c==n;};
    if(conn(false)&&conn(true)) printf("NONJOIN_EQ %s nu1=%.9f mu1=%.9f\n", line.c_str(), nu1, nu0); } if(d1>worst1+1e-12){worst1=d1;w1=line;} if(d1>1e-9) viol1++; if(fabs(d1)<1e-9) eq1++;
  if(do2){ vector<array<int,4>> Q; for(auto&tr:T){auto[a,b,c]=tr; for(int d=c+1;d<n;d++) if(adj[a][d]&&adj[b][d]&&adj[c][d]) Q.push_back({a,b,c,d});}
   int qn=Q.size(); if(qn>0){ MatrixXd B3=MatrixXd::Zero(t,qn); for(int k=0;k<qn;k++){auto[a,b,c,d]=Q[k]; B3(tid[{b,c,d}],k)+=1;B3(tid[{a,c,d}],k)-=1;B3(tid[{a,b,d}],k)+=1;B3(tid[{a,b,c}],k)-=1;}
    double nu2=(t<=qn)? lmax(B3*B3.transpose()) : lmax(B3.transpose()*B3); double d2=nu2-nu1; if(d2>worst2+1e-12){worst2=d2;w2=line;} if(d2>1e-9) viol2++; }}
 }
 printf("n=%d graphs=%ld nu1>nu0 violations=%ld (max nu1-nu0=%.9f at %s) equality=%ld",n,cnt,viol1,worst1,w1.c_str(),eq1);
 if(do2) printf(" | nu2>nu1 violations=%ld (max nu2-nu1=%.9f at %s)",viol2,worst2,w2.c_str());
 printf("\n"); }
