// The 17 shots. t is film time in seconds, u is seconds into the shot.
const toss = (u, per, x, y0, h) => { const k = (u / per) % 1; return [x, y0 - 4 * h * k * (1 - k), k]; };
const blink = (t, ...at0) => at0.some((a) => t >= a && t < a + 0.13) ? 1 : 0;
const talkG = (t) => talk("ANYA", t), talkR = (t) => talk("RANDOM_GUY", t);

const SHOTS = [
["b01_s01", 0, 3.6, (t, u) => {
  cam(1 + u * 0.018, 540, 1040, () => { street();
    const s = 1.02 + u * 0.05, y = 1500 + u * 22; shadowOn(400, y, 90, 330);
    const k = (u / 1.2) % 1, up = k > 0.12 && k < 0.88, py = -640 - 4 * 190 * ((k - 0.12) / 0.76) * (1 - (k - 0.12) / 0.76);
    at(400, y, s, 0, () => { girl({ walk: u * 1.15, bag: 1, L: [-128, -270], R: up ? [118, -330 - 60 * ss(0.12, 0.3, k)] : [96, -440], open: k > 0.62 && k < 0.92 ? 0.8 : 0, chew: k < 0.4 && u > 0.6 ? u * 3 : undefined, mood: "smile", look: [0.1, up ? -0.9 : 0], brow: 0.5, nod: 0 }); if (up) peanut(lerp(120, 4, (k - 0.12) / 0.76), py + 190 * ss(0.6, 0.88, k), 0.6, u * 9); });
  });
  at(905, 2130 - u * 6, 1.18 + u * 0.012, 0, () => guyBack({ t, wind: 40 + 16 * Math.sin(t * 1.4), spread: 215, k: 8 * Math.sin(t * 2) }));
}],
["b01_s02", 3.6, 6.8, (t, u) => {
  const go = 5.2, tilt = ss(5.35, 6.5, t) * 900;
  c.save(); c.translate(0, tilt * 1.4); cam(1.5, 640, 900, () => street()); c.fillStyle = G(0, -2100, 0, -688, "#2f5b8c", "#4f7fae"); c.fillRect(0, -2100, W, 1414); clouds(9, 5, -1150, -760, "#c9b3b4", "#f4e6d4", t * 20); c.restore();
  const wind = ss(4.75, 5.1, t) - ss(5.1, 5.24, t) * 1.5, fly = t >= go;
  at(500, 2010 + tilt * 1.25, 1.9, 0, () => { girl({ bag: 1, L: [-132, -262], R: [142, -330 + wind * 60 - (fly ? 110 : 0)], hold: !fly, open: talkG(t), mood: "smile", look: [fly ? 0.3 : 0.15, fly ? -1 : 0], tilt: fly ? -0.07 : 0.03 * Math.sin(u * 5), brow: 0.8, lid: blink(t, 4.5) }); });
  if (fly) { const v = t - go, y = 1180 - 1500 * v + 480 * v * v + tilt * 0.62; peanut(790 - 90 * v, y, 1.35 + v * 0.35, v * 11); if (v > 0.2) { c.save(); c.globalAlpha = 0.6; [-34, 0, 34].forEach((d, i) => poly([[790 - 90 * v + d, y + 90], [796 - 80 * v + d, y + 200 + i % 2 * 60]], null, 7, "#fff6dc", true)); c.restore(); } }
}],
["b01_s03", 6.8, 10, (t, u) => {
  cam(2.3, 800, 820, () => street()); c.fillStyle = "rgba(60,24,60,.16)"; c.fillRect(0, 0, W, H);
  const hit = t - 7, sq = hit > 0 ? Math.exp(-hit * 9) * Math.cos(hit * 34) : 0;
  at(520, 1110, 3.0, -0.02 - sq * 0.05, () => { c.translate(0, 860); cloak(t, 250, 0, 10 * Math.sin(t)); path("M-150,-792 C-150,-880 -80,-920 0,-884 C80,-920 150,-880 150,-792 L210,-420 L-210,-420 Z", "#43264f", 5); path("M-40,-800 L0,-770 L40,-800 L30,-420 L-30,-420 Z", "#fbf6ee", 4); path("M-14,-782 L14,-782 L10,-420 L-10,-420 Z", "#33304a", 4); c.translate(0, -860);
    guyHead({ turn: -0.35, open: talkR(t), lid: hit > 0 && hit < 0.35 ? 1 : 0.3 + blink(t, 9.05), look: [-0.4, 0], angry: 0.35 + 0.4 * ss(8.9, 9.3, t), mood: "flat", twitch: t > 9.2 ? 3 * Math.abs(Math.sin(t * 7)) : 0 }); c.translate(0, 1000); collar(); c.translate(0, -1000); });
  if (hit < 0) peanut(lerp(150, 440, (u) / 0.2), lerp(330, 845, u / 0.2), 1.9, u * 20);
  else if (hit < 1.5) { peanut(440 - hit * 330, 845 - 720 * hit + 1500 * hit * hit, 1.9, 4 - hit * 13); if (hit < 0.3) { c.save(); c.translate(440, 845); for (let i = 0; i < 9; i++) { const a = (i / 9) * TAU, r = 70 + hit * 420; poly([[Math.cos(a) * r, Math.sin(a) * r], [Math.cos(a) * (r + 80 * (1 - hit * 3)), Math.sin(a) * (r + 80 * (1 - hit * 3))]], null, 11, "#fff6dc", true); } c.restore(); } }
}],
["b02_s01", 10, 13.4, (t, u) => {
  cam(1.5 + u * 0.02, 610, 960, () => street()); c.fillStyle = "rgba(70,24,60,.14)"; c.fillRect(0, 0, W, H);
  const p = ss(11.85, 12.05, t), lean = ss(10.2, 10.9, t);
  at(620, 2330 - lean * 40, 1.56 + lean * 0.08 + p * 0.03, 0, () => guy({ t, wind: 30 + 20 * Math.sin(t * 1.7), spread: 250, open: talkR(t), look: [-0.35, 0.7], angry: 0.9, lid: 0.22 + blink(t, 11.6), tilt: -0.05 - p * 0.03, R: [170, -560], L: [lerp(-150, -190, p), lerp(-530, -690, p)], bendL: 1, pointL: p > 0.3 }));
  const ch = Math.sin(u * TAU * 2.2) * 5; at(270, 1570 + ch, 1.62, 0.03 * Math.sin(u * 2), () => girlBack({}));
}],
["b02_s02", 13.4, 16, (t, u) => {
  c.save(); c.translate(W, 0); c.scale(-1, 1); cam(1.7 + u * 0.03, 700, 940, () => street()); c.restore();
  const s = ss(14.5, 14.75, t) - ss(15.5, 15.75, t), tk = talkG(t);
  at(520, 2010 - s * 14, 1.94 + u * 0.03, 0, () => girl({ bag: 1, bagR: 0.05, L: [lerp(-120, -172, s), lerp(-270, -330, s)], R: [lerp(110, 176, s), lerp(-225, -336, s)], open: tk, chew: tk ? undefined : u * 2.6, lid: 0.42 + blink(t, 15.62), brow: s * 0.7 - 0.2, mood: "flat", look: [0.1, -0.35], tilt: s * 0.1 }));
}],
["b02_s03", 16, 18.6, (t, u) => {
  c.fillStyle = "#eeb497"; c.fillRect(0, 0, W, H); const z = 1 + 0.5 * out(16, 16.35, t) + u * 0.03, g = ss(16.4, 17, t);
  cam(z, 540, 780, () => {
    c.fillStyle = G(0, 200, 0, 1500, "#d99b88", "#ffdcc2", "#ffd3b4"); c.fillRect(-400, -400, 1900, 2800);
    path("M-60,520 Q360,380 1000,560 L1010,470 Q420,270 -60,420 Z", INK);
    eye(540, 800, 330, 215, { side: 1, big: 1, angry: 0.6, lid: 0.1 + 0.12 * ss(17.7, 18, t), iris: g > 0.5 ? ["#b0261c", "#ff8a3d"] : ["#4a2670", "#9a63d8"], irisR: 0.6 - 0.12 * out(16, 16.4, t) });
    const gx = 540, gy = 811, q = 0.72, R = 330 * (0.6 - 0.12 * out(16, 16.4, t));
    c.save(); c.beginPath(); c.moveTo(210, 740); c.quadraticCurveTo(540, 560, 870, 780); c.quadraticCurveTo(820, 1000, 540, 1015); c.quadraticCurveTo(260, 1000, 210, 740); c.clip(); c.globalAlpha = g;
    for (let i = 0; i < 24; i++) { const a = (i / 24) * TAU + t * 0.5; poly([[gx + Math.cos(a) * R * 0.44, gy + Math.sin(a) * R * 0.44 * 0.72], [gx + Math.cos(a) * R * 0.94, gy + Math.sin(a) * R * 0.9 * 0.72]], null, 9, i % 2 ? "#ffc65c" : "#7d1410", true); }
    disc(gx, gy, R * 0.42, R * 0.42 * q, "#ffe9a8"); disc(gx, gy, R * 0.3, R * 0.32 * q, INK); disc(gx - R * 0.45, gy - R * 0.34, R * 0.2, R * 0.13, "#fff"); c.restore();
    path("M250,1040 Q540,1110 830,1050", null, 7, "#c77f63"); path("M-60,-60 L300,-60 Q250,220 60,500 Q90,250 -60,120 Z M420,-60 L760,-60 Q640,120 560,360 Q560,150 420,-60 Z M860,-60 L1200,-60 L1200,360 Q1060,480 960,600 Q980,250 860,-60 Z", GH[1], 9);
  });
  if (g > 0) speedLines(540, 790, 760, 70, "#fff6dc", Math.floor(t * 12), g * 0.75);
}],
["b03_s01", 18.6, 21.2, (t, u) => {
  c.save(); c.translate(-u * 130, 0); cam(1.5, 640, 900, () => street("street")); c.restore(); const k = ss(18.8, 20.5, t), off = 0.55 * ss(20.8, 21.2, t);
  if (k < 1) at(lerp(420, 700, k), 2330, 1.6, 0, () => guy({ t, wind: 260 * k, spread: 300, lid: 0.3, angry: 0.8, look: [0.4, 0], R: [170 + 60 * k, -900 + 200 * (1 - k)], L: [-150, -540] }));
  const x0 = lerp(1250, -500, k), n = 9;   // the cloth crosses the lens
  const edge = []; for (let i = 0; i <= 12; i++) { const y = i * 180 - 120; edge.push([x0 + Math.sin(i * 0.9 + t * 7) * 90 + Math.sin(i * 0.35 + t * 3) * 120, y]); }
  poly([...edge, [2600, 2100], [2600, -200]], "#43264f"); c.save(); poly([...edge, [2600, 2100], [2600, -200]]); c.clip();
  for (let i = 0; i < n; i++) { const p = [], q = [], bx = x0 + 160 + i * 210 - u * 160; for (let j = 0; j <= 12; j++) { const y = j * 180 - 120, a = Math.sin(j * 0.55 + t * 5 + i * 1.1) * 70 + j * 16; p.push([bx + a, y]); q.unshift([bx + a + 74 + 34 * Math.sin(j * 0.8 + i), y]); } poly([...p, ...q], i % 3 === 1 ? "#a92c3c" : "#2f1939"); poly(p, null, 7, i % 3 === 1 ? "#d9515a" : "#68407a", true); }
  c.restore(); poly(edge, null, 12, INK, true);
  if (off) { c.save(); c.globalAlpha = off; c.fillStyle = "#2b1838"; c.fillRect(0, 0, W, H); c.restore(); }
}],
["b03_s02", 21.2, 26, (t, u) => {
  dusk("dusk1", [[0, "#2b2a5c"], [0.4, "#7d4c86"], [0.7, "#e87f6a"], [0.9, "#ffc27a"]]); stars(34, 620, t); const r = out(21.2, 25.6, t);
  c.save(); c.translate(0, 220 * r); clouds(31, 7, 420, 1300, "#a95a7c", "#f2a08a", t * 14); c.restore(); roofs(1590 + r * 170, 0.8, "#6c3a5c", "#ffd27a", 3); roofs(1770 + r * 260, 1.25, "#4a274c", "#ffc65c", 12);
  const bob = Math.sin(t * 1.5) * 16;
  at(540, 1540 - r * 170 + bob, 0.98, 0, () => guy({ t, float: 1, spread: 400 + 40 * Math.sin(t * 1.2), len: -150, wind: 90 + 60 * Math.sin(t * 1.1), open: talkR(t), lid: 0.45, look: [0, 0.8], angry: 0.4, armFront: 0, L: [-128, -590 + 8 * Math.sin(t)], R: [128, -590 - 8 * Math.sin(t)], tilt: 0.02 * Math.sin(t) }));
  const w = 1 - ss(21.2, 21.75, t); if (w > 0) { const x = -1500 * (1 - w); blob([[x - 100, -50], [x + 1250, -50], [x + 1120, 700], [x + 1330, 1300], [x + 1180, 2000], [x - 100, 2000]], "#43264f", 12); blob([[x + 700, -50], [x + 860, -50], [x + 760, 900], [x + 880, 2000], [x + 640, 2000]], "#a92c3c"); }
}],
["b04_s01", 26, 31.2, (t, u) => {
  dusk("dusk2", [[0, "#17183f"], [0.5, "#4a3578"], [0.85, "#c2607c"], [1, "#f09a78"]]); stars(70, 1100, t); c.save(); clouds(44, 6, 900, 1600, "#7a4580", "#d9788c", t * 18); c.restore();
  const a = ss(26.4, 28.4, t), s = 1.5 + u * 0.035;
  at(540, 2420 + Math.sin(t * 1.4) * 12, s, 0, () => guy({ t, spread: 420, len: -200, wind: 40 * Math.sin(t), open: talkR(t), mw: 25, lid: 0.35 + 0.5 * ss(27.9, 28.2, t) * (1 - ss(28.5, 28.8, t)), angry: 0.3, look: [0, -0.3], tilt: -0.05 * a, L: [lerp(-150, -300, a), lerp(-560, -900, a)], R: [lerp(150, 300, a), lerp(-560, -900, a)], bendL: -1, bendR: 1 }));
}],
["b04_s02", 31.2, 35.6, (t, u) => {
  dusk("night", [[0, "#10112f"], [0.6, "#2c2a63"], [1, "#6a4486"]]); stars(100, 1500, t); const mx = 560 - u * 14, q = ss(33.3, 34, t);
  c.fillStyle = RG(mx, 790, 860, [0, "rgba(255,240,200,.55)"], [0.5, "rgba(255,225,170,.16)"], [1, "rgba(255,225,170,0)"]); c.fillRect(0, 0, W, H);
  disc(mx, 790, 440, null, "#ffeec2"); disc(mx - 40, 770, 390, null, "#fff8df"); [[-170, -120, 62], [120, 60, 84], [-60, 170, 44], [190, -190, 38], [-230, 80, 30]].forEach((m) => disc(mx + m[0], 790 + m[1], m[2], m[2] * 0.92, "#f3dba4"));
  clouds(52, 5, 1150, 1700, "#3a2f6b", "#8a6aa8", -t * 16 + 900);
  at(500 + u * 12, 1840 + Math.sin(t * 1.3) * 12, 1.12, 0, () => guy({ t, turnAll: 1, spread: 330, len: -190, wind: 270 + 60 * Math.sin(t * 1.6), float: 1, open: talkR(t), lid: 0.4 + 0.6 * q * (1 - ss(34.8, 35, t)), angry: 0.1, look: [-0.7, -0.6], tilt: -0.1, L: [-352, -980], bendL: -1, R: [120, -600] }));
  for (let i = 0; i < 5; i++) { const k = (t * 0.35 + rnd(i + 3)) % 1; c.globalAlpha = (1 - q) * Math.sin(Math.PI * k); const x = 1100 - k * 1300, y = 150 + rnd(i) * 700 + k * 260; poly([[x, y], [x + 120, y - 26]], null, 5, "#fff6dc", true); } c.globalAlpha = 1;
}],
["b04_s03", 35.6, 39.6, (t, u) => {
  const a = ss(36.9, 37.3, t); dusk("night2", [[0, "#1d1740"], [0.6, "#4f2f6b"], [1, "#a3476a"]]); if (a) { c.save(); c.globalAlpha = a; c.fillStyle = G(0, 0, 0, H, "#5a1230", "#c2323c", "#f07a4a"); c.fillRect(0, 0, W, H); c.restore(); speedLines(540, 900, 640, 64, "#2b0d25", Math.floor(t * 10), a * 0.55); }
  const s = 3 + u * 0.09 + 0.12 * a, j = a * 4 * Math.sin(t * 19);
  at(540 + j, 1010, s, 0, () => { c.translate(0, 860); cloak(t, 260, 0, 40 * Math.sin(t * 1.4)); path("M-150,-792 C-150,-880 -80,-920 0,-884 C80,-920 150,-880 150,-792 L210,-420 L-210,-420 Z", "#43264f", 5); path("M-40,-800 L0,-770 L40,-800 L30,-420 L-30,-420 Z", "#fbf6ee", 4); path("M-14,-782 L14,-782 L10,-420 L-10,-420 Z", "#33304a", 4); c.translate(0, -860);
    guyHead({ wind: 10 * Math.sin(t * 2), open: talkR(t), mw: 24, lid: lerp(0.45, 0.02, a), small: t > 37.2, angry: lerp(0.1, 1, a), look: [0, a ? 0 : -0.3], mood: a ? "frown" : "flat", vein: ss(37.2, 37.4, t) * (1 + 0.12 * Math.sin(t * 14)), twitch: a * 3 * Math.abs(Math.sin(t * 7)) }); c.translate(0, 1000); collar(); c.translate(0, -1000); });
  const n = ss(36.85, 37.05, t) * (1 - ss(38.6, 38.9, t)); if (n) at(850, 420, n, 0.08 * Math.sin(t * 3), () => { disc(0, 0, 150, null, "#fff6dc", 9); disc(-150, 150, 26, null, "#fff6dc", 7); disc(-196, 206, 14, null, "#fff6dc", 6); peanut(0, -6, 1.9, 0.4); });
}],
["b05_s01", 39.6, 42, (t, u) => {
  const p = out(39.75, 39.95, t), chg = ss(40.3, 41.35, t); dusk("red", [[0, "#1b1030"], [0.5, "#5a1f45"], [1, "#d8583f"]]); c.save(); c.translate(0, u * 6); clouds(61, 6, 700, 1650, "#6d2a4a", "#c25a52", t * 8); c.restore(); stars(40, 700, 1);
  at(560, 1980, 1.36 + u * 0.012, 0, () => guy({ t: t > 41.4 ? 41.4 + (t - 41.4) * 0.35 : t, spread: 380, len: -230, wind: -70, open: talkR(t), mw: 24, glow: 1, lid: 0.25, angry: 1, look: [-0.2, 0.9], tilt: 0.03, R: [180, -580], L: [lerp(-130, -196, p), lerp(-900, -560, p)], bendL: 1, pointL: 1 }));
  const x = 285, y = 1262; c.fillStyle = RG(x, y, 90 + 230 * chg, "rgba(255,250,225,1)", [0.35, "rgba(255,190,90,.85)"], [1, "rgba(255,110,60,0)"]); if (chg > 0) c.fillRect(0, y - 420, 800, 840);
  if (chg > 0) for (let i = 0; i < 12; i++) { const k = 1 - ((t * 0.9 + rnd(i)) % 1), a = rnd(i + 4) * TAU; c.globalAlpha = chg * (1 - k); poly([[x + Math.cos(a) * 320 * k, y + Math.sin(a) * 320 * k], [x + Math.cos(a) * (320 * k + 46), y + Math.sin(a) * (320 * k + 46)]], null, 7, "#ffe9a8", true); } c.globalAlpha = 1;
}],
["b05_s02", 42, 45.2, (t, u0) => { const u = u0 + 0.14;   // already bursting on its first frame
  crater("crater"); const e = out(0, 1.1, u), hot = 1 - ss(0.15, 1.3, u);
  c.fillStyle = RG(540, 1330, 1500, `rgba(255,252,230,${hot})`, [0.35, `rgba(255,170,80,${hot * 0.9})`], [1, `rgba(190,40,40,${hot * 0.5})`]); c.fillRect(0, 0, W, H);
  if (hot > 0) speedLines(540, 1330, 300 + 700 * e, 70, "#fff6dc", 5, hot);
  c.save(); c.globalAlpha = 1 - ss(0.5, 1.4, u); poly([[540 - 210 * (1 - e * 0.6), 1400], [540 - 330 * (1 - e * 0.5), -50], [540 + 330 * (1 - e * 0.5), -50], [540 + 210 * (1 - e * 0.6), 1400]], G(0, 0, 0, 1400, "rgba(255,240,200,.25)", "rgba(255,250,225,.95)")); c.restore();
  for (let i = 0; i < 20; i++) { const a = -Math.PI * (0.06 + 0.88 * rnd(i + 2)), d = 500 + rnd(i * 3) * 900, r = e * 60 + d * (1 - Math.exp(-u * 1.7)) + u * 34, g = 520 * u * u * (0.5 + rnd(i) * 0.6), S = 260 + e * 620; puff(540 + Math.cos(a) * r * 0.75, 1400 + Math.sin(a) * r * 0.62 - 40 + u * 20, (S * (0.35 + rnd(i + 7) * 0.4)) * (0.6 + 0.4 * e + 0.05 * u) * 0.72, i * 3, i % 3 ? "#8a5a5e" : "#a5706a", i % 3 ? "#c58f7c" : "#e2ad8c", 6);
    if (i < 16) { const b = -Math.PI * (0.1 + 0.8 * rnd(i + 31)), v = 1100 + rnd(i + 8) * 900; slab(540 + Math.cos(b) * v * u * 0.75, 1350 + Math.sin(b) * v * u + g * 1.6, 0.8 + rnd(i + 12) * 1.5, u * (4 * rnd(i) - 2) * 2.2); } }
  dust(u, 12, 1800, 1500, 260, 80, 0.95, "#6d434c", "#a5706a");
}],
["b05_s03", 45.2, 49.2, (t, u) => {
  const z = 1.3 - 0.28 * ss(0, 4, u);
  cam(z, 540, 900, () => { still("top", () => {
      c.fillStyle = "#c98f6e"; c.fillRect(-100, -200, W + 200, H + 400); c.save(); c.globalAlpha = 0.35; for (let y = -200; y < 2200; y += 52) { poly([[-100, y], [1200, y]], null, 3, "#7a4640", true); for (let x = (Math.round(y / 52) % 2) * 60 - 100; x < 1200; x += 120) poly([[x, y], [x, y + 52]], null, 3, "#7a4640", true); } c.restore();
      [[-100, 190], [990, 1200]].forEach((r, s) => { for (let i = 0; i < 6; i++) { const y = i * 390 - 200; poly([[r[0], y], [r[1], y], [r[1], y + 370], [r[0], y + 370]], ["#8d4f4d", "#5b6a8c", "#a5683f"][i % 3], 7); for (let k = 1; k < 6; k++) poly([[r[0], y + k * 62], [r[1], y + k * 62]], null, 4, "#4a2c3c", true); const ax = s ? r[0] - 74 : r[1]; for (let k = 0; k < 7; k++) poly([[ax, y + k * 50], [ax + 74, y + k * 50], [ax + 74, y + k * 50 + 50], [ax, y + k * 50 + 50]], k % 2 ? "#f4ead6" : ["#d9553f", "#3f8478", "#e0a02f"][i % 3], 3); } });
      const ring = (R, k, f, lw) => { const p = []; for (let i = 0; i < 44; i++) { const a = (i / 44) * TAU, q = R * (1 - k / 2 + rnd(i + R) * k); p.push([540 + Math.cos(a) * q, 900 + Math.sin(a) * q]); } poly(p, f, lw); };
      for (let i = 0; i < 26; i++) { const a = (i / 26) * TAU + rnd(i) * 0.2, L = 520 + rnd(i + 2) * 230, p = [[540 + Math.cos(a) * 380, 900 + Math.sin(a) * 380]]; for (let k = 1; k <= 4; k++) { const q = 380 + ((L - 380) * k) / 4, b = a + (rnd(i * 5 + k) - 0.5) * 0.12; p.push([540 + Math.cos(b) * q, 900 + Math.sin(b) * q]); } poly(p, null, 9 - (i % 3) * 2, "#4a2838", true); }
      ring(440, 0.09, "#e0ae88", 8); ring(395, 0.05, "#8a5450", 6); ring(325, 0.05, "#70424a", 0); ring(245, 0.06, "#5b3542", 0); ring(160, 0.08, "#4b2a3b", 0);
      for (let i = 0; i < 34; i++) { const a = rnd(i) * TAU, q = 450 + rnd(i + 3) * 170; slab(540 + Math.cos(a) * q, 900 + Math.sin(a) * q, 0.24 + rnd(i + 6) * 0.42, rnd(i + 9) * TAU); }
    });
    for (let i = 0; i < 26; i++) { const a = rnd(i + 40) * TAU + u * 0.05, q = lerp(60, 380 + rnd(i) * 420, ss(-0.8, 4.5, u + rnd(i + 5) * 0.6)); puff(540 + Math.cos(a) * q, 900 + Math.sin(a) * q, (130 + rnd(i + 8) * 90) * (1 - ss(1.6, 4.4, u + rnd(i) * 1.6)), i, "#a8786f", "#d9a88c"); }
    for (let i = 0; i < 7; i++) { puff(540 + Math.cos(i * 0.9 + u * 0.3) * 66, 900 + Math.sin(i * 0.9 + u * 0.3) * 66, 104, i + 70, "#b58478", "#e6bb9c"); } c.globalAlpha = 1; });
  const g = Math.sin(t * 1.1) * 14; c.save(); c.globalAlpha = 0.34; at(790 + g, 480, 0.9, 0.5, () => blob([[-60, -190], [60, -190], [210, 130], [90, 190], [0, 150], [-90, 200], [-210, 120]], "#2b1230")); c.restore();
}],
["b06_s01", 49.2, 52.8, (t, u) => {
  crater("crater"); const cl = ss(49.2, 50.2, t);
  // the one untouched piece of street, on a pillar of rubble
  path("M392,1330 L688,1330 L650,1660 L600,1800 L470,1800 L430,1660 Z", "#7d4a4c", 8); path("M590,1330 L688,1330 L650,1660 L600,1800 L560,1800 Q620,1560 590,1330 Z", "#5b3542"); path("M430,1420 L480,1470 L460,1560 M600,1400 L570,1500 L610,1590", null, 6, "#4a2838");
  poly([[330, 1300], [420, 1244], [670, 1244], [752, 1300], [740, 1346], [340, 1346]], "#a5706a", 8); poly([[330, 1300], [420, 1244], [670, 1244], [752, 1300]], "#e8b98f", 8); path("M440,1300 L488,1244 M560,1300 L556,1244 M668,1300 L616,1244 M374,1272 L712,1272", null, 4, "#9a6656");
  at(540, 1290, 1.12, 0, () => girl({ bag: 1, L: [-112, -240], R: [100, -210], chew: talkG(t) || t < 49.75 ? undefined : u * 2, open: talkG(t), lid: 0.45 + blink(t, 51.3), mood: "flat", look: [0, 0.1], brow: -0.2 }));
  dust(u + 3, 12, 1830, 1500, 330, 130, 1 - 0.2 * cl, "#8a5a5e", "#c58f7c");
  if (cl < 1) { for (let i = 0; i < 16; i++) puff(rnd(i) * 1080 + (rnd(i) > 0.5 ? 1 : -1) * cl * 700, 300 + rnd(i + 5) * 1400, 360 * (1 - cl), i + 90, "#a8786f", "#d9a88c"); c.globalAlpha = 1; }
}],
["b06_s02", 52.8, 56, (t, u) => {
  c.save(); c.translate(0, -230); cam(1.35 + u * 0.02, 540, 1050, () => crater("crater")); c.restore(); c.fillStyle = "rgba(255,190,130,.18)"; c.fillRect(0, 0, W, H);
  const k = out(53.25, 54.1, t), y = lerp(1130, 560, k), z = 1 + u * 0.015;
  cam(z, 540, 900, () => {
    path("M-40,1990 L-40,1500 C160,1440 330,1500 420,1620 L520,1990 Z", "#f2bb3f", 12); path("M240,1500 C330,1510 390,1570 420,1620 L520,1990 L380,1990 Q360,1640 240,1500 Z", "#cf8f24");
    const arm = () => { path(`M1140,${y + 520} L1140,${y + 860} L${880},${y + 620} L${790},${y + 330} L${900},${y + 250} Z`, "#f2bb3f", 12); path(`M${760},${y + 330} L${890},${y + 222} L${936},${y + 290} L${806},${y + 402} Z`, "#cf8f24", 11); };
    at(420, 1330, 4.6, -0.05, () => { [[-26, -52, 0.5], [2, -60, -0.4], [28, -50, 0.9]].forEach((p) => peanut(p[0], p[1], 0.5, p[2])); });
    if (k > 0) peanut(560, y - 40, 3.4 + 0.2 * k, 0.32 + 0.05 * Math.sin(t * 2));
    path(`M${810},${y + 330} C${700},${y + 330} ${640},${y + 250} ${640},${y + 150} C${590},${y + 130} ${560},${y + 80} ${590},${y + 40} C${640},${y + 20} ${690},${y + 60} ${730},${y + 80} C${800},${y + 60} ${870},${y + 130} ${890},${y + 230} Z`, SKIN, 11); path(`M${640},${y + 150} C${620},${y + 190} ${560},${y + 190} ${520},${y + 160} C${486},${y + 126} ${510},${y + 84} ${556},${y + 100} C${600},${y + 116} ${640},${y + 110} ${700},${y + 150}`, SKIN, 11); path(`M${720},${y + 170} Q${760},${y + 160} ${790},${y + 190} M${700},${y + 220} Q${750},${y + 214} ${780},${y + 240}`, null, 8, "#c77f63"); arm();
    at(420, 1330, 4.6, -0.05, () => { path("M-44,-34 L-34,-46 L-22,-34 L-10,-46 L2,-34 L14,-46 L26,-34 L36,-46 L46,-34 L40,90 L-38,90 Z", "#c99a63", 2.6); path("M20,-34 L30,-44 L46,-34 L40,90 L18,90 Z", "#a87a48"); path("M-44,-34 L-34,-46 L-22,-34 L-10,-46 L2,-34 L14,-46 L26,-34 L36,-46 L46,-34 L40,90 L-38,90 Z", null, 2.6); path("M-24,-20 L-20,40 M4,-24 L6,30", null, 1.6, "#a87a48"); at(-8, 22, 0.46, 0.5, () => path("M0,-40 C22,-40 28,-20 18,-4 C14,2 14,6 20,14 C32,34 20,54 0,54 C-20,54 -32,34 -20,14 C-14,6 -14,2 -18,-4 C-28,-20 -22,-40 0,-40 Z", "#e2483d")); });
  });
  if (k > 0.75) { const s = ss(0.75, 1, k); [[300, y - 190, 1], [800, y - 260, 0.7], [860, y - 60, 0.5]].forEach((p, i) => at(p[0], p[1], s * p[2] * (0.85 + 0.15 * Math.sin(t * 5 + i)), 0, () => path("M0,-60 Q6,-6 60,0 Q6,6 0,60 Q-6,6 -60,0 Q-6,-6 0,-60 Z", "#fff6dc"))); }
}],
["b06_s03", 56, 59.4, (t, u) => {
  c.save(); c.translate(0, -60); cam(1.25, 540, 1000, () => crater("crater")); c.restore();
  const d = out(56.8, 58.8, t); // he sinks into frame behind her, soft and pale because he is out of focus
  if (d > 0) { soft(0.11, () => at(800, lerp(900, 1560, d), 0.74, 0.02 * Math.sin(t * 2), () => guy({ t, spread: 300, len: -170, wind: 30, float: 1, small: 1, lid: 0.02, angry: -0.5, open: t > 58 ? 0.55 : 0, mw: 16, look: [-0.8, 0.5], L: [-126, -560], R: [126, -560] }))); c.fillStyle = "rgba(243,185,138,.34)"; c.fillRect(0, 0, W, H); }
  dust(u + 5, 8, 1850, 1500, 420, 170, 0.7, "#8a5a5e", "#c58f7c");
  const up = ss(56.05, 56.36, t) - ss(56.5, 56.8, t), bite = t > 56.2 && t < 56.42, ate = t >= 56.4;
  at(420, 2030, 1.96, 0, () => { girl({ bag: 1, L: [-128, -250], R: [lerp(118, 30, up), lerp(-250, -432, up)], hold: !ate, open: bite ? 0.7 : 0, chew: ate && t < 58.6 ? (t - 56.4) * 2.3 : undefined, lid: 0.42 + blink(t, 57.7), mood: t > 58.6 ? "smile" : "flat", look: [0, 0], brow: -0.1 });
    if (t >= 56.4 && t < 56.8) { const v = t - 56.4; for (let i = 0; i < 6; i++) disc(10 + (rnd(i) - 0.5) * 330 * v, -440 + 260 * v * v * 4 - rnd(i + 3) * 160 * v, 5, 4, "#d99a4e", 2.5); } });
}],
];
function drawFrame(t) {
  t = clamp(t, 0, 59.3999); const f = Math.floor(t * 30 + 1e-3) / 30, s = SHOTS.find((q) => f < q[2] - 1e-4) || SHOTS[SHOTS.length - 1];
  c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.fillStyle = INK; c.fillRect(0, 0, W, H); c.save(); s[3](f, f - s[1]); c.restore();
}
window.drawFrame = drawFrame;
