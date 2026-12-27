// Sets. The street is built in simple one-point perspective: x right, y up, z away from the camera (metres).
const V = { cx: 540, hy: 1010, f: 1050, cam: 1.25 };
const P = (x, y, z) => [V.cx + (V.f * x) / z, V.hy - (V.f * (y - V.cam)) / z];
const quad = (pts, fill, lw, ink) => poly(pts.map((p) => P(...p)), fill, lw, ink);
function clouds(seed, n, y0, y1, body, lit, drift) {
  for (let i = 0; i < n; i++) { const x = ((rnd(seed + i) * 1500 + (drift || 0) * (0.5 + rnd(seed + i * 2))) % 1500) - 200, y = lerp(y0, y1, rnd(seed + i * 3)), s = 0.6 + rnd(seed + i * 4) * 0.8;
    at(x, y, s, 0, () => { path("M-190,30 C-200,-6 -150,-24 -124,-14 C-116,-60 -50,-74 -24,-40 C6,-84 84,-70 90,-26 C130,-42 190,-14 184,30 Z", body); path("M-150,8 C-130,-10 -112,-4 -104,2 C-96,-40 -46,-50 -20,-20 C10,-60 66,-50 76,-10 C100,-20 130,-10 140,4 C60,-6 -40,-2 -150,8 Z", lit); }, s * 0.7); }
}
function tree(x, z, s) { const b = P(x, 0, z), k = (V.f / z) * s; at(b[0], b[1], k / 100, 0, () => { path("M-14,0 L-9,-190 L9,-190 L14,0 Z", "#6a3d2c", 4); [[-60, -230, 74], [56, -240, 78], [0, -300, 92], [-10, -210, 66]].forEach((q, i) => puff(q[0], q[1], q[2], i * 7 + z, "#5f7d3c", "#93a94a", 4)); }); }
function pole(x, z) { const lw = Math.max(1.5, 26 / z); quad([[x - 0.09, 0, z], [x + 0.09, 0, z], [x + 0.07, 6.6, z], [x - 0.07, 6.6, z]], "#6b4a4a", lw * 0.4); [6.1, 5.5].forEach((y) => quad([[x - 0.8, y, z], [x + 0.8, y, z], [x + 0.8, y + 0.12, z], [x - 0.8, y + 0.12, z]], "#543a40", lw * 0.3)); const p = P(x + 0.12, 5, z), k = V.f / z; c.fillStyle = "#8b6a62"; c.fillRect(p[0], p[1] - 0.3 * k, 0.3 * k, 0.55 * k); }
const SHOPS = [["#e9c08c", "#d9553f", "#fbead0"], ["#c98f78", "#3f8478", "#f4ead6"], ["#e6d3ae", "#e0a02f", "#fff3da"], ["#b9857f", "#4a5a96", "#eee3ee"], ["#dcae84", "#b8434f", "#fbead0"], ["#d6bf9d", "#5d8a4b", "#f7efd6"]];
function shop(side, z0, z1, i, dark) {
  const [wall, awn, stripe] = SHOPS[i % SHOPS.length], X = 3.3 * side, h = 4.6 + rnd(i * 9 + side) * 1.7, lw = 30 / z0, m = (k) => lerp(z0, z1, k), shade = side > 0;
  quad([[X, 0, z0], [X, 0, z1], [X, h, z1], [X, h, z0]], wall, lw);
  quad([[X, h, z0], [X, h, z1], [X - side * 0.4, h + 0.15, z1], [X - side * 0.4, h + 0.15, z0]], "#7d4a46", lw * 0.7); quad([[X, h - 0.25, z0], [X, h - 0.25, z1], [X, h, z1], [X, h, z0]], "#8f5a50", lw * 0.4);
  [[0.12, 0.42], [0.56, 0.88]].forEach((r) => { quad([[X, 3.2, m(r[0])], [X, 3.2, m(r[1])], [X, 4.1, m(r[1])], [X, 4.1, m(r[0])]], shade ? "#ffdf92" : "#7e97a8", lw * 0.7); quad([[X, 3.62, m(r[0])], [X, 3.62, m(r[1])], [X, 3.68, m(r[1])], [X, 3.68, m(r[0])]], "#fff3da"); });
  quad([[X, 0.35, m(0.08)], [X, 0.35, m(0.6)], [X, 2, m(0.6)], [X, 2, m(0.08)]], shade ? "#ffd27a" : "#6f8593", lw * 0.7); quad([[X, 0.35, m(0.32)], [X, 0.35, m(0.35)], [X, 2, m(0.35)], [X, 2, m(0.32)]], "#8f5a50");
  quad([[X, 0, m(0.68)], [X, 0, m(0.93)], [X, 2.05, m(0.93)], [X, 2.05, m(0.68)]], "#6e4038", lw * 0.7);
  for (let k = 0; k < 8; k++) { const a = m(k / 8), b = m((k + 1) / 8); quad([[X, 2.75, a], [X, 2.75, b], [X - side * 0.95, 2.15, b], [X - side * 0.95, 2.15, a]], k % 2 ? stripe : awn, lw * 0.4); quad([[X - side * 0.95, 2.15, a], [X - side * 0.95, 2.15, b], [X - side * 0.95, 1.95, b], [X - side * 0.95, 1.95, a]], k % 2 ? "#e6d2b4" : awn, lw * 0.4); }
  const zc = z0 + 0.02; quad([[X, 2.9, zc], [X - side * 0.75, 2.9, zc], [X - side * 0.75, 3.9, zc], [X, 3.9, zc]], "#fff3da", lw * 0.7); const q = P(X - side * 0.38, 3.4, zc), r = (V.f / zc) * 0.24; disc(q[0], q[1], r, null, awn); disc(q[0], q[1], r * 0.45, null, "#fff3da");
}
function street(key) {
  still(key || "street", () => {
    c.fillStyle = G(0, -200, 0, 1010, [0, "#4f7fae"], [0.35, "#9db7bb"], [0.62, "#ffd28a"], [1, "#ff9a52"]); c.fillRect(-100, -200, W + 200, 1300);
    c.fillStyle = RG(540, 930, 640, [0, "rgba(255,250,215,1)"], [0.13, "rgba(255,240,180,.95)"], [0.4, "rgba(255,205,120,.45)"], [1, "rgba(255,170,90,0)"]); c.fillRect(-100, 200, W + 200, 1000);
    clouds(4, 8, 30, 620, "#f3a878", "#ffe6bd");
    const hills = []; for (let i = 0; i <= 12; i++) hills.push([i * 110 - 120, 960 - rnd(i + 2) * 60]); poly([...hills, [1300, 1100], [-200, 1100]], "#c9836e");
    c.fillStyle = G(0, 1010, 0, 1950, "#ffca86", "#d18f68", "#8f5a54"); c.fillRect(-100, 1008, W + 200, 1200);
    c.save(); c.globalAlpha = 0.34; for (let z = 1; z < 26; z *= 1.075) { const a = P(-3.3, 0, z), b = P(3.3, 0, z); poly([a, b], null, clamp(9 / z, 0.6, 7), "#7a4640", true); }
    for (let x = -3.3; x <= 3.3; x += 0.55) poly([P(x, 0, 0.9), P(x, 0, 40)], null, 2.2, "#7a4640", true); c.restore();
    for (let i = 0; i < 90; i++) { const x = Math.floor(rnd(i) * 12) * 0.55 - 3.3, z = 1.6 * Math.pow(1.075, Math.floor(rnd(i + 50) * 34)); c.save(); c.globalAlpha = 0.18; quad([[x, 0, z], [x + 0.55, 0, z], [x + 0.55, 0, z * 1.075], [x, 0, z * 1.075]], i % 2 ? "#fff0c4" : "#6d3a3e"); c.restore(); }
    for (let i = 6; i >= 0; i--) { const z0 = 2.3 + i * 4.1; [-1, 1].forEach((s) => { shop(s, z0, z0 + 4, i * 2 + (s > 0 ? 1 : 0)); quad([[2.45 * s, 0.02, z0], [2.45 * s, 0.02, z0 + 4.1], [3.3 * s, 0.02, z0 + 4.1], [3.3 * s, 0.02, z0]], "rgba(110,60,70,.32)"); }); if (i % 2) tree(i % 4 === 1 ? -2.7 : 2.7, z0, 0.9); else pole(-2.75, z0 + 0.6); }
    [0, 0.5].forEach((dx) => { c.beginPath(); for (let z = 2.9; z < 30; z += 8.2) { const a = P(-3.5 + dx * 1.5, 6.2, z), b = P(-3.5 + dx * 1.5, 6.2, z + 8.2); if (z === 2.9) c.moveTo(-120, a[1] - 260); c.lineTo(a[0], a[1]); c.quadraticCurveTo((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 60 / (z / 3), b[0], b[1]); } paint(null, 3.4, "#543a40"); });
    c.fillStyle = G(0, 600, 0, 1950, "rgba(255,180,90,0)", "rgba(255,150,80,.14)", "rgba(80,30,60,.30)"); c.fillRect(-100, 600, W + 200, 1500);
  });
}
function shadowOn(x, y, w, len, a) { c.save(); c.globalAlpha = a || 0.4; poly([[x - w, y], [x + w, y], [x + w * 2.1, y + len], [x - w * 1.7, y + len]], G(0, y, 0, y + len, "#5a2c44", "rgba(90,44,68,0)")); c.restore(); }
function dusk(key, stops) { still(key, () => { c.fillStyle = G(0, -200, 0, 1920, ...stops); c.fillRect(-100, -200, W + 200, H + 400); }); }
function stars(n, yMax, t) { for (let i = 0; i < n; i++) { const x = rnd(i * 2) * W, y = rnd(i * 2 + 1) * yMax, r = 1.4 + rnd(i + 9) * 2.6; c.globalAlpha = 0.45 + 0.5 * Math.abs(Math.sin(t * 0.9 + i)); disc(x, y, r, null, "#fff6dc"); } c.globalAlpha = 1; }
function roofs(y, s, col, lit, seed) {
  for (let i = -1; i < 8; i++) { const x = i * 190 * s + rnd(seed + i) * 40, w = (170 + rnd(seed + i * 3) * 70) * s, h = (120 + rnd(seed + i * 5) * 150) * s;
    poly([[x, y + 900], [x, y - h], [x + w * 0.5, y - h - 74 * s], [x + w, y - h], [x + w, y + 900]], col, 5 * s); poly([[x - 16 * s, y - h + 8 * s], [x + w * 0.5, y - h - 84 * s], [x + w + 16 * s, y - h + 8 * s]], "#5b2f4d", 5 * s);
    for (let k = 0; k < 6; k++) if (rnd(seed + i * 11 + k) > 0.45) { c.fillStyle = lit; c.fillRect(x + w * (k % 2 ? 0.58 : 0.2), y - h + (40 + Math.floor(k / 2) * 74) * s, w * 0.22, 40 * s); } }
}
function slab(x, y, s, r, col) { at(x, y, s, r, () => { path("M-70,-26 L20,-44 L76,-10 L52,34 L-40,40 L-80,8 Z", col || "#d19a78", 6); path("M-80,8 L-40,40 L52,34 L76,-10 L78,8 L54,58 L-40,64 L-80,28 Z", "#7d4a4c", 6); }); }
// crater from the ground: bowl with a broken rim
function crater(key) {
  still(key, () => {
    c.fillStyle = G(0, -200, 0, 1200, "#565078", "#b9808a", "#f3b98a"); c.fillRect(-100, -200, W + 200, 1500); c.fillStyle = RG(540, 1000, 700, "rgba(255,225,170,.9)", "rgba(255,190,130,0)"); c.fillRect(-100, 200, W + 200, 900);
    clouds(21, 6, 60, 520, "#a8788c", "#e6b0a0");
    // broken shopfronts: side walls still stand near the edges, low rubble in the middle
    [[-90, 250, 560, 0], [150, 190, 330, 1], [330, 150, 170, 2], [600, 140, 130, 3], [735, 180, 300, 4], [905, 280, 520, 5]].forEach(([x, w, h, i]) => {
      const col = ["#a0686a", "#8d5a66", "#b07c70", "#9a6468", "#a87470", "#8d5a66"][i], y = 1060, top = []; for (let k = 0; k <= 5; k++) top.push([x + (w * k) / 5, y - h * (0.72 + 0.28 * (i < 3 ? 1 - k / 5 : k / 5)) - rnd(i * 7 + k) * 46]);
      poly([[x, y], ...top, [x + w, y]], col, 6); for (let r = 0; r < Math.floor(h / 170); r++) for (let k = 0; k < 2; k++) { c.fillStyle = "#4f3350"; c.fillRect(x + w * (0.16 + 0.42 * k), y - 130 - r * 170, w * 0.26, 92); c.strokeStyle = INK; c.lineWidth = 4; c.strokeRect(x + w * (0.16 + 0.42 * k), y - 130 - r * 170, w * 0.26, 92); }
      if (h > 250) for (let k = 0; k < 5; k++) poly([[x + (w * k) / 5, y - 180], [x + (w * (k + 1)) / 5, y - 180], [x + (w * (k + 1)) / 5 + 10, y - 132 + k * 7], [x + (w * k) / 5 + 10, y - 132 + k * 7 - 7]], k % 2 ? "#e6d2b4" : ["#c4574a", "#4a7a74", "#0000", "#0000", "#c4574a", "#d09a3a"][i], 3); });
    c.fillStyle = "#b07a66"; c.fillRect(-100, 1030, W + 200, 1200);
    const ring = (rx, ry, y, f, lw) => { const p = []; for (let i = 0; i < 30; i++) { const a = (i / 30) * TAU, k = 0.95 + rnd(i + rx) * 0.1; p.push([540 + Math.cos(a) * rx * k, y + Math.sin(a) * ry * k]); } poly(p, f, lw); };
    ring(790, 330, 1360, "#d5a07c", 7); ring(700, 285, 1385, "#7d4a4c", 6); ring(600, 235, 1430, "#653b47", 0); ring(480, 180, 1470, "#54303f", 0);
    c.save(); c.globalAlpha = 0.6; for (let i = 0; i < 26; i++) { const a = rnd(i) * TAU, r0 = 0.62, r1 = 0.98; poly([[540 + Math.cos(a) * 700 * r0, 1400 + Math.sin(a) * 285 * r0], [540 + Math.cos(a + 0.05) * 700 * (r0 + r1) / 2, 1392 + Math.sin(a + 0.05) * 285 * (r0 + r1) / 2], [540 + Math.cos(a) * 700 * r1, 1385 + Math.sin(a) * 285 * r1]], null, 5, "#3f2233", true); } c.restore();
    for (let i = 0; i < 18; i++) { const a = (i / 18) * TAU + 0.1; if (Math.sin(a) < 0.5) slab(540 + Math.cos(a) * 760, 1350 + Math.sin(a) * 300, 0.7 + rnd(i) * 0.7, rnd(i + 5) * 1.4 - 0.7); }
  });
}
function dust(t, n, y, spread, rise, seed, a, col, lit) { for (let i = 0; i < n; i++) { const k = (rnd(seed + i) + t * (0.08 + rnd(seed + i * 2) * 0.08)) % 1; const x = 540 + ((i + rnd(seed + i * 3)) / n - 0.5) * spread; puff(x, y - k * rise + rnd(seed + i * 7) * 120, (110 + 90 * k + rnd(seed + i) * 70) * a * Math.pow(Math.sin(Math.PI * k), 0.6), seed + i, col, lit); } }
