// For each graph6 on stdin: find cycle lengths in increasing order and stop as soon as three of them form an
// arithmetic progression with common difference 1 or 2. Print graphs with no such triple, with their cycle lengths.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 64
int n, deg[MAXN], nb[MAXN][MAXN], onpath[MAXN], start, target, found;
void dfs(int v, int len) {
    for (int i = 0; i < deg[v] && !found; i++) {
        int w = nb[v][i];
        if (w == start) { if (len + 1 == target && len >= 2) found = 1; continue; }
        if (w <= start || onpath[w] || len + 1 >= target) continue;
        onpath[w] = 1; dfs(w, len + 1); onpath[w] = 0;
    }
}
int main(void) {
    char s[4096]; long cnt = 0, out = 0;
    while (fgets(s, sizeof s, stdin)) {
        int L = strlen(s); while (L && (s[L-1] == '\n' || s[L-1] == '\r')) s[--L] = 0;
        n = s[0] - 63; memset(deg, 0, sizeof deg);
        int p = 1, bit = 5;
        for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) {
            int x = ((s[p] - 63) >> bit) & 1; if (--bit < 0) { bit = 5; p++; }
            if (x) { nb[i][deg[i]++] = j; nb[j][deg[j]++] = i; }
        }
        int has[MAXN + 1] = {0}, ap = 0; cnt++;
        for (target = 3; target <= n && !ap; target++) {
            found = 0; memset(onpath, 0, sizeof onpath);
            for (start = 0; start < n && !found; start++) { onpath[start] = 1; dfs(start, 0); onpath[start] = 0; }
            if (!found) continue;
            has[target] = 1;
            int t = target;
            if (t >= 5 && has[t-1] && has[t-2]) ap = 1;
            if (t >= 7 && has[t-2] && has[t-4]) ap = 1;
        }
        if (!ap) { out++; printf("%s :", s); for (int t = 3; t <= n; t++) if (has[t]) printf(" %d", t); printf("\n"); fflush(stdout); }
    }
    fprintf(stderr, "checked %ld, printed %ld\n", cnt, out);
}
