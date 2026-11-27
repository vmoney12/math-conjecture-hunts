// Faster version of cl: tries the forbidden lengths in increasing order, with a depth-bounded search for each.
// usage: ./cl2 r1 r2 ...   (residues mod 6); prints "e g6" for graphs with no cycle whose length mod 6 is forbidden
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 64
int n, deg[MAXN], nb[MAXN][MAXN], bad[6], onpath[MAXN], start, target, found;
void dfs(int v, int len) {
    for (int i = 0; i < deg[v] && !found; i++) {
        int w = nb[v][i];
        if (w == start) { if (len + 1 == target && len >= 2) found = 1; continue; }
        if (w <= start || onpath[w] || len + 1 >= target) continue;
        onpath[w] = 1; dfs(w, len + 1); onpath[w] = 0;
    }
}
int main(int argc, char **argv) {
    for (int i = 1; i < argc; i++) bad[atoi(argv[i])] = 1;
    char s[2048];
    while (fgets(s, sizeof s, stdin)) {
        int L = strlen(s); while (L && (s[L-1] == '\n' || s[L-1] == '\r')) s[--L] = 0;
        n = s[0] - 63; memset(deg, 0, sizeof deg);
        int p = 1, bit = 5, e = 0;
        for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) {
            int x = ((s[p] - 63) >> bit) & 1; if (--bit < 0) { bit = 5; p++; }
            if (x) { nb[i][deg[i]++] = j; nb[j][deg[j]++] = i; e++; }
        }
        found = 0; memset(onpath, 0, sizeof onpath);
        for (target = 3; target <= n && !found; target++) {
            if (!bad[target % 6]) continue;
            for (start = 0; start < n && !found; start++) { onpath[start] = 1; dfs(start, 0); onpath[start] = 0; }
        }
        if (!found) printf("%d %s\n", e, s);
    }
}
