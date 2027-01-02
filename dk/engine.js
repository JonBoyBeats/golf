/* PGA DraftKings engine: the locked process (data/research/dk_exam/LOCKED.md) in the browser.
   Runs inside a worker. Golfers g: {sal, proj, own (0-1), cut (0-1), call: ""|core|piece|under, out, lock}. Lineups are 6 indexes, ascending. */
function GolfEngine(post) {
  "use strict";
  var K = 6, CAP = 50000, SD = 2.72, WEEK = 0.55, WAVE = 0.18, SLOPE = 2.55, NOISE = 4.6, CALL_PTS = 6;
  var FIN = [[1, 30], [2, 20], [3, 18], [4, 16], [5, 14], [6, 12], [7, 10], [8, 9], [9, 8], [10, 7], [15, 6], [20, 5], [25, 4], [30, 3], [40, 2], [50, 1]];
  var finPts = new Float64Array(400); (function () { var p = 0; FIN.forEach(function (f) { for (var r = p + 1; r <= f[0]; r++) finPts[r] = f[1]; p = f[0]; }); })();
  /* One round (showdown): rule {one: true, early: [golfer tees off in the early half: true / false / null]}. Points fit on 80,000 rounds, 2020 to 2024
     (data/research/showdown): 3.7 points a stroke of skill, one golfer's spread 10.9, no cut. U scales the bank's settings, which were tuned on four-round points. */
  var ONE = { base: 33, slope: 3.7, sd: 10.8, wave: 0.39 }, U = 1;
  function setRule(rule) { U = rule && rule.one ? 0.4 : 1; }
  var seed = 1;
  function rnd() { seed = seed + 0x6D2B79F5 | 0; var t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }
  var spare = null;
  function norm() { if (spare !== null) { var z = spare; spare = null; return z; } var u, v, s; do { u = 2 * rnd() - 1; v = 2 * rnd() - 1; s = u * u + v * v; } while (s >= 1 || s === 0); var m = Math.sqrt(-2 * Math.log(s) / s); spare = v * m; return u * m; }
  function setSeed(s) { seed = s | 0; spare = null; }
  function probit(p) {      // inverse normal (Acklam)
    p = Math.min(0.995, Math.max(0.005, p));
    var a = [-39.69683028665376, 220.9460984245205, -275.9285104469687, 138.357751867269, -30.66479806614716, 2.506628277459239], b = [-54.47609879822406, 161.5858368580409, -155.6989798598866, 66.80131188771972, -13.28068155288572],
      c = [-0.007784894002430293, -0.3223964580411365, -2.400758277161838, -2.549732539343734, 4.374664141464968, 2.938163982698783], d = [0.007784695709041462, 0.3224671290700398, 2.445134137142996, 3.754408661907416], q, r;
    if (p < 0.02425) { q = Math.sqrt(-2 * Math.log(p)); return (((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1); }
    if (p > 1 - 0.02425) return -probit(1 - p);
    q = p - 0.5; r = q * q; return (((((a[0] * r + a[1]) * r + a[2]) * r + a[3]) * r + a[4]) * r + a[5]) * q / (((((b[0] * r + b[1]) * r + b[2]) * r + b[3]) * r + b[4]) * r + 1);
  }
  /* N simulated tournaments. rule: {after: 2 | 3 | 0 (no cut), line: golfers through}. Returns points (N x n). */
  function points(x, N, rule) {
    if (rule.one) { var m1 = x.length, Q = new Float32Array(N * m1), E = rule.early || []; for (var s0 = 0; s0 < N; s0++) { var d1 = norm() * ONE.wave; for (var j0 = 0; j0 < m1; j0++) Q[s0 * m1 + j0] = ONE.base + ONE.slope * (x[j0] + (E[j0] == null ? 0 : E[j0] ? d1 : -d1)) + norm() * ONE.sd; } return Q; }
    var n = x.length, P = new Float32Array(N * n), a = new Float64Array(n), b = new Float64Array(n), sk = new Float64Array(n), R1 = rule.after || 2, R2 = 4 - R1, cutOn = !!rule.after && rule.line < n, sorted = new Float64Array(n), s1 = SD * Math.sqrt(R1), s2 = SD * Math.sqrt(R2), ord = [];
    for (var s = 0; s < N; s++) {
      var d = norm() * WAVE, j, m = -1e9;
      for (j = 0; j < n; j++) { sk[j] = x[j] + norm() * WEEK; a[j] = sk[j] * R1 + (rnd() < 0.5 ? d : -d) * R1 + norm() * s1; }
      if (cutOn) { sorted.set(a); sorted.sort(); m = sorted[n - 1 - rule.line]; }
      ord.length = 0;
      for (j = 0; j < n; j++) {
        if (a[j] > m) { b[j] = a[j] + sk[j] * R2 + norm() * s2; ord.push(j); P[s * n + j] = 59.5 + SLOPE * b[j] + norm() * NOISE * 1.41421356; }
        else P[s * n + j] = 16.65 * R1 + SLOPE * a[j] + norm() * NOISE * Math.sqrt(R1 / 2);
      }
      ord.sort(function (p, q) { return b[q] - b[p]; });
      for (j = 0; j < ord.length && j < 50; j++) P[s * n + ord[j]] += finPts[j + 1];
    }
    return P;
  }
  function wmean(v, w) { var t = 0, k = 0; for (var i = 0; i < v.length; i++) { t += v[i] * w[i]; k += w[i]; } return t / k; }
  /* Each golfer's strength in strokes, from the cut odds, moved so his simulated average matches his projection. */
  function strength(G, rule) {
    var n = G.length, x = G.map(function (g) { return rule.one ? g.proj / ONE.slope : rule.after ? 2.10 * probit(g.cut) : g.proj / 11; }), mx = x.reduce(function (t, v) { return t + v; }, 0) / n, i, pass;
    x = x.map(function (v) { return v - mx; }); var w = G.map(function (g) { return Math.sqrt(Math.max(g.own, 0.0005)); });
    for (pass = 0; pass < 2; pass++) {
      var P = points(x, 1200, rule), m = new Float64Array(n); for (i = 0; i < P.length; i++) m[i % n] += P[i] / 1200;
      var sx = 0, sy = 0, sxy = 0, sxx = 0; for (i = 0; i < n; i++) { sx += x[i]; sy += m[i]; } sx /= n; sy /= n; for (i = 0; i < n; i++) { sxy += (x[i] - sx) * (m[i] - sy); sxx += (x[i] - sx) * (x[i] - sx); }
      var sl = Math.max(rule.one ? 2 : 4, sxy / Math.max(sxx, 1e-9)), pm = wmean(G.map(function (g) { return g.proj; }), w), mm = wmean(m, w);
      x = x.map(function (v, k) { return v + ((G[k].proj - pm) - (m[k] - mm)) / sl; });
    }
    return Float64Array.from(x);
  }
  /* Draw golfers one at a time by weight, no repeats, locks first. cum must be the running total of w. */
  function pick6(cum, tot, locks, out) {
    var k = 0, i; for (i = 0; i < locks.length; i++) out[k++] = locks[i];
    for (var guard = 0; k < K && guard < 400; guard++) {
      var u = rnd() * tot, lo = 0, hi = cum.length - 1; while (lo < hi) { var mid = lo + hi >> 1; if (cum[mid] > u) hi = mid; else lo = mid + 1; }
      for (i = 0; i < k; i++) if (out[i] === lo) break; if (i === k) out[k++] = lo;
    }
    return k === K;
  }
  function tilt(w, sal, total, cum) {      // lean the chances by salary until a random lineup costs about `total`; fills cum, returns its total
    var n = w.length, lo = -6, hi = 6, i, m, t, c, e;
    for (var k = 0; k < 20; k++) { m = (lo + hi) / 2; t = 0; c = 0; for (i = 0; i < n; i++) { e = w[i] * Math.exp(m * (sal[i] - 7500) / 1000); t += e; c += e * sal[i]; } if (c / t * K > total) hi = m; else lo = m; }
    t = 0; for (i = 0; i < n; i++) { t += w[i] * Math.exp(m * (sal[i] - 7500) / 1000); cum[i] = t; } return t;
  }
  function key(l) { var t = 0; for (var i = 0; i < K; i++) t = t * 400 + l[i]; return t; }
  function sort6(l) { for (var i = 1; i < K; i++) { var v = l[i], j = i - 1; while (j >= 0 && l[j] > v) { l[j + 1] = l[j]; j--; } l[j + 1] = v; } }
  /* One layer: `per` lineups from each scenario until `want` new ones are in. scen(i) gives a log weight per golfer. */
  function layer(st, want, tag, scen, per, cand, lo, total, best) {
    var G = st.G, n = G.length, w = new Float64Array(n), cum = new Float64Array(n), tmp = new Int16Array(K), got = 0, i, j, c;
    for (var s = 0; got < want && s < 60000; s++) {
      var v = scen(s), mx = -1e9; for (i = 0; i < n; i++) if (st.ok[i] && v[i] > mx) mx = v[i];
      for (i = 0; i < n; i++) w[i] = st.ok[i] ? Math.exp(v[i] - mx) : 0;
      var tot = tilt(w, st.sal, total, cum), pool = [];
      for (c = 0; c < cand && (best || pool.length < per); c++) {
        if (!pick6(cum, tot, st.locks, tmp)) continue; var sal = 0, z = 0; for (j = 0; j < K; j++) { sal += st.sal[tmp[j]]; z += v[tmp[j]]; }
        if (sal < lo || sal > CAP) continue; pool.push([z, Int16Array.from(tmp)]);
      }
      if (best) pool.sort(function (a, b) { return b[0] - a[0]; });
      for (j = 0; j < pool.length && j < per && got < want; j++) { var l = pool[j][1]; sort6(l); var k = key(l); if (st.seen.has(k)) continue; st.seen.add(k); st.L.push(l); st.tag.push(tag); got++; }
      if (s % 50 === 49) post({ type: "progress", text: "Bank " + st.L.length.toLocaleString("en-US") + " of " + st.N.toLocaleString("en-US"), frac: st.L.length / st.N });
    }
    return got;
  }
  function prep(G) { var ok = G.map(function (g) { return !g.out && g.proj > 0 && g.sal > 0; }); return { G: G, ok: ok, sal: G.map(function (g) { return g.sal; }), locks: G.reduce(function (a, g, i) { if (g.lock && ok[i]) a.push(i); return a; }, []) }; }
  function bonus(g) { return g.call === "core" ? CALL_PTS * U : 0; }
  /* The layered bank: half tournaments played out from projected ownership leaning to golfers we like more than their price, a third from
     our own numbers, a twelfth each with a popular golfer missing and with two or three studs missing. */
  function bank(G, N, minSal, rule, sd) {
    setSeed(sd); setRule(rule); var st = prep(G), n = G.length, i, x = strength(G, rule); st.L = []; st.tag = []; st.seen = new Set(); st.N = N;
    var own = G.map(function (g) { return Math.min(0.9, Math.max(0.0003, g.own)); }), pj = G.map(function (g) { return g.proj + bonus(g); });
    var w = own.map(Math.sqrt), sw = 0, ms = 0, mp = 0, sxy = 0, sxx = 0; for (i = 0; i < n; i++) { sw += own[i]; ms += own[i] * st.sal[i]; mp += own[i] * pj[i]; } ms /= sw; mp /= sw; for (i = 0; i < n; i++) { sxy += own[i] * (st.sal[i] - ms) * (pj[i] - mp); sxx += own[i] * (st.sal[i] - ms) * (st.sal[i] - ms); }
    var b = sxx ? sxy / sxx : 0, lean = own.map(function (o, k) { return Math.log(o / (1 - o)) + (pj[k] - mp - b * (st.sal[k] - ms)) / (10 * U); }), V = new Float64Array(n);
    var NS = 2600, W = points(x, NS, rule), mu = new Float64Array(n); for (i = 0; i < W.length; i++) mu[i % n] += W[i] / NS;
    var n1 = Math.round(N / 2), n2 = Math.round(N / 3), n3 = Math.round(N / 12), n4 = N - n1 - n2 - n3, lo = Math.max(minSal, 0);
    layer(st, n1, 0, function (s) { var o = (s % NS) * n; for (var k = 0; k < n; k++) V[k] = lean[k] + (W[o + k] - mu[k]) / (60 * U); return V; }, 10, 80, lo, 49700, false);
    layer(st, n2, 1, function (s) { var o = ((s * 7 + 3) % NS) * n; for (var k = 0; k < n; k++) V[k] = (pj[k] + 0.25 * (W[o + k] - mu[k])) / (4 * U); return V; }, 5, 60, Math.max(lo, Math.min(48500, lo + 200)), 49600, true);
    var idx = G.map(function (_, k) { return k; }).filter(function (k) { return st.ok[k] && !G[k].lock; }), pop = idx.slice().sort(function (a, c) { return own[c] - own[a]; }).slice(0, 8), studs = idx.slice().sort(function (a, c) { return x[c] - x[a]; }).slice(0, 6);
    function missing(list, k) { var left = list.slice(), out = []; while (k-- && left.length) { var t = left.reduce(function (q, j) { return q + 1 - G[j].cut + 0.02; }, 0), u = rnd() * t, j = 0; while (j < left.length - 1 && (u -= 1 - G[left[j]].cut + 0.02) > 0) j++; out.push(left.splice(j, 1)[0]); } return out; }
    function gone(list, k) { V.set(lean); missing(list, k).forEach(function (j) { V[j] -= 40; }); return V; }
    layer(st, n3, 2, function () { return gone(pop, 1); }, 15, 90, lo, 49700, false);
    layer(st, n4, 3, function () { return gone(studs, rnd() < 0.5 ? 2 : 3); }, 15, 90, lo, 49700, false);
    return { L: flat(st.L), tag: Uint8Array.from(st.tag), count: st.L.length };
  }
  function flat(L) { var o = new Int16Array(L.length * K); L.forEach(function (l, i) { o.set(l, i * K); }); return o; }
  function ranks(v) { var n = v.length, o = new Uint32Array(n), r = new Float64Array(n), i; for (i = 0; i < n; i++) o[i] = i; o.sort(function (a, b) { return v[a] - v[b]; }); for (i = 0; i < n; i++) r[o[i]] = i / n; return r; }
  function order(G, L) {      // projection rank and six-of-six rank, averaged; best first. One round has no cut: projection alone
    var m = L.length / K, p = new Float64Array(m), c = new Float64Array(m), lc = G.map(function (g) { return Math.log(Math.max(0.02, g.cut)); }), pj = G.map(function (g) { return g.proj + bonus(g); }), i, j, g;
    for (i = 0; i < m; i++) for (j = 0; j < K; j++) { g = L[i * K + j]; p[i] += pj[g]; c[i] += lc[g]; }
    var a = ranks(p), b = U < 1 ? a : ranks(c), o = []; for (i = 0; i < m; i++) o.push(i); o.sort(function (q, r) { return a[r] + b[r] - a[q] - b[q] || p[r] - p[q]; }); return o;
  }
  /* The simulated field: legal lineups weighted until every golfer's ownership and the average salary spent both match. */
  function field(G, M) {
    var n = G.length, sal = G.map(function (g) { return g.sal; }), ok = G.map(function (g) { return !g.out && g.sal > 0; }), own = G.map(function (g, i) { return ok[i] ? Math.max(0.0001, g.own) : 0; }), t = own.reduce(function (a, b) { return a + b; }, 0), i, j, s; own = own.map(function (o) { return Math.min(0.97, o * K / t); });
    var target = Math.min(49850, own.reduce(function (a, o, k) { return a + o * sal[k]; }, 0)), w = Float64Array.from(own, function (o) { return o / (1 - o); }), cum = new Float64Array(n), L = [], tmp = new Int16Array(K), POOL = 16000, star = 0;
    for (i = 1; i < n; i++) if (own[i] > own[star]) star = i;
    function draw(w, tot, locks, want) { for (var c = 0, tries = 0; c < want && tries < want * 60; tries++) { if (!pick6(cum, tot, locks, tmp)) continue; s = 0; for (j = 0; j < K; j++) s += sal[tmp[j]]; if (s >= 46500 && s <= CAP) { L.push(Int16Array.from(tmp)); c++; } } }
    if (own[star] > 0.25) {      // a big favorite: draw lineups with him and without him separately, so there are plenty of both
      var v0 = w[star], a0 = Math.min(0.9, own[star]); w[star] = 0; draw(w, tilt(w, sal, (target - sal[star]) * K / (K - 1), cum), [star], Math.round(POOL * a0)); draw(w, tilt(w, sal, target, cum), [], Math.round(POOL * (1 - a0))); w[star] = v0;
    } else draw(w, tilt(w, sal, target, cum), [], POOL);
    var m = L.length, g = new Float64Array(n), c = new Float64Array(n), p = new Float64Array(m).fill(1 / m), S = L.map(function (l) { var q = 0; for (var k = 0; k < K; k++) q += sal[l[k]]; return (q - 49800) / 1000; }), u = 0, step = 0.6, best = 9, keep = p;
    for (var it = 0; it < 60; it++) {
      c.fill(0); var ms = 0; for (i = 0; i < m; i++) { ms += p[i] * S[i]; for (j = 0; j < K; j++) c[L[i][j]] += p[i]; }
      var miss = 0; for (i = 0; i < n; i++) miss = Math.max(miss, Math.abs(c[i] - own[i])); if (miss < best) { best = miss; keep = p; } else if (it > 10) step = Math.max(0.08, step * 0.9);
      for (i = 0; i < n; i++) if (own[i] > 0) g[i] += step * Math.log((own[i] + 0.0005) / (c[i] + 0.0005));
      var q = new Float64Array(m), mx = -1e9, z = 0; for (i = 0; i < m; i++) { var v = 0; for (j = 0; j < K; j++) v += g[L[i][j]]; q[i] = v; if (v > mx) mx = v; } for (i = 0; i < m; i++) { q[i] = Math.exp(q[i] - mx); z += q[i]; } for (i = 0; i < m; i++) q[i] /= z; p = q;
    }
    var cu = new Float64Array(m), a = 0; for (i = 0; i < m; i++) { a += keep[i]; cu[i] = a; } var F = new Int16Array(M * K);
    for (i = 0; i < M; i++) { var r = rnd() * a, lo = 0, hi = m - 1; while (lo < hi) { var mid = lo + hi >> 1; if (cu[mid] > r) hi = mid; else lo = mid + 1; } F.set(L[lo], i * K); }
    return { F: F, miss: best };
  }
  /* Cut: order the bank, keep the best `keep` plus enough of every tagged golfer, and sim the kept against the field for the two odds columns. */
  function cut(G, L, tag, keep, nights, rule, sd) {
    setSeed(sd + 17); setRule(rule); var o = order(G, L), ok = prep(G), m = [], i, j, seen = new Set(), deep = Math.max(keep, 5000);      // the ten walks deeper than the kept set, as tested
    o = o.filter(function (b) { for (var k = 0; k < K; k++) if (!ok.ok[L[b * K + k]]) return false; return ok.locks.every(function (x) { for (var q = 0; q < K; q++) if (L[b * K + q] === x) return true; return false; }); });
    o.slice(0, deep).forEach(function (b) { m.push(b); seen.add(b); });
    G.forEach(function (g, x) { if (g.call !== "core" && g.call !== "piece") return; var c = 0; for (i = 0; i < o.length && c < 120; i++) { var b = o[i], has = false; for (j = 0; j < K; j++) if (L[b * K + j] === x) has = true; if (!has) continue; c++; if (!seen.has(b)) { m.push(b); seen.add(b); } } });
    var cores = []; G.forEach(function (g, x) { if (g.call === "core") cores.push(x); });
    if (cores.length) { var kinds = []; for (i = 0; i <= K; i++) kinds.push(0); for (i = 0; i < o.length; i++) { var cb = o[i], cn = 0; for (j = 0; j < K; j++) if (cores.indexOf(L[cb * K + j]) >= 0) cn++; if (kinds[cn]++ < 900 && !seen.has(cb)) { m.push(cb); seen.add(cb); } } }      // room to spread the cores out: the best lineups holding none, one, two...
    post({ type: "progress", text: "Building the field", frac: 0.1 });
    var fl = field(G, 3000), x = strength(G, rule), n = G.length, KL = new Int16Array(m.length * K), T = new Uint8Array(m.length); m.forEach(function (b, k) { for (var q = 0; q < K; q++) KL[k * K + q] = L[b * K + q]; T[k] = tag[b]; });
    var t10 = new Float64Array(m.length), t1 = new Float64Array(m.length), done = 0, FS = new Float32Array(3000);
    while (done < nights) {
      var B = Math.min(200, nights - done), P = points(x, B, rule);
      for (var s = 0; s < B; s++) { var at = s * n, z; for (i = 0; i < 3000; i++) { z = 0; for (j = 0; j < K; j++) z += P[at + fl.F[i * K + j]]; FS[i] = z; } FS.sort(); var l10 = FS[2700], l1 = FS[2970]; for (i = 0; i < m.length; i++) { z = 0; for (j = 0; j < K; j++) z += P[at + KL[i * K + j]]; if (z > l10) { t10[i]++; if (z > l1) t1[i]++; } } }
      done += B; post({ type: "progress", text: "Simulating " + done.toLocaleString("en-US") + " of " + nights.toLocaleString("en-US") + " tournaments", frac: 0.15 + 0.85 * done / nights });
    }
    return { L: KL, tag: T, t10: t10.map(function (v) { return v / nights; }), t1: t1.map(function (v) { return v / nights; }), miss: fl.miss, from: L.length / K, keep: Math.min(keep, o.length) };
  }
  /* COST: Nat = his share of the best 500 from a free draw (no calls). Worth = the best lineup with him less the best without him. */
  function cost(G, minSal, rule, sd) {
    var H = G.map(function (g) { return { sal: g.sal, proj: g.proj, own: g.own, cut: g.cut, out: g.reallyOut, call: "", lock: false }; }), B = bank(H, 9000, minSal, rule, sd + 5), o = order(H, B.L).slice(0, 500), n = G.length, nat = new Float64Array(n), worth = [], i, j, k, s, S = CAP / 100;
    o.forEach(function (b) { for (j = 0; j < K; j++) nat[B.L[b * K + j]] += 1 / o.length; });
    post({ type: "progress", text: "Worth", frac: 0.9 });
    for (var g = 0; g < n; g++) {
      if (H[g].out || !(H[g].proj > 0)) { worth.push(null); continue; }
      var dp = []; for (k = 0; k <= K; k++) dp.push(new Float32Array(S + 1).fill(k ? -1e6 : 0));
      for (i = 0; i < n; i++) { if (i === g || H[i].out || !(H[i].proj > 0)) continue; var c = Math.round(H[i].sal / 100), p = H[i].proj; for (k = K; k >= 1; k--) { var A = dp[k], Z = dp[k - 1]; for (s = S; s >= c; s--) { var v = Z[s - c] + p; if (v > A[s]) A[s] = v; } } }
      worth.push(Math.round(10 * (dp[K - 1][S - Math.round(H[g].sal / 100)] + H[g].proj - dp[K][S])) / 10);
    }
    return { nat: Array.from(nat), worth: worth };
  }
  /* Fill. kept: lineups best first. ten: entered everywhere. Caps are shares of the set being picked. Mins: a core is held to `coreMin` of the ten and of the
     spread, a piece to `pieceMin` of the spread. Anything that cannot be met is loosened one step at a time and reported. */
  function fill(G, L, sizes, S, sd) {
    setSeed(sd + 31); var m = L.length / K, sets = [], i, notes = [], n = G.length; for (i = 0; i < m; i++) sets.push(Array.prototype.slice.call(L, i * K, i * K + K));
    var capOf = function (g) { return G[g].lock ? 1 : G[g].call === "piece" ? S.pieceMax : G[g].call === "under" ? S.underMax : S.max; };
    function share(a, b) { var c = 0; for (var q = 0; q < K; q++) if (b.indexOf(a[q]) >= 0) c++; return c; }
    /* Walk down the list. cand first, then the whole kept list. A called golfer is paced across the set: no more than his share so far, and a lineup with him when he
       falls behind. Golfers without a call are only held to the cap, as tested. */
    function pickSet(want, cand, maxShare, prior, minOf, label) {
      var use = new Int32Array(n), out = [], chosen = prior.slice(), used = new Set(prior), lim = G.map(function (_, g) { return Math.max(capOf(g) > 0 ? 1 : 0, Math.floor(capOf(g) * want + 1e-9)); }), need = G.map(function (_, g) { return Math.min(lim[g], Math.ceil(minOf(g) * want - 1e-9)); }), deep = sets.map(function (_, k) { return k; }), share0 = maxShare, tagged = [];
      G.forEach(function (g, i) { if (g.call || g.lock) tagged.push(i); });
      function find(list, must, paced, sh) {
        for (var j = 0; j < list.length; j++) {
          var b = list[j], l = sets[b], q; if (used.has(b)) continue;
          for (q = 0; q < K; q++) { var g = l[q]; if (use[g] >= lim[g]) break; if (paced && G[g].call && use[g] >= Math.ceil(lim[g] * (out.length + 1) / want)) break; } if (q < K) continue;
          if (must.length && !must.every(function (g) { return l.indexOf(g) >= 0; })) continue;
          for (q = chosen.length - 1; q >= 0; q--) if (share(l, sets[chosen[q]]) > sh) break; if (q < 0) return b;
        }
        return -1;
      }
      while (out.length < want) {
        var left = want - out.length, now = tagged.filter(function (g) { return need[g] - use[g] >= left && need[g] > use[g]; }), late = tagged.filter(function (g) { return need[g] * (out.length + 1) / want - use[g] >= 0.999; }).sort(function (x, y) { return need[y] * (out.length + 1) / want - use[y] - need[x] * (out.length + 1) / want + use[x]; }), hit = -1, q;
        var tries = now.length ? [now].concat(now.map(function (g) { return [g]; })) : late.map(function (g) { return [g]; }); if (!now.length) tries.push([]);
        for (q = 0; q < tries.length && hit < 0; q++) { hit = find(cand, tries[q], true, maxShare); if (hit < 0) hit = find(deep, tries[q], true, maxShare); }
        if (hit < 0) hit = find(deep, [], false, maxShare);
        if (hit < 0) {
          if (maxShare < K - 1) { maxShare++; continue; }
          var grew = false; for (q = 0; q < n; q++) if (lim[q] < want && !G[q].call) { lim[q]++; grew = true; } if (grew) { if (notes.indexOf(label + ": max exposure loosened") < 0) notes.push(label + ": max exposure loosened"); continue; }
          notes.push(label + ": " + (want - out.length) + " short, bank more lineups"); break;
        }
        out.push(hit); chosen.push(hit); used.add(hit); for (q = 0; q < K; q++) use[sets[hit][q]]++;
      }
      if (maxShare > share0) notes.push(label + ": some lineups share " + maxShare + " golfers"); tagged.forEach(function (g) { if (use[g] < need[g] - 1) notes.push(label + ": #" + g + " is in " + use[g] + ", wanted " + need[g]); });
      return out;
    }
    function top(k) { var a = []; for (var q = 0; q < Math.min(k, m); q++) a.push(q); return a; }
    function shuffle(a) { for (var q = a.length - 1; q > 0; q--) { var r = Math.floor(rnd() * (q + 1)), t = a[q]; a[q] = a[r]; a[r] = t; } return a; }
    var coreMin = function (x) { return function (g) { return G[g].lock ? 1 : G[g].call === "core" ? x : 0; }; }, big = Math.max.apply(null, sizes.concat([0]));
    var A = big ? pickSet(Math.min(S.ten, big), top(m), K - S.diff, [], coreMin(S.coreMin), "The " + S.ten) : [], mids = sizes.map(function (z, k) { return k; }).filter(function (k) { return sizes[k] > A.length && sizes[k] <= S.midMax; }), seats = mids.reduce(function (t, k) { return t + sizes[k] - A.length; }, 0);
    var allIn = sizes.reduce(function (t, z) { return t + z; }, 0), tenIn = sizes.reduce(function (t, z) { return t + Math.min(z, A.length); }, 0), grow = allIn > tenIn ? allIn / (allIn - tenIn) : 1;      // pieces mostly sit out of the ten, so their least share of the rest is scaled up to land near the share of all entries
    var mixMin = function (g) { return G[g].lock ? 1 : G[g].call === "core" ? S.coreSpread : G[g].call === "piece" ? Math.min(1, S.pieceMin * grow) : 0; };
    var maxSeat = mids.reduce(function (t, k) { return Math.max(t, sizes[k] - A.length); }, 0), nB = Math.min(seats, Math.max(S.spread, maxSeat)), Bs = nB ? pickSet(nB, shuffle(top(S.spreadTop)), 4, A, mixMin, "The 20-max extras") : [];
    var room = Math.max(0, big - A.length - Bs.length), C = big > S.midMax && room ? pickSet(room, shuffle(top(S.bigTop)), 5, A.concat(Bs), mixMin, "The 150-max") : [], at = 0;
    var into = sizes.map(function (z) {
      if (z <= A.length) return A.slice(0, z); if (z > S.midMax) return A.concat(Bs, C).slice(0, z);
      var mine = A.slice(), k = 0; while (mine.length < z && Bs.length && k++ < Bs.length) { mine.push(Bs[at % Bs.length]); at++; } return mine;
    });
    return { into: into, ten: A, spread: Bs, rest: C, notes: notes };
  }
  return { bank: bank, cut: cut, cost: cost, fill: fill, field: function (G, M, sd) { setSeed(sd); return field(G, M); }, points: function (x, N, r, sd) { setSeed(sd); return points(x, N, r); }, strength: function (G, r, sd) { setSeed(sd); return strength(G, r); } };
}
if (typeof module !== "undefined") module.exports = GolfEngine;
