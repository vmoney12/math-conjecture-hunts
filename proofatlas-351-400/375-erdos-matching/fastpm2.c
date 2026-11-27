/* Partition search for shifted families, with dominance pruning.  Same output as fastpm.c's find
   (all partitions of R into t members, up to cap), but faster on shifted families.

   Pruning.  The family G is shifted, i.e. a down-set in the componentwise order on k-sets
   (A <= B iff the j-th smallest element of A is <= the j-th smallest of B for every j).
   If X <= Y (same size, componentwise on sorted elements) and Y has a partition into members of G,
   then so does X: the order-preserving bijection phi: Y -> X has phi(y) <= y, so it maps each block
   B to a set phi(B) <= B, which is in G.  At a node R with lowest element b, suppose a block M (b in M,
   M subset of R) was tried and R \ M has no partition.  For a candidate M' <= M we get
   R \ M <= R \ M' (prefix counts), so R \ M' has no partition either, and M' can be skipped.
   Skipping only such M' loses no partition, so the enumeration is still complete.
   Candidates are tried in decreasing order of the sum of their elements (a linear extension of
   the componentwise order), so a dominating block is always tried before the blocks below it.

   dead[R]: R has no partition (set only after the subtree of R was explored completely without
   a hit; valid across calls with the same family, since |R| fixes the number of parts). */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
static uint64_t *bk[64]; static int bn[64];
static uint8_t *bitmap, *dead;
static uint64_t *out; static int cnt, cap, T;
static uint64_t path[64];
static uint64_t *failbuf; static int failmax;
static int inset(uint64_t R) { return (bitmap[R >> 3] >> (R & 7)) & 1; }
static int leqk(uint64_t A, uint64_t B) {        /* A <= B componentwise, |A| = |B| */
    while (A) { if (__builtin_ctzll(A) > __builtin_ctzll(B)) return 0; A &= A - 1; B &= B - 1; }
    return 1;
}
static int sumbits(uint64_t M) { int s = 0; while (M) { s += __builtin_ctzll(M); M &= M - 1; } return s; }
static int cmp_desc(const void *a, const void *b) {
    int sa = sumbits(*(const uint64_t *)a), sb = sumbits(*(const uint64_t *)b);
    return (sa < sb) - (sa > sb);
}
static void rec(uint64_t R, int d) {
    if (cnt >= cap) return;
    if ((dead[R >> 3] >> (R & 7)) & 1) return;
    int c0 = cnt;
    if (d == T - 1) {
        if (inset(R)) { path[d] = R; memcpy(out + (size_t)cnt * T, path, T * sizeof(uint64_t)); cnt++; }
        else dead[R >> 3] |= 1 << (R & 7);
        return;
    }
    int b = __builtin_ctzll(R);
    uint64_t *L = bk[b]; int n = bn[b];
    uint64_t *F = failbuf + (size_t)d * failmax; int nf = 0;
    for (int i = 0; i < n; i++) {
        uint64_t M = L[i];
        if ((M & R) != M) continue;
        int skip = 0;
        for (int j = 0; j < nf; j++) if (leqk(M, F[j])) { skip = 1; break; }
        if (skip) continue;
        int before = cnt;
        path[d] = M; rec(R & ~M, d + 1);
        if (cnt >= cap) return;
        if (cnt == before && nf < failmax) F[nf++] = M;
    }
    if (cnt == c0) dead[R >> 3] |= 1 << (R & 7);
}
static void setup(const uint64_t *masks, int nm, int m, int t) {
    T = t;
    bitmap = calloc(((size_t)1 << m) / 8 + 1, 1);
    dead = calloc(((size_t)1 << m) / 8 + 1, 1);
    for (int b = 0; b < 64; b++) { bn[b] = 0; bk[b] = NULL; }
    for (int i = 0; i < nm; i++) bn[__builtin_ctzll(masks[i])]++;
    for (int b = 0; b < 64; b++) if (bn[b]) bk[b] = malloc(bn[b] * sizeof(uint64_t));
    int fill[64] = {0};
    for (int i = 0; i < nm; i++) { int b = __builtin_ctzll(masks[i]); bk[b][fill[b]++] = masks[i]; bitmap[masks[i] >> 3] |= 1 << (masks[i] & 7); }
    for (int b = 0; b < 64; b++) if (bn[b]) qsort(bk[b], bn[b], sizeof(uint64_t), cmp_desc);
    failmax = 512;
    failbuf = malloc((size_t)64 * failmax * sizeof(uint64_t));
}
static void teardown(void) {
    for (int b = 0; b < 64; b++) free(bk[b]);
    free(bitmap); free(dead); free(failbuf);
}
/* Exhaustive: all partitions of R (up to cap_). */
int find(const uint64_t *masks, int nm, int m, uint64_t R, int t, int cap_, uint64_t *out_) {
    setup(masks, nm, m, t); out = out_; cnt = 0; cap = cap_;
    if (t == 1) { if (inset(R)) { out[0] = R; cnt = 1; } }
    else rec(R, 0);
    teardown();
    return cnt;
}
/* Spread version: for each top block (in the given order) up to `per` partitions of the rest of
   [m]; if none at all, an exhaustive search of [m].  One memo for the whole call. */
int find_tops(const uint64_t *masks, int nm, const uint64_t *tops, int ntops, int m, int t,
              int cap_, int per, uint64_t *out_) {
    setup(masks, nm, m, t); out = out_; cnt = 0;
    uint64_t full = (m == 64) ? ~(uint64_t)0 : (((uint64_t)1 << m) - 1);
    for (int i = 0; i < ntops && cnt < cap_; i++) {
        cap = cnt + per < cap_ ? cnt + per : cap_;
        path[0] = tops[i];
        rec(full & ~tops[i], 1);
    }
    if (cnt == 0) { cap = cap_; rec(full, 0); }
    teardown();
    return cnt;
}
