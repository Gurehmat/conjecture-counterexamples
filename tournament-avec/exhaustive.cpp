// Exhaustive check over all non-isomorphic tournaments (stdin: nauty `gentourng n` output,
// each line = upper triangle of the adjacency matrix row by row, '1' means i->j for i<j).
// usage: gentourng n | ./exhaustive n k
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>

int n, k;
uint32_t out_[32];

// BFS from s inside vertex set `alive`; returns eccentricity, or -1 if something is unreachable.
static int ecc(const uint32_t *adj, int s, uint32_t alive) {
    uint32_t seen = 1u << s, front = seen;
    int d = 0;
    while (seen != alive) {
        uint32_t nxt = 0;
        for (uint32_t f = front; f; f &= f - 1) nxt |= adj[__builtin_ctz(f)];
        front = nxt & alive & ~seen;
        if (!front) return -1;
        seen |= front;
        d++;
    }
    return d;
}

static bool strong(uint32_t alive) {
    for (uint32_t a = alive; a; a &= a - 1)          // every live vertex reaches every live vertex
        if (ecc(out_, __builtin_ctz(a), alive) < 0) return false;
    return true;
}

static bool kconn(uint32_t alive, int start, int left) {
    if (!strong(alive)) return false;
    if (left == 0) return true;
    for (int v = start; v < n; v++)
        if (!kconn(alive & ~(1u << v), v + 1, left - 1)) return false;
    return true;
}

int main(int argc, char **argv) {
    n = atoi(argv[1]);
    k = atoi(argv[2]);
    // conjectured bound as an eccentricity SUM: n * (n/(2k) - 1/2 + (6k-3)/n)
    int m = n / k;
    int boundSum = (n * m - n) / 2 + 6 * k - 3;
    long long total = 0, conn = 0, viol = 0, atMax = 0;
    int best = -1;
    char line[600], bestLine[600] = "";
    while (fgets(line, sizeof line, stdin)) {
        if (line[0] != '0' && line[0] != '1') continue;
        total++;
        memset(out_, 0, sizeof out_);
        int p = 0, minOut = n, minIn = n;
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++, p++)
                if (line[p] == '1') out_[i] |= 1u << j; else out_[j] |= 1u << i;
        for (int i = 0; i < n; i++) {
            int o = __builtin_popcount(out_[i]);
            if (o < minOut) minOut = o;
            if (n - 1 - o < minIn) minIn = n - 1 - o;
        }
        if (minOut < k || minIn < k) continue;
        uint32_t all = (1u << n) - 1;
        if (!kconn(all, 0, k - 1)) continue;
        conn++;
        int sum = 0;
        for (int v = 0; v < n; v++) sum += ecc(out_, v, all);
        if (sum > boundSum) viol++;
        if (sum > best) { best = sum; atMax = 1; strcpy(bestLine, line); }
        else if (sum == best) atMax++;
    }
    printf("n=%d k=%d tournaments=%lld %d-connected=%lld  max_avec=%d/%d=%.4f  conjectured=%d/%d=%.4f  violators=%lld  num_attaining_max=%lld\n",
           n, k, total, k, conn, best, n, (double)best / n, boundSum, n, (double)boundSum / n, viol, atMax);
    printf("  one maximiser (upper triangle): %s", bestLine);
}
