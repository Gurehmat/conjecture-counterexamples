// Implementation B for arXiv:2610.35970. No libraries, shares no code with tourn.py.
// Reads an arc-list file ("u v" meaning u->v, '#' comments) and reports:
//   tournament?, vertex connectivity >= k (brute-force deletion, bitmask reachability), avec (Floyd-Warshall).
// usage: node verify_b.js <k> <arcfile> [<arcfile> ...]
const fs = require('fs');

function gcd(a, b) { return b ? gcd(b, a % b) : a; }

function load(path) {
  const arcs = fs.readFileSync(path, 'utf8').split(/\r?\n/)
    .filter(l => l.trim() && !l.startsWith('#'))
    .map(l => l.trim().split(/\s+/).map(Number));
  const n = Math.max(...arcs.flat()) + 1;
  const A = Array.from({ length: n }, () => new Array(n).fill(false));
  for (const [u, v] of arcs) A[u][v] = true;
  return { n, A, m: arcs.length };
}

function isTournament({ n, A, m }) {
  if (m !== n * (n - 1) / 2) return false;
  for (let i = 0; i < n; i++) {
    if (A[i][i]) return false;
    for (let j = i + 1; j < n; j++) if (A[i][j] === A[j][i]) return false;
  }
  return true;
}

function avec({ n, A }) {
  const d = A.map((row, i) => row.map((x, j) => (i === j ? 0 : x ? 1 : Infinity)));
  for (let w = 0; w < n; w++)
    for (let i = 0; i < n; i++)
      for (let j = 0; j < n; j++)
        if (d[i][w] + d[w][j] < d[i][j]) d[i][j] = d[i][w] + d[w][j];
  let sum = 0;
  for (let i = 0; i < n; i++) sum += Math.max(...d[i]);
  const g = gcd(sum, n);
  return { sum, text: `${sum / g}/${n / g} = ${(sum / n).toFixed(6)}`, eccs: d.map(r => Math.max(...r)) };
}

// strong after deleting the vertex set `dead`?  DFS forwards and backwards from one live vertex.
function strong({ n, A }, dead) {
  let s = 0;
  while (dead.has(s)) s++;
  for (const rev of [false, true]) {
    const seen = new Set([s]), stack = [s];
    while (stack.length) {
      const x = stack.pop();
      for (let y = 0; y < n; y++)
        if (!dead.has(y) && !seen.has(y) && (rev ? A[y][x] : A[x][y])) { seen.add(y); stack.push(y); }
    }
    if (seen.size !== n - dead.size) return false;
  }
  return true;
}

function kConnected(G, k) {
  let checked = 0;
  const rec = (start, dead) => {
    checked++;
    if (!strong(G, dead)) return false;
    if (dead.size === k - 1) return true;
    for (let v = start; v < G.n; v++) {
      dead.add(v);
      const ok = rec(v + 1, dead);
      dead.delete(v);
      if (!ok) return false;
    }
    return true;
  };
  return { ok: rec(0, new Set()), checked };
}

const k = Number(process.argv[2]);
for (const f of process.argv.slice(3)) {
  const G = load(f), a = avec(G), c = kConnected(G, k);
  console.log(`[B] ${f}: n=${G.n} arcs=${G.m} tournament=${isTournament(G)} ${k}-connected=${c.ok} (${c.checked} deletion sets) ` +
    `ecc=[${a.eccs}] avec=${a.text}`);
}
