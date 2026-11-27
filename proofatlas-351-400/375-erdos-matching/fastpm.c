/* Exhaustive search for partitions of the bit set R into t members of a family of masks
   (bitmask DFS, branching on the lowest uncovered element).  Same search as find_pms in
   emc_lazy.py, in C.  Masks keep their given order inside each lowest-bit bucket. */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
static uint64_t *bk[64]; static int bn[64];
static uint8_t *bitmap, *dead; static int mm;
static uint64_t *out; static int cnt, cap, T;
static uint64_t path[64];
static int inset(uint64_t R) { return (bitmap[R >> 3] >> (R & 7)) & 1; }
/* dead[R]: the set R is known to have no partition into members (memo; set only after the
   subtree of R was explored completely without a hit, so enumeration results are unchanged) */
static void rec(uint64_t R, int d) {
    if (cnt >= cap) return;
    if ((dead[R >> 3] >> (R & 7)) & 1) return;
    int c0 = cnt;
    if (d == T - 1) {
        if (inset(R)) { path[d] = R; memcpy(out + (size_t)cnt * T, path, T * sizeof(uint64_t)); cnt++; }
        return;
    }
    int b = __builtin_ctzll(R);
    uint64_t *L = bk[b]; int n = bn[b];
    for (int i = 0; i < n; i++) {
        uint64_t M = L[i];
        if ((M & R) == M) { path[d] = M; rec(R & ~M, d + 1); if (cnt >= cap) return; }
    }
    if (cnt == c0) dead[R >> 3] |= 1 << (R & 7);
}
/* masks: family; R: elements to cover; t: number of parts; returns number found (<= cap_) */
int find(const uint64_t *masks, int nm, int m, uint64_t R, int t, int cap_, uint64_t *out_) {
    mm = m; T = t; cap = cap_; out = out_; cnt = 0;
    bitmap = calloc(((size_t)1 << m) / 8 + 1, 1);
    dead = calloc(((size_t)1 << m) / 8 + 1, 1);
    for (int b = 0; b < 64; b++) { bn[b] = 0; bk[b] = NULL; }
    for (int i = 0; i < nm; i++) bn[__builtin_ctzll(masks[i])]++;
    for (int b = 0; b < 64; b++) if (bn[b]) bk[b] = malloc(bn[b] * sizeof(uint64_t));
    int fill[64] = {0};
    for (int i = 0; i < nm; i++) { int b = __builtin_ctzll(masks[i]); bk[b][fill[b]++] = masks[i]; bitmap[masks[i] >> 3] |= 1 << (masks[i] & 7); }
    if (t == 1) { if (inset(R)) { out[0] = R; cnt = 1; } }
    else rec(R, 0);
    for (int b = 0; b < 64; b++) free(bk[b]);
    free(bitmap); free(dead);
    return cnt;
}

/* ---- cut strengthening in C (same idea as cutmin.Lowerer, first-improvement order) ----
   A <= B (componentwise on sorted elements) iff |A & [t]| >= |B & [t]| for every prefix [t].
   D(P) = sets lying below some block of P.  A move re-splits the union of two blocks into two
   k-sets in D(P); it is taken when a removed block is no longer below any block of the new
   partition, i.e. when D strictly shrinks.  Each move shrinks D, so the loop ends. */
static int leq(uint64_t A, uint64_t B, int m) {
    uint64_t pre = 0;
    for (int t = 0; t < m; t++) {
        pre |= (uint64_t)1 << t;
        if (__builtin_popcountll(A & pre) < __builtin_popcountll(B & pre)) return 0;
    }
    return 1;
}
static int below_some(uint64_t C, const uint64_t *P, int t, int m) {
    for (int i = 0; i < t; i++) if (leq(C, P[i], m)) return 1;
    return 0;
}
int lower(uint64_t *P, int t, int m, int k) {
    int moves = 0, improved = 1;
    uint64_t Q[64];
    while (improved) {
        improved = 0;
        for (int a = 0; a < t && !improved; a++) for (int b = a + 1; b < t && !improved; b++) {
            uint64_t U = P[a] | P[b];
            int el[64], ne = 0;
            for (int i = 0; i < m; i++) if (U >> i & 1) el[ne++] = i;
            /* choose k-1 of el[1..ne-1] to join el[0] */
            int c[64]; for (int i = 0; i < k - 1; i++) c[i] = i + 1;
            while (1) {
                uint64_t C1 = (uint64_t)1 << el[0];
                for (int i = 0; i < k - 1; i++) C1 |= (uint64_t)1 << el[c[i]];
                uint64_t C2 = U & ~C1;
                if (C1 != P[a] && C1 != P[b] && below_some(C1, P, t, m) && below_some(C2, P, t, m)) {
                    for (int i = 0; i < t; i++) Q[i] = P[i];
                    Q[a] = C1; Q[b] = C2;
                    if (!below_some(P[a], Q, t, m) || !below_some(P[b], Q, t, m)) {
                        P[a] = C1; P[b] = C2; moves++; improved = 1; break;
                    }
                }
                int i = k - 2;
                while (i >= 0 && c[i] == ne - (k - 1) + i) i--;
                if (i < 0) break;
                c[i]++; for (int j = i + 1; j < k - 1; j++) c[j] = c[j - 1] + 1;
            }
        }
    }
    return moves;
}
