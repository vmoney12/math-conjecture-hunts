// Zhen-Wong-Xu (arXiv 2504.15772) Thm 3.1/3.2: connected, girth g>3, not a cycle:
//   m_G(n-g+3, n] <= n-g, equality iff K_{3,2} or U_1 (cycle plus one pendant).
#include <bits/stdc++.h>
#include <Eigen/Dense>
using namespace std; int n; unsigned adj[32];
void g6(const char*s){int p=0;n=s[p++]-63;for(int i=0;i<n;i++)adj[i]=0;int bit=6,cur=0;
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){if(bit==6){cur=s[p++]-63;bit=0;}if((cur>>(5-bit))&1){adj[i]|=1u<<j;adj[j]|=1u<<i;}bit++;}}
int girth(){int g=1000;for(int s=0;s<n;s++){int d[32],par[32],q[32],h=0,t=0;for(int i=0;i<n;i++)d[i]=-1;d[s]=0;par[s]=-1;q[t++]=s;
 while(h<t){int u=q[h++];for(int v=0;v<n;v++)if(adj[u]>>v&1){if(d[v]<0){d[v]=d[u]+1;par[v]=u;q[t++]=v;}else if(par[u]!=v)g=min(g,d[u]+d[v]+1);}}}return g;}
int main(){char b[256];long cnt=0,viol=0,eq=0,eqbad=0;while(fgets(b,256,stdin)){b[strcspn(b,"\n")]=0;g6(b);int g=girth();if(g>=1000||g<=3)continue;
 int m=0;for(int i=0;i<n;i++)m+=__builtin_popcount(adj[i]);m/=2; if(m==n && g==n) continue; // cycle
 cnt++; Eigen::MatrixXd L=Eigen::MatrixXd::Zero(n,n);for(int i=0;i<n;i++){L(i,i)=__builtin_popcount(adj[i]);for(int j=0;j<n;j++)if(adj[i]>>j&1)L(i,j)=-1;}
 Eigen::SelfAdjointEigenSolver<Eigen::MatrixXd> es(L,Eigen::EigenvaluesOnly);int c=0;double lo=n-g+3;
 for(int i=0;i<n;i++){double x=es.eigenvalues()(i); if(x>lo+1e-9 && x<=n+1e-9)c++; if(fabs(x-lo)<1e-6) fprintf(stderr,"near-boundary %s g=%d eig=%.12f\n",b,g,x);}
 if(c>n-g){viol++;printf("VIOL %s n=%d g=%d m=%d count=%d bound=%d\n",b,n,g,m,c,n-g);}
 else if(c==n-g){eq++; bool ok=(n==5&&m==6&&g==4)||(m==n+1-1+1-1 && n==g+1); // K23 or U_1 (n=g+1, m=n)
   if(!ok){eqbad++;printf("EQ-OTHER %s n=%d g=%d m=%d\n",b,n,g,m);} }}
 fprintf(stderr,"tested=%ld violations=%ld equality=%ld equality-not-K23/U1=%ld\n",cnt,viol,eq,eqbad);}
