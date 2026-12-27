// Drawing helpers. Every picture is a pure function of time: no clocks, no Math.random.
const W = 1080, H = 1920, TAU = Math.PI * 2, INK = "#1c1420";
const cv = document.getElementById("stage");
let c = cv.getContext("2d");
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const lerp = (a, b, k) => a + (b - a) * k;
const ss = (a, b, t) => { const k = clamp((t - a) / (b - a)); return k * k * (3 - 2 * k); };   // smooth step
const out = (a, b, t) => 1 - Math.pow(1 - clamp((t - a) / (b - a)), 3);                       // ease out
const rnd = (n) => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
const G = (x0, y0, x1, y1, ...stops) => { const g = c.createLinearGradient(x0, y0, x1, y1); stops.forEach((s, i) => g.addColorStop(Array.isArray(s) ? s[0] : i / (stops.length - 1), Array.isArray(s) ? s[1] : s)); return g; };
const RG = (x, y, r, ...stops) => { const g = c.createRadialGradient(x, y, 0, x, y, r); stops.forEach((s, i) => g.addColorStop(Array.isArray(s) ? s[0] : i / (stops.length - 1), Array.isArray(s) ? s[1] : s)); return g; };

function at(x, y, s, r, fn, sy) { c.save(); c.translate(x, y); if (r) c.rotate(r); c.scale(s, sy === undefined ? s : sy); fn(); c.restore(); }
function paint(fill, lw, ink) {
  if (fill) { c.fillStyle = fill; c.fill(); }
  if (lw) { c.lineWidth = lw; c.strokeStyle = ink || INK; c.lineJoin = c.lineCap = "round"; c.stroke(); }
}
function poly(p, fill, lw, ink, open) { c.beginPath(); p.forEach((q, i) => (i ? c.lineTo(q[0], q[1]) : c.moveTo(q[0], q[1]))); if (!open) c.closePath(); paint(fill, lw, ink); }
// smooth closed (or open) curve through the points
function blob(p, fill, lw, ink, open) {
  const n = p.length, g = (i) => (open ? p[clamp(i, 0, n - 1)] : p[(i + n) % n]);
  c.beginPath(); c.moveTo(p[0][0], p[0][1]);
  for (let i = 0; i < (open ? n - 1 : n); i++) {
    const a = g(i - 1), b = g(i), d = g(i + 1), e = g(i + 2);
    c.bezierCurveTo(b[0] + (d[0] - a[0]) / 6, b[1] + (d[1] - a[1]) / 6, d[0] - (e[0] - b[0]) / 6, d[1] - (e[1] - b[1]) / 6, d[0], d[1]);
  }
  if (!open) c.closePath();
  paint(fill, lw, ink);
}
// SVG-style path in local units
function path(d, fill, lw, ink) { const p = new Path2D(d); if (fill) { c.fillStyle = fill; c.fill(p); } if (lw) { c.lineWidth = lw; c.strokeStyle = ink || INK; c.lineJoin = c.lineCap = "round"; c.stroke(p); } }
function disc(x, y, rx, ry, fill, lw, ink, rot) { c.beginPath(); c.ellipse(x, y, rx, ry === undefined || ry === null ? rx : ry, rot || 0, 0, TAU); paint(fill, lw, ink); }
function inside(d, fn) { c.save(); c.clip(new Path2D(d)); fn(); c.restore(); }
// two-bone limb from shoulder to hand; bend picks the elbow side
function limb(x0, y0, x1, y1, len, w0, w1, bend, fill, lw) {
  const dx = x1 - x0, dy = y1 - y0, d = Math.min(Math.hypot(dx, dy), len * 1.999), a = Math.atan2(dy, dx);
  const h = Math.sqrt(Math.max(0, len * len - (d * d) / 4)) * bend;
  const ex = x0 + (Math.cos(a) * d) / 2 - Math.sin(a) * h, ey = y0 + (Math.sin(a) * d) / 2 + Math.cos(a) * h;
  const hx = x0 + Math.cos(a) * d, hy = y0 + Math.sin(a) * d, m = (w0 + w1) / 2;
  for (const pass of [0, 1]) {
    c.lineCap = c.lineJoin = "round"; c.strokeStyle = pass ? fill : INK;
    [[x0, y0, ex, ey, (w0 + m) / 2], [ex, ey, hx, hy, (w1 + m) / 2]].forEach((s) => { c.lineWidth = s[4] + (pass ? 0 : lw * 2); c.beginPath(); c.moveTo(s[0], s[1]); c.lineTo(s[2], s[3]); c.stroke(); });
  }
  return [hx, hy, Math.atan2(hy - ey, hx - ex)];
}
function speedLines(x, y, r0, n, col, seed, alpha) {
  c.save(); c.globalAlpha = alpha === undefined ? 1 : alpha; c.fillStyle = col;
  for (let i = 0; i < n; i++) {
    const a = ((i + rnd(i + seed) * 0.8) / n) * TAU, w = 0.004 + rnd(i * 3 + seed) * 0.014, r = r0 * (0.85 + rnd(i * 7 + seed) * 0.6), R = 2400;
    c.beginPath(); c.moveTo(x + Math.cos(a) * r, y + Math.sin(a) * r); c.lineTo(x + Math.cos(a - w) * R, y + Math.sin(a - w) * R); c.lineTo(x + Math.cos(a + w) * R, y + Math.sin(a + w) * R); c.fill();
  }
  c.restore();
}
// cel-shaded dust cloud: overlapping lobes, one outline, one lit side. Clouds fade by shrinking, never by transparency.
function puff(x, y, r, seed, body, lit, lw) {
  if (r < 6) return; const L = [[0, 0, r * 0.66]], n = 7;
  for (let i = 0; i < n; i++) { const a = (i / n) * TAU + rnd(seed) * 2; L.push([Math.cos(a) * r * 0.62, Math.sin(a) * r * 0.5, r * (0.3 + rnd(seed + i * 5) * 0.2)]); }
  const w = lw === undefined ? 5 : lw;
  c.save(); c.translate(x, y); if (w) L.forEach((q) => disc(q[0], q[1], q[2] + w, null, "#4a2838")); L.forEach((q) => disc(q[0], q[1], q[2], null, body));
  c.beginPath(); L.forEach((q) => { c.moveTo(q[0] + q[2], q[1]); c.arc(q[0], q[1], q[2], 0, TAU); }); c.clip(); L.forEach((q) => { if (q[1] < r * 0.28) disc(q[0] - q[2] * 0.2, q[1] - q[2] * 0.26, q[2] * 0.8, null, lit); }); c.restore();
}
// cheap out-of-focus layer: paint small, scale up
function soft(k, fn) { const o = document.createElement("canvas"); o.width = Math.round(W * k); o.height = Math.round(H * k); const keep = c; c = o.getContext("2d"); c.scale(k, k); fn(); c = keep; c.save(); c.imageSmoothingQuality = "high"; c.drawImage(o, 0, 0, W, H); c.restore(); }
function peanut(x, y, s, r) {
  at(x, y, s, r, () => {
    const d = "M0,-40 C22,-40 28,-20 18,-4 C14,2 14,6 20,14 C32,34 20,54 0,54 C-20,54 -32,34 -20,14 C-14,6 -14,2 -18,-4 C-28,-20 -22,-40 0,-40 Z";
    path(d, "#d99a4e"); inside(d, () => { disc(12, 8, 34, 60, "#edb96f", 0, null, 0.1); c.translate(-4, 0);
      path("M-14,-26 L-10,40 M2,-34 L4,48 M16,-26 L18,38 M-22,-14 L24,-18 M-24,24 L28,20 M-18,40 L20,40", null, 2.6, "#a8682c"); });
    path(d, null, 5);
  });
}
const cache = {};
function still(key, fn) {  // static backgrounds are painted once
  if (!cache[key]) { const o = document.createElement("canvas"); o.width = W + 200; o.height = H + 400; const keep = c; c = o.getContext("2d"); c.translate(100, 200); fn(); c = keep; cache[key] = o; }
  c.drawImage(cache[key], -100, -200);
}
function cam(z, x, y, fn, dx, dy) { c.save(); c.translate(540 + (dx || 0), 960 + (dy || 0)); c.scale(z, z); c.translate(-x, -y); fn(); c.restore(); }
// how far the mouth is open for a speaker at time t, from the real word timings
function talk(who, t) {
  for (const l of VO) if (l.who === who && t >= l.from && t < l.to) {
    let k = 0; l.w.forEach((s, i) => { const e = i + 1 < l.w.length ? l.w[i + 1] : l.to; if (t >= s && t < e) { const u = (t - s) / Math.min(e - s, 0.32); k = u < 1 ? Math.sin(Math.PI * clamp(u)) : 0.08; } });
    return clamp(k, 0.08, 1);
  }
  return 0;
}
