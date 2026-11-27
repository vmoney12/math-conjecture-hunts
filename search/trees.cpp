// WOWII 372 on trees: tau(T) <= gamma_t(T) * max(1, p(T)-1)
#include <bits/stdc++.h>
using namespace std;
const int INF = 1e9;
int main() {
    string line; long long cnt = 0, viol = 0, viol2 = 0;
    double minratio = 1e9; string minline;
    while (getline(cin, line)) {
        stringstream ss(line); vector<int> par; int x; while (ss >> x) par.push_back(x);
        int n = par.size(); if (n < 2) continue; cnt++;
        vector<vector<int>> ch(n);
        for (int i = 1; i < n; i++) ch[par[i] - 1].push_back(i);
        vector<int> vc0(n), vc1(n);
        vector<array<array<int,2>,2>> A(n);
        vector<array<int,3>> P(n);
        for (int v = n - 1; v >= 0; v--) {
            // vertex cover
            int s0 = 0, s1 = 1;
            for (int c : ch[v]) { s0 += vc1[c]; s1 += min(vc0[c], vc1[c]); }
            vc0[v] = s0; vc1[v] = s1;
            // total domination: A[v][s][d]
            for (int s = 0; s < 2; s++) {
                // dp over children: best[d] where d = some child in D
                int best[2] = {s, INF};
                for (int c : ch[v]) {
                    int nb[2] = {INF, INF};
                    for (int d = 0; d < 2; d++) if (best[d] < INF)
                        for (int sc = 0; sc < 2; sc++) for (int dc = 0; dc < 2; dc++) {
                            if (A[c][sc][dc] >= INF) continue;
                            if (s == 0 && dc == 0) continue; // c must be dominated by its child
                            int nd = d | sc;
                            nb[nd] = min(nb[nd], best[d] + A[c][sc][dc]);
                        }
                    best[0] = nb[0]; best[1] = nb[1];
                }
                A[v][s][0] = best[0]; A[v][s][1] = best[1];
            }
            // path cover
            int base = 1; vector<int> gains;
            for (int c : ch[v]) {
                int g = min({P[c][0], P[c][1], P[c][2]});
                int h = min(P[c][0], P[c][1]);
                base += g; gains.push_back(h - 1 - g);
            }
            sort(gains.begin(), gains.end());
            P[v][0] = base;
            P[v][1] = gains.size() >= 1 ? base + gains[0] : INF;
            P[v][2] = gains.size() >= 2 ? base + gains[0] + gains[1] : INF;
        }
        int tau = min(vc0[0], vc1[0]);
        int gt = min(A[0][0][1], A[0][1][1]);
        int p = min({P[0][0], P[0][1], P[0][2]});
        if (getenv("DBG")) printf("%d %d %d\n", tau, gt, p);
        long long rhs = (long long)gt * max(1, p - 1);
        if (tau > rhs) { viol++; if (viol <= 20) printf("V372 n=%d tau=%d gt=%d p=%d : %s\n", n, tau, gt, p, line.c_str()); }
        if (p >= 2) { double r = (double)gt * (p - 1) / tau; if (r < minratio) { minratio = r; minline = line + " tau=" + to_string(tau) + " gt=" + to_string(gt) + " p=" + to_string(p); } }
    }
    fprintf(stderr, "trees=%lld viol=%lld minratio(gt*(p-1)/tau, p>=2)=%.4f at %s\n", cnt, viol, minratio, minline.c_str());
}
