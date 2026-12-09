// Build-time generators for the hand-drawn landscape (horizon hills at the
// page bottom, sky strokes at the top). Everything is seeded, so every
// build draws exactly the same lines. Output = SVG path strings in the
// caller's viewBox units; styling (color/opacity/stroke) lives in CSS tokens.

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
