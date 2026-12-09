import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';

// PREVIEW_BASE is only used while the site is previewed from the harness
// pages server; unset it for the real deployment later.
const base = process.env.PREVIEW_BASE || '/';

// Markdown images written as ![alt](./img.png "Caption") get a visible
// <figcaption> under them (the quoted title). Alt stays screen-reader-only.
function rehypeFigureCaptions() {
  const walk = (node) => {
    if (!node.children) return;
    node.children = node.children.map((child) => {
      if (
        child.tagName === 'p' &&
        child.children?.filter((c) => c.type !== 'text' || c.value.trim()).length === 1 &&
        child.children.find((c) => c.tagName === 'img')?.properties?.title
      ) {
        const img = child.children.find((c) => c.tagName === 'img');
        const caption = img.properties.title;
        delete img.properties.title;
        return {
          type: 'element',
          tagName: 'figure',
          properties: {},
          children: [
            img,
            {
              type: 'element',
              tagName: 'figcaption',
              properties: {},
              children: [{ type: 'text', value: caption }],
            },
          ],
        };
      }
      walk(child);
      return child;
    });
  };
  return (tree) => walk(tree);
}

// Links inside Markdown content that leave the site open in a new tab.
// Mirrors src/utils/links.ts (isExternal): absolute http(s) URLs get
// target="_blank" + rel="noopener noreferrer"; relative links, in-page
// anchors and local files are left alone (normal site navigation).
function rehypeExternalLinks() {
  const isExternal = (href) => !!href && /^https?:\/\//i.test(href);
  const walk = (node) => {
    if (!node.children) return;
    for (const child of node.children) {
      if (child.tagName === 'a' && isExternal(child.properties?.href)) {
        child.properties.target = '_blank';
        child.properties.rel = ['noopener', 'noreferrer'];
      }
      walk(child);
    }
  };
  return (tree) => walk(tree);
}

// Sketch layer in Markdown: a thematic break (---) becomes a short hand-drawn
// wavy pen line (kept as role="separator"), and every blockquote gets a
// hand-drawn bracket on its left instead of a ruled border. Seeded, so the
// strokes are stable across builds.
function rehypePenMarks() {
  const r = (i, k) => {
    const x = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453;
    return x - Math.floor(x);
  };
  const f = (n) => n.toFixed(1);
  const svg = (cls, viewBox, d) => ({
    type: 'element',
    tagName: 'svg',
    properties: { className: [cls], viewBox, preserveAspectRatio: 'none', ariaHidden: 'true' },
    children: [{ type: 'element', tagName: 'path', properties: { d, vectorEffect: 'non-scaling-stroke' }, children: [] }],
  });
  const wave = (s) => {
    let d = '';
    for (let k = 0; k <= 16; k++) {
      const x = k * 6.25;
      const y = 5 + Math.sin(k * 0.9 + s) * 2.4 + (r(s, k) - 0.5) * 0.8;
      d += `${k ? ' L' : 'M'} ${f(x)} ${f(y)}`;
    }
    return d;
  };
  const bracket = (s) =>
    `M ${f(8 + r(s, 1))} ${f(0.5 + r(s, 2))} C 3 1.5, 2 5, ${f(2.4 + r(s, 3) * 0.6)} 18 L ${f(1.8 + r(s, 4) * 0.8)} 82 C 2 95, 3 98.5, ${f(8 + r(s, 5))} ${f(99.5 - r(s, 6))}`;
  return (tree) => {
    let n = 0;
    const walk = (node) => {
      if (!node.children) return;
      node.children = node.children.map((c) => {
        if (c.tagName === 'hr') {
          n++;
          return { type: 'element', tagName: 'div', properties: { className: ['pen-rule'], role: 'separator' }, children: [svg('pen-rule-line', '0 0 100 10', wave(n))] };
        }
        if (c.tagName === 'blockquote') {
          n++;
          c.children.unshift(svg('quote-bracket', '0 0 10 100', bracket(n)));
        }
        walk(c);
        return c;
      });
    };
    walk(tree);
  };
}

export default defineConfig({
  // Canonical origin for sitemap/RSS/OpenGraph URLs. Set to the live
  // Cloudflare Pages URL; swap for a custom domain here when you add one.
  site: 'https://jakubpieczonka.pages.dev',
  base,
  output: 'static',
  integrations: [
    sitemap({
      // The styleguide is a working tool, not content — keep it out of
      // search engines' view.
      filter: (page) => !page.includes('/styleguide'),
    }),
  ],
  markdown: {
    // Dual-theme code highlighting; global.css switches on data-theme so
    // code blocks follow the site's light/dark toggle.
    shikiConfig: {
      themes: { light: 'github-light', dark: 'github-dark' },
      defaultColor: false,
    },
    remarkPlugins: [remarkMath],
    rehypePlugins: [rehypeFigureCaptions, rehypeExternalLinks, rehypePenMarks, rehypeKatex],
  },
});
