// Original characters. Girl: navy bob, red clip, mustard hoodie, paper bag. Guy: messy dark hair, shirt and tie, plum cloak lined in crimson.
const SKIN = "#ffdcc2", SKIN2 = "#eeb497";
function eye(x, y, w, h, o) {   // o: lid 0..1 closed from the top, iris, glow, look [x,y], angry
  const lid = clamp(o.lid || 0), lx = (o.look || [0, 0])[0] * w * 0.35, ly = (o.look || [0, 0])[1] * h * 0.3, s = o.side;
  const top = -h + 2 * h * lid, slant = (o.angry || 0) * h * 0.35 * s;
  if (lid > 0.66) { c.beginPath(); c.moveTo(x - w, y + h * 0.35); c.quadraticCurveTo(x, y + h * 0.75, x + w, y + h * 0.35); paint(null, h * 0.16); return; }
  const shape = () => { c.beginPath(); c.moveTo(x - w, y + top * 0.35 - slant); c.quadraticCurveTo(x - w * 0.6, y + top * 1.1 - slant * 0.6, x, y + top); c.quadraticCurveTo(x + w * 0.6, y + top * 1.1 + slant * 0.6, x + w, y + top * 0.35 + slant); c.quadraticCurveTo(x + w * 0.85, y + h * 0.95, x, y + h); c.quadraticCurveTo(x - w * 0.85, y + h * 0.95, x - w, y + top * 0.35 - slant); };
  shape(); paint("#fff"); c.save(); shape(); c.clip();
  const r = w * (o.irisR || 0.74), ix = x + lx, iy = y + h * 0.05 + ly, rh = h * (o.irisR ? o.irisR * 1.1 : 0.88);
  disc(ix, iy, r, rh, o.iris[0]); disc(ix, iy + rh * 0.38, r * 0.8, rh * 0.55, o.iris[1]); disc(ix, iy, r * 0.42, rh * 0.46, o.glow ? "#ffe9a8" : INK);
  if (!o.big) { c.fillStyle = "rgba(60,30,60,.22)"; } else c.fillStyle = "rgba(0,0,0,0)"; c.fillRect(x - w, y - h * 1.2, w * 2, h * (0.65 + lid * 1.6));
  disc(ix - r * 0.35, iy - rh * 0.42, r * 0.27, rh * 0.22, "#fff"); disc(ix + r * 0.36, iy + rh * 0.4, r * 0.13, rh * 0.1, "#fff"); c.restore();
  c.beginPath(); c.moveTo(x - w * 1.1, y + top * 0.3 - slant); c.quadraticCurveTo(x - w * 0.6, y + top * 1.14 - slant * 0.6, x, y + top * 1.03); c.quadraticCurveTo(x + w * 0.6, y + top * 1.14 + slant * 0.6, x + w * 1.1, y + top * 0.3 + slant); paint(null, h * 0.17);
}
function mouth(x, y, w, open, mood) {
  if (open > 0.1) { const h = w * (0.35 + open * 0.75); const d = `M${x - w},${y} Q${x},${y - w * 0.22} ${x + w},${y} Q${x + w * 0.8},${y + h * 1.5} ${x},${y + h * 1.5} Q${x - w * 0.8},${y + h * 1.5} ${x - w},${y} Z`;
    path(d, "#7d2436"); inside(d, () => disc(x, y + h * 1.6, w * 0.7, h * 0.7, "#e8788a")); path(d, null, w * 0.17); return; }
  const k = mood === "smile" ? 0.55 : mood === "frown" ? -0.45 : 0.04;
  c.beginPath(); c.moveTo(x - w * 0.8, y); c.quadraticCurveTo(x, y + w * k * 1.6, x + w * 0.8, y); paint(null, w * 0.17);
}
// ------------------------------------------------------------ girl
const HAIR = ["#28325c", "#3d4d8a", "#6f86c9"];
function girlHead(o) {
  const u = o.turn || 0, tx = u * 24, sway = o.sway || 0;
  path(`M-132,-30 C-140,-130 -70,-168 0,-168 C70,-168 140,-130 132,-30 C138,20 ${146 + sway},74 ${134 + sway},112 C104,132 78,128 60,112 L-60,112 C-78,128 -104,132 ${-134 + sway},112 C${-146 + sway},74 -138,20 -132,-30 Z`, HAIR[0], 6);
  path("M-24,90 L-22,150 L22,150 L24,90 Z", SKIN2, 5);
  const f = `M${-100 + tx * 0.2},-40 C${-108 + tx * 0.3},40 ${-66 + tx},100 ${tx},116 C${66 + tx},100 ${108 + tx * 0.3},40 ${100 + tx * 0.2},-40 C70,-100 -70,-100 ${-100 + tx * 0.2},-40 Z`;
  path(f, SKIN); inside(f, () => { path(`M-130,-120 L130,-120 L130,-6 Q0,34 -130,-6 Z`, SKIN2); disc(-66 + tx, 58, 22, 11, "rgba(240,120,110,.42)"); disc(66 + tx, 58, 22, 11, "rgba(240,120,110,.42)"); });
  path(f, null, 5);
  const e = { iris: ["#8a4a12", "#f0a834"], lid: o.lid, look: o.look };
  eye(-46 + tx - u * 3, 20, 29, 37, { ...e, side: -1 }); eye(46 + tx - u * 3, 20, 29, 37, { ...e, side: 1 });
  const b = o.brow || 0; path(`M${-70 + tx},${-34 - b * 14} Q${-48 + tx},${-46 - b * 14} ${-26 + tx},${-36 - b * 8}`, null, 6); path(`M${70 + tx},${-34 - b * 14} Q${48 + tx},${-46 - b * 14} ${26 + tx},${-36 - b * 8}`, null, 6);
  path(`M${tx * 1.3 - 3},54 L${tx * 1.3 + 4},57`, null, 4.5, "#c77f63");
  if (o.chew !== undefined) { const k = Math.sin(o.chew * TAU); disc(48 + tx + k * 3, 74 + k * 3, 24, 20, SKIN, 0); c.beginPath(); c.arc(50 + tx + k * 3, 74 + k * 3, 25, -0.5, 1.2); paint(null, 4.5); mouth(tx * 1.2 - 4 + k * 5, 82 + k * 3, 15, 0, "flat"); }
  else mouth(tx * 1.2, o.open > 0.1 ? 74 : 80, o.mw || 21, o.open || 0, o.mood);
  // fringe
  const fr = `M-128,6 C-138,-110 -72,-160 0,-160 C72,-160 138,-110 128,6 C118,-6 112,-26 108,-44 C104,-22 98,-10 88,2 C84,-14 78,-28 72,-40 C64,-24 56,-14 44,-6 C40,-20 34,-32 28,-42 C20,-26 8,-16 -6,-10 C-12,-22 -16,-34 -20,-44 C-28,-26 -40,-14 -54,-6 C-60,-18 -64,-30 -68,-42 C-74,-24 -82,-12 -92,0 C-100,-14 -106,-30 -108,-44 C-112,-24 -118,-8 -128,6 Z`;
  path(fr, HAIR[1]); inside(fr, () => { path("M-150,-60 Q0,-140 150,-60 L150,-40 Q100,-74 60,-62 Q20,-104 -30,-70 Q-80,-90 -150,-34 Z", HAIR[2]); path("M-150,-170 L-96,-170 Q-124,-80 -112,30 L-150,30 Z M150,-170 L104,-170 Q126,-80 116,30 L150,30 Z", HAIR[0]); });
  path(fr, null, 6);
  path(`M-126,-20 C-136,30 -134,80 ${-118 + sway},108 C-100,86 -98,40 -100,-10 Z`, HAIR[1], 5); path(`M126,-20 C136,30 134,80 ${118 + sway},108 C100,86 98,40 100,-10 Z`, HAIR[1], 5);
  at(76, -84, 1, 0.5, () => { path("M-28,-8 L28,-8 Q34,0 28,8 L-28,8 Q-34,0 -28,-8 Z", "#e2483d", 5); path("M-18,-3 L10,-3", null, 3.5, "#ff9c86"); });
}
function hand(x, y, a, s, point) { at(x, y, s, a, () => { if (point) path("M-14,-15 Q8,-20 14,-12 L48,-10 Q55,-4 48,3 L18,4 Q18,18 0,18 Q-16,16 -14,-15 Z", SKIN, 5); else { path("M-14,-15 Q10,-22 22,-10 Q28,4 16,15 Q0,22 -14,15 Z", SKIN, 5); path("M6,-15 Q14,-28 20,-20 Q20,-10 12,-6", SKIN, 4.5); path("M18,-1 L8,0 M16,7 L7,7", null, 3, "#c77f63"); } }); }
function paperBag(x, y, s, r) {
  at(x, y, s, r, () => { [[-22, -56, 0.4], [6, -62, -0.3], [26, -54, 0.9]].forEach((p) => peanut(p[0], p[1], 0.46, p[2]));
    path("M-44,-50 L-34,-60 L-22,-50 L-10,-60 L2,-50 L14,-60 L26,-50 L36,-60 L46,-50 L40,58 L-38,58 Z", "#c99a63", 5); path("M20,-50 L30,-58 L46,-50 L40,58 L18,58 Z", "#a87a48"); path("M-44,-50 L-34,-60 L-22,-50 L-10,-60 L2,-50 L14,-60 L26,-50 L36,-60 L46,-50 L40,58 L-38,58 Z", null, 5); at(-8, 10, 0.42, 0.5, () => path("M0,-40 C22,-40 28,-20 18,-4 C14,2 14,6 20,14 C32,34 20,54 0,54 C-20,54 -32,34 -20,14 C-14,6 -14,2 -18,-4 C-28,-20 -22,-40 0,-40 Z", "#e2483d")); });
}
// origin = ground between the feet; head centre is at y -520. o.R / o.L hand targets, o.walk phase, o.bag
function girl(o) {
  const w = o.walk === undefined ? 0 : Math.sin(o.walk * TAU), bob = o.walk === undefined ? 0 : -Math.abs(w) * 12;
  [-1, 1].forEach((s) => { const up = Math.max(0, w * s) * 40; at(s * 34, -up, 1, 0, () => { path(`M-22,-150 L-19,-24 L19,-24 L22,-150 Z`, SKIN, 5); path("M-20,-78 L-20,-20 L20,-20 L20,-78 Z", "#fff", 5); path("M-28,-26 Q0,-40 28,-26 Q38,2 30,10 L-30,10 Q-38,2 -28,-26 Z", "#e2483d", 5); path("M-33,0 L33,0 L30,11 L-30,11 Z", "#fff", 4); }); });
  at(0, bob, 1, 0, () => {
    path("M-70,-226 L-80,-130 Q-40,-112 -4,-124 L0,-150 L4,-124 Q40,-112 80,-130 L70,-226 Z", "#2c3658", 5);
    const L = o.L || [-104, -210], R = o.R || [104, -210];
    const body = "M-60,-396 C-84,-380 -100,-270 -98,-190 Q0,-164 98,-190 C100,-270 84,-380 60,-396 Q0,-420 -60,-396 Z";
    const armL = () => { const h = limb(-66, -360, L[0], L[1], 86, 54, 46, o.bendL || -1, "#e9ab2e", 5); hand(h[0], h[1], h[2], o.hs || 1, o.pointL); if (o.bag) paperBag(h[0] - 8, h[1] - 8, 0.95, o.bagR || -0.1); };
    if (o.bagBehind) armL();
    path(body, "#f2bb3f"); inside(body, () => { path("M30,-420 L110,-420 L110,-150 L46,-150 Q70,-280 30,-420 Z", "#cf8f24"); }); path(body, null, 5);
    path("M-44,-262 L44,-262 Q56,-222 50,-206 L-50,-206 Q-56,-222 -44,-262 Z", "#e0a22c", 4.5);
    path("M-76,-392 C-60,-436 60,-436 76,-392 C50,-366 -50,-366 -76,-392 Z", "#cf8f24", 5); path("M-18,-372 L-22,-320 M18,-372 L22,-326", null, 5, "#fff");
    if (!o.bagBehind) armL();
    at(0, -520 + (o.nod || 0), 1, o.tilt || 0, () => girlHead(o));
    const h = limb(66, -360, R[0], R[1], 86, 54, 46, o.bendR || 1, "#e9ab2e", 5); if (o.hold) peanut(h[0] + 14, h[1] - 22, 0.62, 0.5); hand(h[0], h[1], h[2], o.hs || 1);
  });
}
function girlBack(o) {  // head and shoulders from behind
  c.save(); c.translate(0, -44);
  path("M-150,330 C-150,210 -90,170 0,166 C90,170 150,210 150,330 Z", "#f2bb3f", 6); path("M-86,186 C-60,130 60,130 86,186 C50,232 -50,232 -86,186 Z", "#cf8f24", 6); c.restore();
  const d = "M-134,-20 C-142,-130 -72,-170 0,-170 C72,-170 142,-130 134,-20 C142,40 146,90 132,122 C90,146 -90,146 -132,122 C-146,90 -142,40 -134,-20 Z";
  path(d, HAIR[1]); inside(d, () => { path("M-160,-60 Q0,-130 160,-60 L160,-34 Q80,-84 0,-62 Q-80,-84 -160,-30 Z", HAIR[2]); path("M60,-180 L160,-180 L160,150 L70,150 Q120,0 60,-180 Z", HAIR[0]); path("M-70,120 L-62,40 M-20,136 L-18,50 M34,136 L30,50", null, 4, HAIR[0]); }); path(d, null, 6);
}
// ------------------------------------------------------------ guy
const GH = ["#1d1b2b", "#39364f", "#6b6790"];
function guyHead(o) {
  const u = o.turn || 0, tx = u * 24, k = clamp((o.wind || 0) * 0.16, -40, 46);
  path(`M-104,20 C-134,-30 -132,-60 ${-150 + k},-84 L-112,-86 C-116,-116 -108,-132 ${-116 + k},-158 L-72,-138 C-60,-164 -44,-172 ${-34 + k},-196 L-8,-160 C14,-178 36,-182 ${62 + k},-190 L58,-150 C82,-150 100,-150 ${126 + k},-150 L104,-112 C120,-100 132,-90 ${152 + k},-72 L118,-56 C126,-20 118,0 104,24 Z`, GH[0], 5);
  path("M-34,80 L-38,170 L38,170 L34,80 Z", SKIN2, 5);
  [-1, 1].forEach((s) => path(`M${s * 92 + tx * 0.2},-6 C${s * 116},-18 ${s * 116},34 ${s * 88},38 Z`, SKIN2, 5));
  const f = `M${-92 + tx * 0.2},-50 C${-98 + tx * 0.2},30 ${-70 + tx * 0.8},86 ${-22 + tx},124 Q${tx},138 ${22 + tx},124 C${70 + tx * 0.8},86 ${98 + tx * 0.2},30 ${92 + tx * 0.2},-50 C60,-110 -60,-110 ${-92 + tx * 0.2},-50 Z`;
  path(f, SKIN); inside(f, () => { path("M-120,-130 L120,-130 L120,-22 Q60,2 20,-14 Q-40,10 -120,-20 Z", SKIN2); path(`M60,-60 L120,-60 L120,140 L${20 + tx},140 Q80,70 60,-60 Z`, SKIN2); });
  path(f, null, 5);
  const e = { iris: o.glow ? ["#b0261c", "#ff8a3d"] : ["#4a2670", "#9a63d8"], lid: o.lid === undefined ? 0.2 : o.lid, look: o.look, glow: o.glow, irisR: o.small ? 0.42 : 0.7 }, an = o.angry === undefined ? 0.5 : o.angry;
  eye(-42 + tx - u * 3, 14, 27, 22, { ...e, side: -1, angry: an }); eye(42 + tx - u * 3, 14 + (o.twitch || 0), 27, 22 - (o.twitch || 0), { ...e, side: 1, angry: an });
  path(`M${-76 + tx},${-22 + 6 * (1 - an)} L${-20 + tx},${-22 + an * 20}`, null, 9); path(`M${76 + tx},${-22 + 6 * (1 - an)} L${20 + tx},${-22 + an * 20}`, null, 9);
  path(`M${tx * 1.5 - 4},46 L${tx * 1.5 + 7},56 L${tx * 1.5 - 3},58`, null, 4.5, "#c77f63");
  mouth(tx * 1.2, 88, o.mw || 22, o.open || 0, o.mood || "flat");
  const fr = `M-106,24 C-124,-50 -104,-136 -20,-148 C60,-156 116,-110 108,24 C100,8 92,-14 88,-40 C82,-24 74,-14 62,-6 C60,-28 52,-48 42,-66 C36,-34 22,-14 -2,6 C2,-20 -2,-42 -10,-62 C-24,-36 -40,-20 -62,-10 C-60,-26 -64,-40 -70,-52 C-80,-30 -88,-4 -106,24 Z`;
  path(fr, GH[1]); inside(fr, () => { path("M-130,-70 L-60,-104 L-46,-84 L0,-116 L20,-92 L70,-112 L130,-60 L130,-46 L74,-90 L24,-70 L-2,-94 L-46,-62 L-66,-80 L-130,-44 Z", GH[2]); path("M84,-160 L140,-160 L140,40 L104,40 Q112,-60 84,-160 Z", GH[0]); }); path(fr, null, 5);
  if (o.vein) at(-74, -70, 0.9 * o.vein, 0.2, () => path("M-20,-6 Q-6,-6 -6,-20 M6,-20 Q6,-6 20,-6 M20,6 Q6,6 6,20 M-6,20 Q-6,6 -20,6", null, 9, "#e2483d"));
}
// cloak seen from the front (crimson lining) or the back (plum). spread widens it, wind pushes the hem sideways
function cloak(t, spread, len, wind, back) {
  const n = 9, hem = []; for (let i = 0; i <= n; i++) { const k = i / n; hem.push([lerp(-spread, spread, k) + wind * (0.6 + 0.4 * Math.sin(t * 2.1 + i)), len + Math.sin(t * 3.1 + i * 1.3) * 22 + (i % 2 ? 34 : -10) - Math.abs(wind) * 0.35 * k]); }
  const p = [[-96, -900], [-150, -760], [lerp(-150, hem[0][0], 0.55), lerp(-760, hem[0][1], 0.5)], ...hem, [lerp(150, hem[n][0], 0.55), lerp(-760, hem[n][1], 0.5)], [150, -760], [96, -900]];
  blob(p, back ? "#43264f" : "#a92c3c", 7);
  c.save(); blob(p); c.clip();
  for (let i = 1; i < n; i += 2) { const h = hem[i], h2 = hem[i + 1]; c.beginPath(); c.moveTo(lerp(-90, 90, i / n), -860); c.quadraticCurveTo(lerp(-150, h[0], 0.4), lerp(-860, h[1], 0.5), h[0], h[1] + 40); c.lineTo(h2[0], h2[1] + 40); c.quadraticCurveTo(lerp(-90, h2[0], 0.5), lerp(-860, h2[1], 0.5), lerp(-90, 90, i / n) + 14, -860); paint(back ? "#301a3b" : "#7f1c30"); }
  c.restore(); blob(p, null, 7);
}
// origin = ground between the feet; head centre at y -1010
function collar() {
  path("M-74,-868 C-92,-920 -96,-946 -88,-962 L-34,-868 Z M74,-868 C92,-920 96,-946 88,-962 L34,-868 Z", "#43264f", 6);
}
function guy(o) {
  const t = o.t || 0;
  cloak(t, o.spread || 260, o.len === undefined ? -60 : o.len, o.wind || 0, false);
  const fl = o.float || 0;
  [-1, 1].forEach((s) => at(s * 40, -470, 1, s * -0.03 + fl * (s > 0 ? 0.16 : -0.05), () => { path("M-38,0 L-28,430 L26,430 L40,0 Z", "#2a2738", 6); path("M4,30 L6,424 L26,430 L40,0 Z", "#1b1927"); path("M-30,424 Q0,410 28,424 Q44,452 38,470 L-36,470 Q-42,446 -30,424 Z", "#5a3324", 6); }));
  const b = "M-96,-868 C-108,-760 -86,-600 -82,-450 L82,-450 C86,-600 108,-760 96,-868 Q0,-906 -96,-868 Z";
  path(b, "#fbf6ee"); inside(b, () => path("M34,-900 L130,-900 L130,-440 L50,-440 Q74,-650 34,-900 Z", "#d3c9d6")); path(b, null, 6);
  path("M-82,-476 L82,-476 L82,-448 L-82,-448 Z", "#5a3324", 5); path("M-12,-474 L12,-474 L12,-450 L-12,-450 Z", "#e0b04a", 4);
  path("M-16,-866 L16,-866 L10,-836 L24,-640 L0,-610 L-24,-640 L-10,-836 Z", "#33304a", 5);
  const L = o.L || [-150, -520], R = o.R || [150, -520];
  const arm = (s, q, bend, pt) => { const h = limb(s * 88, -826, q[0], q[1], 172, 64, 48, bend, "#fbf6ee", 6); hand(h[0], h[1], h[2], 1.35, pt); };
  arm(-1, L, o.bendL || 1, o.pointL); 
  if (!o.armFront) arm(1, R, o.bendR || -1, o.pointR);
  path("M-150,-792 C-150,-880 -80,-920 0,-884 C80,-920 150,-880 150,-792 C110,-820 60,-826 26,-812 L0,-792 L-26,-812 C-60,-826 -110,-820 -150,-792 Z", "#43264f", 6); path("M80,-896 C130,-880 150,-850 150,-792 C126,-812 100,-820 76,-822 Q104,-860 80,-896 Z", "#301a3b"); disc(0, -808, 17, null, "#e0b04a", 5);
  if (o.armFront) arm(1, R, o.bendR || -1, o.pointR);
  at(0, -1010, 1, o.tilt || 0, () => guyHead(o));
  collar();
}
function guyBack(o) {
  [-1, 1].forEach((s) => { path(`M${s * 40 - 30},-200 L${s * 40 - 26},-20 L${s * 40 + 26},-20 L${s * 40 + 30},-200 Z`, "#2a2738", 6); path(`M${s * 40 - 34},-34 L${s * 40 + 34},-34 L${s * 40 + 38},4 L${s * 40 - 38},4 Z`, "#5a3324", 6); });
  cloak(o.t, o.spread || 220, -110, o.wind || 0, true);
  const k = o.k || 0; path(`M-104,-960 C-132,-1000 -132,-1050 ${-150 + k},-1084 L-112,-1090 C-116,-1116 -108,-1142 ${-116 + k},-1160 L-72,-1142 L${-34 + k},-1200 L-8,-1160 L${62 + k},-1194 L58,-1150 L${126 + k},-1152 L104,-1112 L${152 + k},-1072 L118,-1056 C124,-1000 116,-970 90,-930 L60,-950 L40,-920 L6,-946 L-30,-918 L-56,-948 Z`, GH[1], 6);
  path("M-150,-790 C-160,-900 -90,-960 -60,-944 Q0,-912 60,-944 C90,-960 160,-900 150,-790 Q0,-740 -150,-790 Z", "#54305f", 6);
}
