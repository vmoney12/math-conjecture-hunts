// Read graph6 from stdin; print graphs having no cycle whose length mod 6 is in the forbidden set.
// usage: ./cl r1 r2 ...   (residues mod 6)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 40
int n, adj[MAXN][MAXN], deg[MAXN], nb[MAXN][MAXN], bad[64], onpath[MAXN], start, found;
void dfs(int v, int len) { // path start..v of length len edges
    if (found) return;
    for (int i = 0; i < deg[v] && !found; i++) {
        int w = nb[v][i];
        if (w == start && len >= 2) { if (bad[(len + 1) % 6]) found = 1; continue; }
        if (w <= start || onpath[w]) continue;
        onpath[w] = 1; dfs(w, len + 1); onpath[w] = 0;
    }
}
int main(int argc, char **argv) {
    for (int i = 1; i < argc; i++) bad[atoi(argv[i])] = 1;
    char s[1024];
    while (fgets(s, sizeof s, stdin)) {
        int L = strlen(s); while (L && (s[L-1] == '\n' || s[L-1] == '\r')) s[--L] = 0;
        n = s[0] - 63; memset(adj, 0, sizeof adj); memset(deg, 0, sizeof deg);
        int k = 0, p = 1, bit = 5, e = 0;
        for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) {
            int x = ((s[p] - 63) >> bit) & 1; if (--bit < 0) { bit = 5; p++; }
            if (x) { adj[i][j] = adj[j][i] = 1; nb[i][deg[i]++] = j; nb[j][deg[j]++] = i; e++; }
        }
        found = 0; memset(onpath, 0, sizeof onpath);
        for (start = 0; start < n && !found; start++) { onpath[start] = 1; dfs(start, 0); onpath[start] = 0; }
        if (!found) printf("%d %s\n", e, s);
    }
}
