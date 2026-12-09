// Hand-drawn timeline spines (signature move ③, sketch restyle 2026-12-09).
//
// Any element with [data-spine] gets a pen-drawn vertical line through its
// [data-spine-node] anchors (the old CSS dots, now invisible placeholders
// that only mark WHERE a node goes). Drawn client-side because the line has
// to follow the real, rendered entry heights. Seeded, so it is the same
// line on every visit.
//
//   data-spine            turn it on (value = seed, any number)
//   data-spine-tail="4"   rem of dry, broken, fading line after the last
//                         entry (the pen running out of ink)
//   data-spine-r="5"      node loop radius in px
//   data-spine-node="filled|open|muted"   on each anchor: node style
import { rnd } from '../utils/sketch';

const NS = 'http://www.w3.org/2000/svg';
const f = (n: number) => n.toFixed(1);

function el<K extends keyof SVGElementTagNameMap>(tag: K, attrs: Record<string, string>) {
  const e = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
  return e;
}

/** A loose pen loop (circle drawn in one go, overshooting its start). */
function loop(cx: number, cy: number, r: number, seed: number) {
  const n = 8;
  const a0 = rnd(seed, 1) * Math.PI * 2;
  let d = '';
  for (let k = 0; k <= n + 1; k++) {
    const a = a0 + (2 * Math.PI * 1.15 * k) / n;
    const rr = r * (1 + (rnd(seed, 10 + k) - 0.5) * 0.22);
    const x = cx + rr * Math.cos(a);
    const y = cy + rr * Math.sin(a);
    d += k ? ` L ${f(x)} ${f(y)}` : `M ${f(x)} ${f(y)}`;
  }
  return d;
}

function draw(host: HTMLElement) {
  host.querySelector(':scope > .spine')?.remove();
  const anchors = [...host.querySelectorAll<HTMLElement>('[data-spine-node]')].filter(
    (n) => n.offsetParent !== null && n.closest('[data-spine]') === host
  );
  if (!anchors.length) return;
  if (getComputedStyle(host).position === 'static') host.style.position = 'relative';
  // Measure in the host's OWN (untransformed) coordinates: the spine SVG is
  // drawn inside the host, so if an ancestor is rotated (the /now archive
  // sits on a tilted paper scrap) screen-space rects would drift away from
  // the line further down. offsetLeft/Top ignore transforms.
  const height = host.offsetHeight;
  if (!height) return;

  const rem = parseFloat(getComputedStyle(document.documentElement).fontSize);
  const seed = Number(host.dataset.spine) || 1;
  const r = Number(host.dataset.spineR) || 5;
  const nodes = anchors.map((a) => {
    let x = a.offsetWidth / 2;
    let y = a.offsetHeight / 2;
    for (let e: HTMLElement | null = a; e && e !== host; e = e.offsetParent as HTMLElement | null) {
      x += e.offsetLeft;
      y += e.offsetTop;
    }
    return { x, y, kind: a.dataset.spineNode || 'open' };
  });
  const x0 = nodes[0].x;
  const top = nodes[0].y - 0.8 * rem;
  // The line runs solid to the bottom of the last entry, then dries out.
  const last = Math.max(nodes[nodes.length - 1].y, height - 0.5 * rem);
  const tail = (Number(host.dataset.spineTail) || 4) * rem;
  // Slow hand drift + a little tremor; never more than ~1.5px off.
  // ...and the drift fades out near each node, so the line runs straight
  // through the middle of every loop.
  const nearest = (y: number) => Math.min(...nodes.map((n) => Math.abs(n.y - y)));
  const xAt = (y: number) => {
    const fade = Math.min(1, nearest(y) / 24);
    const drift = 0.9 * Math.sin(y / 61 + seed) + 0.5 * Math.sin(y / 19 + seed * 2) + (rnd(seed, Math.round(y)) - 0.5) * 0.35;
    return x0 + drift * fade * fade;
  };

  const svg = el('svg', { class: 'spine', 'aria-hidden': 'true' });

  // Main line: top → last node, with a pen lift (small gap, restart a hair
  // off) roughly every 260px, kept away from the nodes.
  const nearNode = (y: number) => nodes.some((n) => Math.abs(n.y - y) < r + 10);
  let d = '';
  let pen = false;
  let nextLift = top + 140 + rnd(seed, 3) * 160;
  for (let y = top, k = 0; y <= last; y += 9, k++) {
    if (y > nextLift && !nearNode(y)) {
      pen = false;
      y += 3 + rnd(seed, 50 + k) * 3;
      nextLift = y + 200 + rnd(seed, 60 + k) * 160;
    }
    d += `${pen ? ' L' : ' M'} ${f(xAt(y))} ${f(Math.min(y, last))}`;
    pen = true;
  }
  svg.append(el('path', { class: 'spine-line', d: d.trim() }));

  // Ink running out below the last node: dashes that get shorter, sparser
  // and fainter until nothing is left.
  let y = last;
  for (let k = 0; y < last + tail; k++) {
    const t = (y - last) / tail;
    const len = Math.max(1.5, 14 * (1 - t) * (0.7 + rnd(seed, 80 + k) * 0.6));
    svg.append(
      el('path', {
        class: 'spine-line spine-dry',
        d: `M ${f(xAt(y))} ${f(y)} L ${f(xAt(y + len))} ${f(y + len)}`,
        style: `opacity:${f(1 - t * 0.85)}`,
      })
    );
    y += len + 2 + t * 9 + rnd(seed, 90 + k) * 3;
  }

  // Nodes last, on top: page-colored fill hides the line inside the loop.
  nodes.forEach((n, i) => {
    svg.append(
      el('path', { class: `spine-node spine-${n.kind}`, d: loop(n.x, n.y, r, seed * 7 + i) + ' Z' }),
      el('path', { class: `spine-loop spine-${n.kind}`, d: loop(n.x, n.y, r, seed * 7 + i) })
    );
  });

  host.prepend(svg);
}

const hosts = [...document.querySelectorAll<HTMLElement>('[data-spine]')];
const redraw = () => hosts.forEach(draw);
redraw();
document.fonts?.ready.then(redraw);
// Re-measure whenever a spine's box changes (resize, a <details> opening).
const ro = new ResizeObserver(() => redraw());
hosts.forEach((h) => ro.observe(h));
