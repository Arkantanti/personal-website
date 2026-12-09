// Build-time generators for the sketch layer: scrap outlines, pen loops,
// underlines, dashes, plus the (currently unused) landscape hills + sky.
// Everything is seeded, so every build draws exactly the same lines.
// Output = SVG path strings in the caller's viewBox units; styling
// (color/opacity/stroke) lives in CSS tokens.

/** Stable pseudo-random in [0, 1). */
export const rnd = (seed: number, k: number) => {
  const x = Math.sin(seed * 12.9898 + k * 78.233) * 43758.5453;
  return x - Math.floor(x);
};

const f = (n: number) => n.toFixed(1);

type Wave = { a: number; freq: number; phase: number };

/** A gentle curve: base height plus a few summed sine waves. */
function curve(base: number, waves: Wave[]) {
  return (x: number) => base + waves.reduce((y, w) => y + w.a * Math.sin(x * w.freq + w.phase), 0);
}

/**
 * Pen line along y(x) from x0 to x1, lifted a couple of times (small gaps
 * or overlaps where the pen restarts), with a slight hand tremor.
 */
function penLine(y: (x: number) => number, x0: number, x1: number, seed: number, step = 14) {
  const lifts = [0.22 + rnd(seed, 1) * 0.15, 0.55 + rnd(seed, 2) * 0.2].map((t) => x0 + (x1 - x0) * t);
  let d = '';
  let x = x0;
  let k = 0;
  let pen = false;
  while (x <= x1) {
    const yy = y(x) + (rnd(seed, 10 + k) - 0.5) * 1.6;
    if (!pen) {
      d += ` M ${f(x)} ${f(yy)}`;
      pen = true;
    } else {
      d += ` L ${f(x)} ${f(yy)}`;
    }
    // Pen lift: stop, then restart a little back (overlap) or ahead (gap).
    if (lifts.length && x >= lifts[0]) {
      lifts.shift();
      pen = false;
      x += (rnd(seed, 50 + k) - 0.6) * 10;
    }
    x += step;
    k++;
  }
  return d.trim();
}

export type Ridge = { fill: string; line: string; hatch: string };

/**
 * Horizon hills in a 0..w × 0..h box, back to front. Each ridge returns:
 * fill (bg-colored, so nearer hills hide farther lines), line (the pen
 * outline) and hatch (short diagonal shading strokes on the shadow side,
 * light coming from the left).
 */
export function hills(w: number, h: number, seed = 7): Ridge[] {
  // Rolling hills (long, soft waves — no jagged peaks). hatch = how many
  // shading clusters the ridge may get (far ridge: none).
  const specs = [
    { base: 0.6, amp: 0.08, hatch: 0, len: 0 },
    { base: 0.71, amp: 0.065, hatch: 4, len: 10 },
    { base: 0.81, amp: 0.05, hatch: 5, len: 13 },
    { base: 0.91, amp: 0.03, hatch: 6, len: 15 },
  ];
  return specs.map((s, i) => {
    const sd = seed * 10 + i;
    const y = curve(s.base * h, [
      { a: s.amp * h, freq: (2 * Math.PI) / (w * (0.45 + rnd(sd, 1) * 0.2)), phase: rnd(sd, 2) * 6.28 },
      { a: s.amp * h * 0.35, freq: (2 * Math.PI) / (w * (0.16 + rnd(sd, 3) * 0.06)), phase: rnd(sd, 4) * 6.28 },
    ]);

    let fill = `M 0 ${f(y(0))}`;
    for (let x = 12; x <= w; x += 12) fill += ` L ${f(x)} ${f(y(x))}`;
    fill += ` L ${w} ${h} L 0 ${h} Z`;

    const line = penLine(y, -4, w + 4, sd);

    // Shading: small clusters of 3–5 parallel diagonal strokes, placed only
    // where the slope falls away to the right (shadow side, light from the
    // left) — like quick pen hatching, not rain.
    let hatch = '';
    const slope = (x: number) => (y(x + 3) - y(x - 3)) / 6;
    const spots: number[] = [];
    for (let x = 30; x < w - 30; x += 6) if (slope(x) > 0.05) spots.push(x);
    for (let c = 0; c < s.hatch && spots.length; c++) {
      const x0 = spots[Math.floor(rnd(sd, 400 + c) * spots.length)];
      const n = 3 + Math.floor(rnd(sd, 500 + c) * 3);
      for (let k = 0; k < n; k++) {
        const x = x0 + k * 6;
        const len = s.len * (1 - k / (n + 1)) * (0.8 + rnd(sd, 600 + c * 7 + k) * 0.4);
        const top = y(x) + 3;
        hatch += ` M ${f(x)} ${f(top)} L ${f(x - len * 0.6)} ${f(top + len)}`;
      }
    }
    return { fill, line, hatch: hatch.trim() };
  });
}

/** Loose sky strokes hanging near the top edge (no fills, just pen lines). */
export function skyLines(w: number, seed = 3): string[] {
  const rows = [12, 26, 42];
  return rows.map((base, i) => {
    const sd = seed * 10 + i;
    const y = curve(base, [
      { a: 4 + i * 1.5, freq: (2 * Math.PI) / (w * (0.18 + rnd(sd, 1) * 0.08)), phase: rnd(sd, 2) * 6.28 },
      { a: 2, freq: (2 * Math.PI) / (w * 0.06), phase: rnd(sd, 3) * 6.28 },
    ]);
    return penLine(y, -4, w + 4, sd, 18);
  });
}

// Hand-drawn scrap outline: a wobbly quadrilateral in a 0–100 box
// (stretched to the tile; stroke stays crisp via non-scaling-stroke).
// Seeded, so every build draws the same shapes.
export function roughRect(seed: number) {
  const r = (k: number) => {
    const x = Math.sin(seed * 12.9898 + k * 78.233) * 43758.5453;
    return x - Math.floor(x) - 0.5; // −0.5…0.5
  };
  const j = 1.6; // corner jitter (box units)
  const c = [
    [r(1) * j, r(2) * j],
    [100 + r(3) * j, r(4) * j],
    [100 + r(5) * j, 100 + r(6) * j],
    [r(7) * j, 100 + r(8) * j],
  ];
  // Two bumps per edge. The box is stretched far more horizontally than
  // vertically, so horizontal edges need more (y) jitter to wobble visibly.
  const f = (n: number) => n.toFixed(2);
  let d = `M ${f(c[0][0])} ${f(c[0][1])}`;
  for (let i = 0; i < 4; i++) {
    const a = c[i];
    const b = c[(i + 1) % 4];
    const horiz = i % 2 === 0;
    const jx = horiz ? 1.2 : 1.6;
    const jy = horiz ? 5 : 1.2;
    const at = (t: number, k: number) => [
      a[0] + (b[0] - a[0]) * t + r(k) * jx,
      a[1] + (b[1] - a[1]) * t + r(k + 1) * jy,
    ];
    const m1 = at(0.3, 10 + i * 4);
    const m2 = at(0.7, 12 + i * 4);
    const e = at(0.5, 30 + i * 2);
    d += ` Q ${f(m1[0])} ${f(m1[1])}, ${f(e[0])} ${f(e[1])}`;
    d += ` Q ${f(m2[0])} ${f(m2[1])}, ${f(b[0])} ${f(b[1])}`;
  }
  // Overshoot past the start, like a pen that didn't quite stop.
  d += ` L ${f(c[0][0] + 6 + r(20) * 3)} ${f(c[0][1] + r(21) * 2)}`;
  return d;
}

/** Seed from a string (so e.g. each page title gets its own stroke). */
export const seedOf = (s: string) => [...s].reduce((h, c) => (h * 31 + c.charCodeAt(0)) % 9973, 7);

/**
 * A loose pen loop around a box, in a 0..100 × 0..100 viewBox meant to be
 * stretched over the thing it circles (use vector-effect non-scaling-stroke).
 * Starts near the top, goes round once and overshoots past the start.
 */
export function handLoop(seed: number) {
  const pts: [number, number][] = [];
  const n = 9;
  // Start (and overshoot) near the top, so the pen's crossing never cuts
  // through the circled word's first or last letter.
  const a0 = Math.PI * (1.35 + rnd(seed, 1) * 0.15);
  for (let k = 0; k <= n + 1; k++) {
    const a = a0 + (2 * Math.PI * 1.12 * k) / n;
    const rr = 1 + (rnd(seed, 10 + k) - 0.3) * 0.08; // wobbles mostly outward
    pts.push([50 + 50 * rr * Math.cos(a), 50 + 50 * rr * Math.sin(a) * (k > n ? 0.9 : 1)]);
  }
  return smooth(pts);
}

/**
 * Underline swoosh in a 0..100 × 0..20 viewBox (stretched to the word):
 * one stroke rising slightly to the right, then a short flick back.
 */
export function penSwoosh(seed: number) {
  const y0 = 12 + (rnd(seed, 1) - 0.5) * 4;
  const pts: [number, number][] = [];
  for (let k = 0; k <= 6; k++) {
    const t = k / 6;
    pts.push([t * 100, y0 - t * 5 + Math.sin(t * Math.PI * (1.3 + rnd(seed, 2))) * 2.5 + (rnd(seed, 10 + k) - 0.5) * 1.5]);
  }
  const main = smooth(pts);
  const end = pts[pts.length - 1];
  const flick = `M ${f(end[0] - 2)} ${f(end[1] + 2.5)} Q ${f(70)} ${f(end[1] + 9)}, ${f(38 + rnd(seed, 3) * 10)} ${f(y0 + 5)}`;
  return { main, flick };
}

/** Catmull-Rom through points → SVG cubic path. */
export function smooth(pts: [number, number][]) {
  let d = `M ${f(pts[0][0])} ${f(pts[0][1])}`;
  const P = [pts[0], ...pts, pts[pts.length - 1]];
  for (let i = 1; i < P.length - 2; i++) {
    const [p0, p1, p2, p3] = [P[i - 1], P[i], P[i + 1], P[i + 2]];
    d += ` C ${f(p1[0] + (p2[0] - p0[0]) / 6)} ${f(p1[1] + (p2[1] - p0[1]) / 6)}, ${f(p2[0] - (p3[0] - p1[0]) / 6)} ${f(p2[1] - (p3[1] - p1[1]) / 6)}, ${f(p2[0])} ${f(p2[1])}`;
  }
  return d;
}
