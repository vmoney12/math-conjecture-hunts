/* geng PRUNE hook: reject a graph as soon as three of its cycle lengths form an arithmetic progression with
   common difference 1 or 2. Having no such triple is inherited by subgraphs, so pruning intermediate graphs is safe.
   Cycles through the newest vertex are added to the cached length set of its parent (checked row by row). */
#include "gtools.h"
static setword crow[MAXN+1][MAXN]; static unsigned long long cmask[MAXN+1]; static int cvalid[MAXN+1];
static int N, onp[MAXN], adjl[MAXN][MAXN], dg[MAXN];
static unsigned long long M; static int src, stopflag;
static int hasap(unsigned long long m) {
    for (int t = 3; t + 2 < 64; t++) {
        if (((m >> t) & 1) && ((m >> (t+1)) & 1) && ((m >> (t+2)) & 1)) return 1;
        if (t + 4 < 64 && ((m >> t) & 1) && ((m >> (t+2)) & 1) && ((m >> (t+4)) & 1)) return 1;
    }
    return 0;
}
static int lim; /* only vertices < lim allowed besides src (src is the max vertex) */
static void dfs(int v, int len) {
    if (stopflag) return;
    for (int i = 0; i < dg[v]; i++) {
        int w = adjl[v][i];
        if (w == src) { if (len >= 2) { M |= 1ULL << (len + 1); if (hasap(M)) { stopflag = 1; return; } } continue; }
        if (w > lim || onp[w]) continue;
        onp[w] = 1; dfs(w, len + 1); onp[w] = 0;
        if (stopflag) return;
    }
}
/* cycle lengths of the subgraph induced on vertices 0..k-1, by adding vertices one at a time */
static int build(graph *g, int k, unsigned long long *out) {
    M = 0; stopflag = 0;
    for (int s = 2; s < k; s++) { src = s; lim = s - 1; memset(onp, 0, sizeof onp); onp[s] = 1; dfs(s, 0); if (stopflag) return 1; }
    *out = M; return 0;
}
int approne(graph *g, int n, int maxn) {
    N = n;
    for (int i = 0; i < n; i++) { dg[i] = 0; for (int j = 0; j < n; j++) if (ISELEMENT(GRAPHROW(g, i, 1), j)) adjl[i][dg[i]++] = j; }
    if (n < 3) { cvalid[n] = 0; return 0; }
    unsigned long long base; int ok = cvalid[n-1];
    if (ok) for (int i = 0; i < n - 1 && ok; i++) {
        setword r = g[i] & ALLMASK(n - 1);
        if (r != crow[n-1][i]) ok = 0;
    }
    if (ok) base = cmask[n-1];
    else { if (build(g, n - 1, &base)) return 1; }
    M = base; stopflag = 0; src = n - 1; lim = n - 2; memset(onp, 0, sizeof onp); onp[src] = 1; dfs(src, 0);
    if (stopflag) return 1;
    for (int i = 0; i < n; i++) crow[n][i] = g[i] & ALLMASK(n);
    cmask[n] = M; cvalid[n] = 1;
    return 0;
}
