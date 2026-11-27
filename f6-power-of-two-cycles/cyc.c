// enumerate all cycles of length L in [LMIN, LMAX] in a cubic graph; output "L v0 v1 ... v_{L-1}"
#include <stdio.h>
#include <stdlib.h>
int n, adj[20000][3], LMIN, LMAX;
int path[64], onp[20000]; long long cnt[64];
FILE *out;
void dfs(int s, int x, int d) {
    // path[0..d-1], x = path[d-1]
    for (int j = 0; j < 3; j++) {
        int y = adj[x][j];
        if (y == s && d >= LMIN && d >= 3 && path[1] < path[d-1]) {
            cnt[d]++; fprintf(out, "%d", d); for (int i = 0; i < d; i++) fprintf(out, " %d", path[i]); fprintf(out, "\n");
        }
        if (y > s && !onp[y] && d < LMAX) { onp[y] = 1; path[d] = y; dfs(s, y, d + 1); onp[y] = 0; }
    }
}
int main(int argc, char **argv) {
    LMIN = atoi(argv[1]); LMAX = atoi(argv[2]); out = fopen(argv[3], "w");
    if (scanf("%d", &n) != 1) return 1;
    for (int i = 0; i < n; i++) for (int j = 0; j < 3; j++) scanf("%d", &adj[i][j]);
    for (int s = 0; s < n; s++) { onp[s] = 1; path[0] = s; dfs(s, s, 1); onp[s] = 0; }
    for (int l = 3; l <= LMAX; l++) if (cnt[l]) fprintf(stderr, "len %d: %lld cycles\n", l, cnt[l]);
    fclose(out);
}
