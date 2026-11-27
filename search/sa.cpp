// Simulated annealing search for counterexamples to open WOWII conjectures.
// usage: ./sa CONJ n iters seed [restarts]
#include <bits/stdc++.h>
using namespace std;
typedef unsigned int u32;
static int n;
static u32 adj[32];
static int dist_[32][32];
mt19937_64 rng;

bool connected() {
    u32 all = (1u << n) - 1, seen = 1, fr = 1;
    while (fr) { u32 nx = 0; for (u32 f = fr; f; f &= f - 1) nx |= adj[__builtin_ctz(f)]; nx &= ~seen; seen |= nx; fr = nx; }
    return seen == all;
}
void bfs_all() {
    for (int s = 0; s < n; s++) {
        for (int i = 0; i < n; i++) dist_[s][i] = -1;
        dist_[s][s] = 0; u32 frontier = 1u << s, seen = frontier; int d = 0;
        while (frontier) { u32 nxt = 0; for (u32 f = frontier; f; f &= f - 1) nxt |= adj[__builtin_ctz(f)]; nxt &= ~seen; d++; for (u32 f = nxt; f; f &= f - 1) dist_[s][__builtin_ctz(f)] = d; seen |= nxt; frontier = nxt; }
    }
}
int indep(u32 mask) {
    if (!mask) return 0;
    int best = -1, bd = -1;
    for (u32 m = mask; m; m &= m - 1) { int u = __builtin_ctz(m); int d = __builtin_popcount(adj[u] & mask); if (d > bd) { bd = d; best = u; } }
    if (bd <= 0) return __builtin_popcount(mask);
    if (bd == 1) { // pick a degree-1 vertex: take it
        for (u32 m = mask; m; m &= m - 1) { int u = __builtin_ctz(m); if (__builtin_popcount(adj[u] & mask) == 1) return 1 + indep(mask & ~(1u << u) & ~adj[u]); }
    }
    int a = indep(mask & ~(1u << best));
    int b = 1 + indep(mask & ~(1u << best) & ~adj[best]);
    return max(a, b);
}
int ncomp(u32 S) { int c = 0; u32 rem = S; while (rem) { u32 fr = rem & -rem, seen = fr; while (fr) { u32 nx = 0; for (u32 f = fr; f; f &= f - 1) nx |= adj[__builtin_ctz(f)]; nx &= S & ~seen; seen |= nx; fr = nx; } rem &= ~seen; c++; } return c; }
int nedges(u32 S) { int e = 0; for (u32 m = S; m; m &= m - 1) e += __builtin_popcount(adj[__builtin_ctz(m)] & S); return e / 2; }
bool bipartite(u32 S) {
    u32 rem = S;
    while (rem) {
        u32 A = rem & -rem, B = 0, fr = A, seen = A; bool side = 0;
        while (fr) { u32 nx = 0; for (u32 f = fr; f; f &= f - 1) nx |= adj[__builtin_ctz(f)]; nx &= S; u32 nv = nx & ~seen;
            if (side == 0) { if (nx & A) return false; B |= nv; } else { if (nx & B) return false; A |= nv; }
            seen |= nv; fr = nv; side = !side; }
        rem &= ~seen;
    }
    return true;
}
struct Inv { int f, tr, bb, pth; };
Inv subsetInv(bool needF, bool needT, bool needB, bool needP) {
    Inv r{0,0,0,0}; u32 N = 1u << n;
    for (u32 S = 1; S < N; S++) {
        int k = __builtin_popcount(S);
        bool wf = needF && k > r.f, wt = needT && k > r.tr, wb = needB && k > r.bb, wp = needP && k > r.pth;
        if (!wf && !wt && !wb && !wp) continue;
        int e = nedges(S);
        if ((wf || wt) && e <= k - 1) { int c = ncomp(S); if (e == k - c) { if (wf) r.f = k; if (c == 1 && wt) r.tr = k; } }
        if (wp && e == k - 1) { bool ok = true; for (u32 m = S; m; m &= m - 1) if (__builtin_popcount(adj[__builtin_ctz(m)] & S) > 2) { ok = false; break; } if (ok && ncomp(S) == 1) r.pth = k; }
        if (wb && bipartite(S)) r.bb = k;
    }
    return r;
}
// path cover number via DP over (S, end)
int pathCover() {
    u32 N = 1u << n; static vector<unsigned char> dp; dp.assign((size_t)N * n, 255);
    for (int v = 0; v < n; v++) dp[(size_t)(1u << v) * n + v] = 1;
    for (u32 S = 1; S < N; S++) for (int v = 0; v < n; v++) {
        unsigned char c = dp[(size_t)S * n + v]; if (c == 255) continue;
        u32 out = ~S & (N - 1);
        for (u32 g = out; g; g &= g - 1) { int w = __builtin_ctz(g); size_t idx = (size_t)(S | (1u << w)) * n + w;
            unsigned char nc = (adj[v] >> w & 1) ? c : c + 1; if (nc < dp[idx]) dp[idx] = nc; }
    }
    int best = 255; for (int v = 0; v < n; v++) best = min(best, (int)dp[(size_t)(N - 1) * n + v]);
    return best;
}
bool hamPath() {
    u32 N = 1u << n; static vector<u32> he; he.assign(N, 0);
    for (int v = 0; v < n; v++) he[1u << v] = 1u << v;
    for (u32 S = 1; S < N; S++) { u32 e = he[S]; if (!e) continue; for (u32 f = e; f; f &= f - 1) { int v = __builtin_ctz(f); for (u32 g = adj[v] & ~S; g; g &= g - 1) { int w = __builtin_ctz(g); he[S | (1u << w)] |= 1u << w; } } }
    return he[N - 1] != 0;
}
int vertexConn() {
    u32 all = (1u << n) - 1; int best = n - 1;
    for (int k = 1; k < best; k++) {
        // enumerate subsets of size k
        u32 S = (1u << k) - 1;
        while (S <= all) {
            u32 R = all & ~S; if (__builtin_popcount(R) >= 2 && ncomp(R) > 1) return k;
            u32 c = S & -S, r = S + c; S = (((r ^ S) >> 2) / c) | r;
        }
    }
    return best;
}
int residueHH() {
    vector<int> d; for (int i = 0; i < n; i++) d.push_back(__builtin_popcount(adj[i]));
    sort(d.rbegin(), d.rend());
    while (!d.empty()) { if (d[0] == 0) return d.size(); int x = d[0]; d.erase(d.begin()); for (int i = 0; i < x && i < (int)d.size(); i++) d[i] = max(0, d[i] - 1); sort(d.rbegin(), d.rend()); }
    return 0;
}
bool hasC4() { for (int a = 0; a < n; a++) for (int c = a + 1; c < n; c++) if (__builtin_popcount(adj[a] & adj[c]) >= 2) return true; return false; }

string cj;
// slack: >= 0 means conjecture holds; < 0 counterexample. For implications, return large positive if conclusion true.
double slack() {
    bfs_all();
    int rad = 1e9, diam = 0; double sumEcc = 0; int maxDE = 0, minDE = 1e9;
    for (int v = 0; v < n; v++) { int e = 0, c = 0; for (int w = 0; w < n; w++) { e = max(e, dist_[v][w]); if (dist_[v][w] % 2 == 0) c++; } rad = min(rad, e); diam = max(diam, e); sumEcc += e; maxDE = max(maxDE, c); minDE = min(minDE, c); }
    vector<int> degs(n); for (int v = 0; v < n; v++) degs[v] = __builtin_popcount(adj[v]);
    vector<int> sd = degs; sort(sd.begin(), sd.end()); int delta = sd[0], sigma = sd[1];
    auto maxL = [&]() { int m = 0; for (int v = 0; v < n; v++) m = max(m, indep(adj[v])); return m; };
    auto avgL = [&]() { double s = 0; for (int v = 0; v < n; v++) s += indep(adj[v]); return s / n; };
    u32 all = (1u << n) - 1;
    if (cj == "96") { int a = indep(all); return 1 + (double)minDE * (maxL() - 1) - a; }
    if (cj == "84") { Inv I = subsetInv(false, true, false, false); return I.tr - 2.0 * rad / delta; }
    if (cj == "72") { Inv I = subsetInv(false, true, false, false); return I.tr - ceil(sumEcc / n + maxL() / 3.0 - 1e-9) + (sumEcc / n + maxL() / 3.0 - floor(sumEcc / n + maxL() / 3.0)) * 0.01; }
    if (cj == "61") { Inv I = subsetInv(true, false, false, false); return I.f - (residueHH() + (diam + 2) / 3); }
    if (cj == "133") { Inv I = subsetInv(false, false, false, true); bool c4 = hasC4(); return I.pth - (rad + (c4 ? 1.0 : avgL())); }
    if (cj == "40") { Inv I = subsetInv(true, false, true, false); int p = pathCover(); return I.f - (p + I.bb + 2) / 2 + 0.5 / (1.0 + p + I.bb); }
    if (cj == "189") { // premise maxDE <= 1+sigma, conclusion traceable
        double prem = maxDE - 1 - sigma; // want <= 0
        if (prem > 0) return 1 + prem; // premise false: holds, slack grows with premise violation
        if (hamPath()) return 0.5; return -1; }
    if (cj == "199") {
        Inv I = subsetInv(false, true, false, false);
        int kap = vertexConn();
        double prem = I.tr - 2 - kap;
        if (prem > 0) return 1 + prem;
        if (hamPath()) return 0.5; return -1; }
    return 1e9;
}

int main(int argc, char** argv) {
    cj = argv[1]; n = atoi(argv[2]); long iters = atol(argv[3]); rng.seed(atoll(argv[4]));
    int restarts = argc > 5 ? atoi(argv[5]) : 1;
    double globalBest = 1e9;
    for (int rs = 0; rs < restarts; rs++) {
        // random connected start
        double pe = 0.2 + 0.6 * (rng() % 1000) / 1000.0;
        do { for (int i = 0; i < n; i++) adj[i] = 0; for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if ((rng() % 10000) < pe * 10000) { adj[i] |= 1u << j; adj[j] |= 1u << i; } } while (!connected());
        double cur = slack(), best = cur; double T = 1.0;
        for (long it = 0; it < iters; it++) {
            int i = rng() % n, j = rng() % n; if (i == j) continue;
            adj[i] ^= 1u << j; adj[j] ^= 1u << i;
            if (!connected()) { adj[i] ^= 1u << j; adj[j] ^= 1u << i; continue; }
            double s = slack();
            if (s <= cur || exp((cur - s) / T) > (rng() % 1000000) / 1e6) { cur = s; } else { adj[i] ^= 1u << j; adj[j] ^= 1u << i; }
            if (cur < best) { best = cur; }
            if (cur < 0) {
                printf("FOUND cj=%s n=%d slack=%.4f edges:", cj.c_str(), n, cur);
                for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) if (adj[a] >> b & 1) printf(" %d-%d", a, b);
                printf("\n"); fflush(stdout); return 0;
            }
            T = max(0.02, T * 0.9995);
        }
        globalBest = min(globalBest, best);
    }
    fprintf(stderr, "cj=%s n=%d best slack=%.4f\n", cj.c_str(), n, globalBest);
}
