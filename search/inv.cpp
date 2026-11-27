// Check open WOWII (Graffiti) conjectures on graphs read as graph6 from stdin.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned int u32;
static int n;
static u32 adj[32];

bool parse_g6(const string& s) {
    if (s.empty()) return false;
    int p = 0;
    n = s[p++] - 63;
    if (n > 31) return false;
    for (int i = 0; i < n; i++) adj[i] = 0;
    int bit = 0; int k = 0; int val = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) {
        if (bit == 0) { val = s[p++] - 63; bit = 6; }
        bit--;
        if ((val >> bit) & 1) { adj[i] |= 1u << j; adj[j] |= 1u << i; }
        k++;
    }
    return true;
}

static int dist[32][32];
void bfs_all() {
    for (int s = 0; s < n; s++) {
        for (int i = 0; i < n; i++) dist[s][i] = -1;
        dist[s][s] = 0; u32 frontier = 1u << s, seen = frontier; int d = 0;
        while (frontier) {
            u32 nxt = 0;
            for (u32 f = frontier; f; f &= f - 1) nxt |= adj[__builtin_ctz(f)];
            nxt &= ~seen; d++;
            for (u32 f = nxt; f; f &= f - 1) dist[s][__builtin_ctz(f)] = d;
            seen |= nxt; frontier = nxt;
        }
    }
}

// independence number of subgraph induced on mask (simple branch)
int indep(u32 mask) {
    if (!mask) return 0;
    int v = __builtin_ctz(mask);
    u32 nb = adj[v] & mask;
    if (!nb) return 1 + indep(mask & ~(1u << v));
    // pick max degree vertex for branching
    int best = v, bd = -1;
    for (u32 m = mask; m; m &= m - 1) { int u = __builtin_ctz(m); int d = __builtin_popcount(adj[u] & mask); if (d > bd) { bd = d; best = u; } }
    if (bd == 0) return __builtin_popcount(mask);
    int a = indep(mask & ~(1u << best));
    int b = 1 + indep(mask & ~(1u << best) & ~adj[best]);
    return max(a, b);
}

int ncomp(u32 S) {
    int c = 0; u32 rem = S;
    while (rem) {
        u32 fr = rem & -rem, seen = fr;
        while (fr) { u32 nx = 0; for (u32 f = fr; f; f &= f - 1) nx |= adj[__builtin_ctz(f)]; nx &= S & ~seen; seen |= nx; fr = nx; }
        rem &= ~seen; c++;
    }
    return c;
}
int nedges(u32 S) { int e = 0; for (u32 m = S; m; m &= m - 1) e += __builtin_popcount(adj[__builtin_ctz(m)] & S); return e / 2; }
bool bipartite(u32 S) {
    u32 rem = S;
    while (rem) {
        u32 A = rem & -rem, B = 0, fr = A, seen = A; bool side = 0;
        while (fr) {
            u32 nx = 0; for (u32 f = fr; f; f &= f - 1) nx |= adj[__builtin_ctz(f)]; nx &= S;
            u32 newv = nx & ~seen;
            // nx must not intersect current side's set
            if (side == 0) { if (nx & A) return false; B |= newv; } else { if (nx & B) return false; A |= newv; }
            seen |= newv; fr = newv; side = !side;
        }
        rem &= ~seen;
    }
    return true;
}
bool isInducedPath(u32 S) {
    int k = __builtin_popcount(S); if (k == 0) return false;
    if (nedges(S) != k - 1) return false;
    for (u32 m = S; m; m &= m - 1) if (__builtin_popcount(adj[__builtin_ctz(m)] & S) > 2) return false;
    return ncomp(S) == 1;
}

// Hamiltonian path DP on subsets: ham[S] bitmask of end vertices
static vector<u32> hamEnds;
void computeHam() {
    int N = 1 << n; hamEnds.assign(N, 0);
    for (int v = 0; v < n; v++) hamEnds[1u << v] = 1u << v;
    for (int S = 1; S < N; S++) {
        u32 e = hamEnds[S]; if (!e) continue;
        for (u32 f = e; f; f &= f - 1) {
            int v = __builtin_ctz(f);
            u32 ext = adj[v] & ~S;
            for (u32 g = ext; g; g &= g - 1) { int w = __builtin_ctz(g); hamEnds[S | (1u << w)] |= 1u << w; }
        }
    }
}
int pathCover() {
    int N = 1 << n; vector<int> cov(N, 99); cov[0] = 0;
    for (int S = 1; S < N; S++) {
        int low = S & -S; int rest = S ^ low;
        // enumerate T subset containing low: T = low | sub, sub subset of rest
        for (int sub = rest;; sub = (sub - 1) & rest) {
            int T = low | sub;
            if (hamEnds[T]) cov[S] = min(cov[S], 1 + cov[S ^ T]);
            if (sub == 0) break;
        }
    }
    return cov[N - 1];
}

int vertexConn() {
    if (n <= 1) return 0;
    // min |S| with G-S disconnected (and G-S nonempty with >=2 vertices); complete graph: n-1
    u32 all = (n == 32) ? ~0u : ((1u << n) - 1);
    int best = n - 1;
    for (u32 S = 0; S < (1u << n); S++) {
        int k = __builtin_popcount(S); if (k >= best) continue;
        u32 R = all & ~S; if (__builtin_popcount(R) < 2) continue;
        if (ncomp(R) > 1) best = k;
    }
    return best;
}

int residueHH() {
    vector<int> d; for (int i = 0; i < n; i++) d.push_back(__builtin_popcount(adj[i]));
    sort(d.rbegin(), d.rend());
    while (!d.empty()) {
        if (d[0] == 0) return d.size();
        int x = d[0]; d.erase(d.begin());
        for (int i = 0; i < x && i < (int)d.size(); i++) d[i] = max(0, d[i] - 1);
        sort(d.rbegin(), d.rend());
    }
    return 0;
}

bool hasC4() {
    for (int a = 0; a < n; a++) for (int c = a + 1; c < n; c++) {
        if (__builtin_popcount(adj[a] & adj[c] & ~(1u<<a) & ~(1u<<c)) >= 2) return true;
    }
    return false;
}

int main(int argc, char** argv) {
    string line; long long cnt = 0;
    long long viol[20] = {0};
    bool needP = true;
    while (getline(cin, line)) {
        if (!parse_g6(line)) continue;
        cnt++;
        bfs_all();
        int N = 1 << n; u32 all = (1u << n) - 1;
        vector<int> ecc(n); int rad = 1e9, diam = 0; double sumEcc = 0;
        vector<int> de(n);
        for (int v = 0; v < n; v++) { int e = 0, c = 0; for (int w = 0; w < n; w++) { e = max(e, dist[v][w]); if (dist[v][w] % 2 == 0) c++; } ecc[v] = e; rad = min(rad, e); diam = max(diam, e); sumEcc += e; de[v] = c; }
        int maxDE = *max_element(de.begin(), de.end()), minDE = *min_element(de.begin(), de.end());
        vector<int> lv(n); int maxL = 0; double sumL = 0;
        for (int v = 0; v < n; v++) { lv[v] = indep(adj[v]); maxL = max(maxL, lv[v]); sumL += lv[v]; }
        double avgL = sumL / n, avgEcc = sumEcc / n;
        int alpha = indep(all);
        vector<int> degs(n); int delta = 99; for (int v = 0; v < n; v++) { degs[v] = __builtin_popcount(adj[v]); delta = min(delta, degs[v]); }
        vector<int> sd = degs; sort(sd.begin(), sd.end()); int sigma = n >= 2 ? sd[1] : 0;
        // subset invariants
        int f = 0, tr = 0, bb = 0, pth = 0;
        for (u32 S = 1; S < (u32)N; S++) {
            int k = __builtin_popcount(S);
            if (k <= f && k <= tr && k <= bb && k <= pth) continue;
            int e = nedges(S);
            int c = -1;
            if (k > f || k > tr) { c = ncomp(S); if (e == k - c) { f = max(f, k); if (c == 1) tr = max(tr, k); } }
            if (k > pth && e == k - 1) { if (isInducedPath(S)) pth = k; }
            if (k > bb) { if (bipartite(S)) bb = k; }
        }
        computeHam();
        bool hamPath = false; for (int v = 0; v < n; v++) if (hamEnds[all] ) { hamPath = true; break; }
        int p = -1;
        bool c4 = hasC4();
        int resid = residueHH();
        if (argc>1) printf("D %s rad=%d diam=%d avgEcc=%.4f maxDE=%d minDE=%d maxL=%d avgL=%.4f alpha=%d delta=%d sigma=%d f=%d tree=%d b=%d path=%d ham=%d c4=%d res=%d kappa=%d p=%d\n", line.c_str(), rad, diam, avgEcc, maxDE, minDE, maxL, avgL, alpha, delta, sigma, f, tr, bb, pth, hamPath, c4, resid, vertexConn(), hamPath?1:pathCover());
        // 133: rad + l^{cC4} <= path
        double lhs133 = rad + (c4 ? 1.0 : avgL);
        if (lhs133 > pth + 1e-9) { viol[0]++; printf("V133 %s n=%d rad=%d avgL=%.4f C4=%d path=%d\n", line.c_str(), n, rad, avgL, c4, pth); }
        // 189
        if (maxDE <= 1 + sigma && !hamPath) { viol[1]++; printf("V189 %s n=%d maxDE=%d sigma=%d\n", line.c_str(), n, maxDE, sigma); }
        // 199
        int kap = -1;
        if (!hamPath) { kap = vertexConn(); if (tr - 2 <= kap) { viol[2]++; printf("V199 %s n=%d tree=%d kappa=%d\n", line.c_str(), n, tr, kap); } }
        // 40: ceil((p+b+1)/2) <= f
        {
            // need p <= 2f - b - 1. p>=1. Compute p only if hamPath false.
            int pp = hamPath ? 1 : pathCover(); p = pp;
            int need = (pp + bb + 1 + 1) / 2; // ceil((pp+bb+1)/2)
            if (need > f) { viol[3]++; printf("V40 %s n=%d p=%d b=%d f=%d\n", line.c_str(), n, pp, bb, f); }
        }
        // 61: residue + ceil(diam/3) <= f
        if (resid + (diam + 2) / 3 > f) { viol[4]++; printf("V61 %s n=%d res=%d diam=%d f=%d\n", line.c_str(), n, resid, diam, f); }
        // 72: ceil(avgEcc + maxL/3) <= tree  (Lean reading)
        { double x = avgEcc + maxL / 3.0; long long c = (long long)ceil(x - 1e-9); if (c > tr) { viol[5]++; printf("V72 %s n=%d avgEcc=%.4f maxL=%d tree=%d\n", line.c_str(), n, avgEcc, maxL, tr); } }
        // 72 alt: ceil((avgEcc + maxL)/3) <= tree
        { double x = (avgEcc + maxL) / 3.0; long long c = (long long)ceil(x - 1e-9); if (c > tr) { viol[6]++; printf("V72alt %s\n", line.c_str()); } }
        // 84: 2 rad / delta <= tree
        if (2.0 * rad / delta > tr + 1e-9) { viol[7]++; printf("V84 %s n=%d rad=%d delta=%d tree=%d\n", line.c_str(), n, rad, delta, tr); }
        // 96: alpha <= 1 + minDE*(maxL-1)
        if (alpha > 1 + (long long)minDE * (maxL - 1)) { viol[8]++; printf("V96 %s n=%d alpha=%d minDE=%d maxL=%d\n", line.c_str(), n, alpha, minDE, maxL); }
        // margins: track tightness for each conj (min slack) -> print per-conj min slack at end
        static double slack[10] = {1e9,1e9,1e9,1e9,1e9,1e9,1e9,1e9,1e9,1e9};
        static string slackG[10];
        auto upd = [&](int i, double s) { if (s < slack[i]) { slack[i] = s; slackG[i] = line; } };
        upd(0, pth - lhs133);
        upd(3, f - (p + bb + 2) / 2);
        upd(4, f - (resid + (diam + 2) / 3));
        upd(5, tr - ceil(avgEcc + maxL / 3.0 - 1e-9));
        upd(7, tr - 2.0 * rad / delta);
        upd(8, 1 + (double)minDE * (maxL - 1) - alpha);
        if (cin.peek() == EOF) {
            for (int i = 0; i < 10; i++) if (slack[i] < 1e8) fprintf(stderr, "minslack[%d]=%.4f at %s\n", i, slack[i], slackG[i].c_str());
        }
    }
    fprintf(stderr, "graphs=%lld viol: 133:%lld 189:%lld 199:%lld 40:%lld 61:%lld 72:%lld 72alt:%lld 84:%lld 96:%lld\n", cnt, viol[0], viol[1], viol[2], viol[3], viol[4], viol[5], viol[6], viol[7], viol[8]);
}
