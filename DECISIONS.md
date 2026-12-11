# DECISIONS.md — phase-by-phase log

Living summary of decisions + rationale (not a transcript). Companion to
CLAUDE.md (which holds the durable contract). Update at end of every phase and
whenever a decision changes.

## Phase 0 — Discovery (2026-08-07) — COMPLETE

### DECISIONS LOG
- **Purpose (priority order):** (1) identification page — contact, ongoing
  projects, resume; (2) blog. Friends are occasional visitors.
- **Audience:** researchers Jakub reaches out to (he links the site),
  researchers who find his work, friends following blog + /now.
- **Guiding idea:** simple, not overwhelming — fewer pages rather than more.
- **Pages:** Home (about + contact folded in) · Projects · Blog · /now ·
  /now archive. No separate About or Contact page.
- **Resume:** downloadable PDF (already exists). Rationale: Projects page is
  the living HTML version of his work, so no HTML CV needed.
- **Content:** realistic placeholders for projects/posts to preview layout —
  never shipped. First real blog post ~2026-08-14.
- **Stack:** Astro + Tailwind, static, Markdown/MDX. Owner writes Markdown.
  Blog posts must render in the site's own typography (tokens), not plain md.
- **Deployment:** deferred until after build. Build on devbox at
  `~/projects/personal-site`. Owner buys domain + picks hosting later.
- **Substack:** possible blog connection — decision deferred; cross-posting
  ease is NOT a constraint on the stack.
- **Aesthetic adjectives:** original, dark, innovative, mostly warm (could be
  cold), precise, organized, straight to the point.
- **Avoid:** overwhelming, playful, template-y, cute.
- **Color/type:** no instincts yet — decide in Phases 1–2.
- **Name on site:** Jakub Pieczonka.

### Open questions
- Warm vs cold palette — owner said "mostly warm but could also be cold";
  resolve during reference synthesis / token tuning.
- Blog ↔ Substack relationship — deferred.
- Domain name + hosting — deferred until after build.

## Phase 1 — Reference intake & synthesis — COMPLETE (2026-08-07)

### SYNTHESIS (full art direction lives in CLAUDE.md — durable contract)
- Vibe: "a dim, warm room where the work speaks" — espresso-black ground,
  cream text, one warm accent, tile-board Home, display-serif titles, mono
  machinery, timeline spines, near-still motion, low density.
- Signature moves (originality budget): ① tile-board home ② huge
  display-serif titles ③ timeline + mono date rails. Nothing else gets to
  be original.
- Owner said "synthesize" after 5 refs; approved direction implicitly —
  formal review at Phase 2 styleguide where everything is tunable.
- **Site defaults to DARK theme** (owner, 2026-08-07). Light mode still
  required and fully designed per hard constraints.
- **Research area: AI** — placeholder content should sound plausible for an
  AI researcher.
### Reference 1 — samuelratnam.xyz (owner likes: simplicity, immediate focus
on what matters, original aesthetic; explicitly do NOT steal its dark-hacker
theme)
- BORROW: content-centered layout w/ nav in a thin fixed side rail; /now as
  2:1 grid (entry + quiet archive sidebar); low density, tiny mono metadata;
  originality via ONE committed signature move (theirs: ASCII ocean +
  page-dot minimap — ours must differ); mono-for-UI vs serif-for-prose type
  contrast as the hierarchy mechanism; near-zero motion (200–300ms hovers).
- NOT COPY: the hacker costume (cold navy #0a0a18, ASCII art, terminal vibe —
  owner vetoed + palette should be warm); rotated vertical nav text
  (legibility tax); low-contrast gray links (~50% opacity, fails AA); minimap
  of every URL; sprawling /chaos energy.
- Distilled: radical focus + one signature move + mono/serif contrast on a
  dark ground, re-skinned warm and non-hacker.

### Reference 2 — CV-timeline screenshot (owner likes the timeline style,
wants it for Projects and possibly the /now archive)
- BORROW: two-rail timeline anatomy (mono dates + node markers in a left
  gutter on a thin line, content right); nested sub-entries under a parent;
  a distilled one-line "status →"/"Bottom Line" closing each entry;
  progressive disclosure (older items behind an expander, not endless
  scroll); hierarchy via size/weight/muting + whitespace, no boxes/cards;
  3-line compressed intro statement above the timeline.
- NOT COPY: pale ice-blue corporate palette (but hint: LIGHT theme = tinted
  paper, not pure white); CPO-brag tone (entries should state what a thing
  is + where it stands); fading old entries to ~40% opacity (fails AA — use
  the explicit expander instead).
- Plan: timeline is the organizing spine for anything chronological
  (Projects page, /now archive).

### Reference 3 — bento-grid personal site screenshot (owner: take ONLY the
grid idea — huge grid tiles acting as tabs/nav on the main page for now,
blog, contact, projects; "way too many colors here")
- TAKE: Home = bento of large tiles as THE navigation (Projects · Blog ·
  /now · Resume PDF · Contact) with name + compressed intro; tiles may show
  live previews (latest post title, first line of current /now); candidate
  for the site's "one signature move".
- REFUSE: multicolor cards (one accent only; tiles differ by size/type/
  content, not hue); 3D avatar/memoji; glossy screenshot cards; glow
  gradients — all template-y.
- OPEN (asked owner): (a) tiles navigate to real pages (recommended) vs
  (b) in-place tab switching on Home; and confirm grid replaces Ref 1's
  side-rail nav (inner pages get a quiet one-line mono text nav).

### Reference 4 — dimden.dev screenshot (owner: take ONLY "unique font for
large titles" = soul; must be a DIFFERENT font than that pixel one)
- TAKE: characterful display type for big titles as a personality signal.
- REFUSE: everything else (pixel/retro clutter, sidebar link pile, glow,
  widgets) — matches owner's avoid-list.
- TENSION (asked owner): 3 type jobs (display titles, prose serif, mono UI)
  vs max-2-typefaces constraint. Options: (a) RECOMMENDED variable serif w/
  optical-size axis (Fraunces/Newsreader-like) covering display+prose, plus
  mono; (b) display+serif, drop mono; (c) owner amends constraint to 3.

### Reference 5 — jazz/vinyl app concept, sleek.design (owner: "extremely
good reference of the vibe"; don't steal colors per se; orange tradeable;
gentle drawish/cartoonish tone liked but may be dropped — needs care)
- VIBE FORMULA (hue-independent): warm-tinted near-black ground (espresso,
  not #000/navy) = dim room not terminal; cream (not white) foreground;
  ONE ember-ish accent used stingily (primary action only, rest tonal);
  soft geometry (rounded corners, deep soft shadows). Accent hue swappable —
  propose 2–3 candidates in Phase 2 (ember orange, rust/oxblood, old gold,
  warm coral…).
- Drawish/cartoonish tone: parked as OPTIONAL garnish — at most one
  hand-drawn element, prototyped in Phase 3, default off (risk: tips into
  "cute").
- NOT COPY: literal palette, music-app chrome, pill sprawl, retro pastiche.
- Owner addendum: the display font in this image ("Groove"/"Midnight
  Groove" lettering — warm soft-contrast retro-soul serif) is "quite
  fitting" — keep in mind. Converges with type option (a); Phase 2
  shortlist should have this flavor (Fraunces + alternatives).

- All ingredients now present (focus/R1, timeline/R2, grid-nav/R3, display
  titles/R4, warm-dark vibe/R5).
- **DECIDED: Home tiles = doors (option a)** — real multi-page navigation,
  not in-place tab switching (owner, 2026-08-07).
- **DECIDED (marked UNCERTAIN, may be revisited): type option (a)** — one
  variable serif family with display + text optical cuts (Fraunces-flavor,
  warm retro-soul per Ref 5) covering titles + prose, plus a mono for
  UI/nav/dates. Stays within max-2-typefaces. Fallback if display cut
  disappoints at Phase 2 styleguide review: options (b)/(c) still on the
  table.
- Awaiting owner: more refs or "synthesize".
## Phase 2 — Design tokens + style guide — COMPLETE (2026-08-07,
owner sign-off: "okay phase over")

### FINAL STATE after 10 tuning rounds
- Accent: OLD GOLD (#d9a441 dark / #7d5d0e light) + --color-accent-hover.
- Type: Young Serif (display) / Fraunces text (prose) / IBM Plex Mono
  (machinery) — 3 typefaces, constraint amended.
- Links: gold + underline; hover = dim to accent-hover, no bg effect.
- Buttons: hover dims background. Tiles: cream text, gold on hovered meta.
- Horizon: IN (provisional) — full-bleed abstract ridges at page bottom,
  no sun, token-derived shades.
- Token contract recorded in CLAUDE.md; source: src/styles/tokens.css.
- Styleguide control panel at /styleguide with theme toggle + accent
  candidate switcher (ember default / rust / old gold) + live hex readout.
- Astro 5 scaffolded, plain-CSS tokens (Tailwind deferred to Phase 3 —
  decide then whether it's still wanted; tokens stay the contract).
- Preview served from harness pages dir (basic-auth). Real deploy later.
- AA verified by computation for text/muted/accent on both grounds.
- Tuning round 1 (owner, 2026-08-07): accent → OLD GOLD (#d9a441 dark /
  #7d5d0e light; ember/rust stay as switcher candidates); display WONK
  1 → 0 ("j too squiggly"); mono IBM Plex Mono → Courier Prime (more
  typewriter); links always accent + hover bg-fill-to-accent w/ ink flip;
  button hovers dim their background (added --color-accent-hover token).
- Tuning rounds 2–4 (links, settled): REST = accent gold + underline;
  HOVER = no background effect, whole link dims to --color-accent-hover
  (6.3:1 dark / 6.6:1 light — AA ok). Same token as button hover dim.
- Mono saga, SETTLED: Courier Prime experiment reverted — mono machinery
  stays and it's **IBM Plex Mono** (take-1 original). (Along the way owner
  floated LessWrong's body font, which is Warnock Pro, a proportional
  serif — clarified in-thread.)
- Tuning round 5 (owner: tiles section "too old gold, everything one
  color"): root cause = tiles are <a> and inherited the always-gold link
  color. Fixed: .tile explicitly cream (composite links ≠ text links —
  gold only on hovered meta line); styleguide section headers muted.
  Principle: accent only where it means something.
- Tuning round 6 (owner: "squiggly J and F" in main font, WONK already 0):
  cause = Fraunces auto optical sizing hitting opsz 144 (swashy terminals).
  Added token --serif-opsz-display: 40 (range 9–144) — display uses a
  calmer bookish cut. Owner: no visible difference (J tail is baked into
  Fraunces at all opsz) → plan B executed.
- Tuning round 7: display-font AUDITION section added to styleguide
  (temporary, delete after choice): DM Serif Display / Young Serif /
  Instrument Serif / Playfair Display vs current Fraunces, each with
  name + Ff/Jj test line. My ranking: DM ≥ Young > Instrument > Playfair.
  NOTE: choosing any = 3 typefaces (display + Fraunces text + Plex) =
  owner's option (c). Flagged in-thread.
- Tuning round 8: owner shortlisted Young Serif + Instrument Serif, wants
  both in context → added "titles" switcher to styleguide top bar
  (fraunces/young/instrument re-render every title on the page).
  Young = warmth dial up; Instrument = precision dial up.
- **Tuning round 9 — TYPE SETTLED: Young Serif locked in** as
  --font-display (weight 400, its only weight). Fraunces stays for prose
  (text cut), Plex Mono for machinery. 3 typefaces = owner's option (c);
  max-2 hard constraint amended to 3. Audition section + switcher deleted;
  Fraunces' display-axis tokens (SOFT/WONK/opsz-display) removed.
  The earlier "option (a), uncertain" decision is superseded.
- Tuning round 10 (owner ref: Firewatch-style layered flat landscape —
  "each object one color, many shades"; asks if it could be a background):
  PROTOTYPED "horizon" section on styleguide — page-bottom SVG of layered
  ridges, shades = color-mix(bg → text, 5% steps), sun = accent token;
  auto-adapts to theme/palette. Recommended: page-bottom only (Home ±
  slim footer version elsewhere), never behind text; keep abstract (no
  pines/cabin — Firewatch pastiche risk). Fills the parked "garnish" slot
  from Ref 5. Owner iteration: NO sun, full-bleed at the true bottom of
  the page (not in a container) — applied to styleguide.
  Awaiting owner: in / out / tweak.
- Awaiting further tuning or "go" for Phase 3.
## Phase 3 — Build, page by page — IN PROGRESS (started 2026-08-07)
### Step 1 — global layout: DELIVERED, awaiting review
- src/layouts/Base.astro (fonts, meta, pre-paint theme init from
  localStorage, default dark), src/components/SiteNav.astro (quiet mono
  one-line nav, inner pages only — Home passes showNav={false}),
  ThemeToggle.astro (persists choice), SiteFooter.astro (footer line +
  horizon SVG on every page), src/styles/global.css (element styles from
  tokens only).
- Owner approved step 1 ("seems good").

### Step 2 — HOME: DELIVERED, awaiting review
- index.astro = real Home: toggle-only header (no nav — tiles are the
  nav), name in Young Serif, small bio + "say hello → email · github"
  contact line above the tiles (owner requested bio outside tiles;
  placeholder text marked "[never ships]" — needs owner's real bio +
  email/github links), bento board: projects (wide) / now / blog /
  resume / contact. Tile previews are placeholders → become live data
  once blog/projects content exists.
- Base.astro gained showNav={false} mode (toggle-only header).
- Owner: deleted the "say hello → email · github" line under the bio —
  redundant with the contact tile. Contact = tile only.
- Owner approved Home ("sure go").

### Step 4 — PROJECTS: DELIVERED, awaiting review
- Content collection src/content/projects/ {title, period, date(sort),
  status, milestones[], archived?, placeholder?}; body = inline
  description on the timeline.
- /projects/ = ONE timeline spine w/ nested milestones + gold "status →"
  closers. Owner removed the "older projects" expander — archived
  entries sit on the same spine (muted node + status tells the story).
- Owner: projects clickable → `links: [{label,url}]` frontmatter; mono
  "github ↗ · arxiv ↗" row; first link makes the title clickable (w/ ↗).
  3 marked placeholders (1 archived).
- Status line: OPTIONAL (owner, after weighing dropping it) — omit the
  frontmatter field and it doesn't render; use only when it says
  something dates/description don't ("writeup pending", "seeking
  collaborators"). Demo: "This website" has none.
- Home projects tile LIVE: featured count (= non-archived projects).
  Renamed from "ongoing count" 2026-08-23 — `archived` is the highlight
  switch, "featured" = non-archived. Projects-page expander summary is
  "all projects (N)".

### Step 6 — CONTACT PAGE (owner changed Phase-0 decision 2026-08-07)
- Contact is now a real page /contact/ (was: folded into Home only).
  Minimal: one sentence + channels on a left-rail grid. Contact tile
  → /contact/; "contact" added to inner-page nav.
- CONTACT IS REAL (2026-08-07): owner hand-edited in their real email +
  github (dropped scholar); placeholder marker removed; Home tile label
  updated to "email · github →". First fully-real page.
- LINKEDIN ADDED (2026-12-01): third channel on /contact/ (order email ·
  github · linkedin), full URL shown as-is (owner hasn't claimed a custom
  /in/ slug yet — swap value+href if they do). Not added to nav, footer or
  bio (contact links live in one place). Home contact tile meta →
  "say hello →" (owner choice): "email · github · linkedin →" wrapped to
  2 lines in the 232px desktop tile; the generic label survives future
  channels.

- BODY FONT REPLACED (2026-08-07): Fraunces → **Source Serif 4** (owner
  still saw annoying f/j in body text; Fraunces purged entirely, incl.
  SOFT/WONK axis tokens). Final stack: Young Serif / Source Serif 4 /
  IBM Plex Mono.
- Home tiles: "latest: …" preview lines removed from projects + blog
  tiles (owner) — board is uniform: big word + mono meta only.
- RESUME: real PDF copied from ~/projects/arkantanti-profile/resume/
  cv-llt.pdf → public/resume.pdf (owner directed). Flagged: PDF contains
  phone number, site is public. Offered to wire real email/github into
  contact page.

### Step 5 — /NOW + ARCHIVE: DELIVERED, awaiting review
- Collection src/content/now/ (files named by date) {date, tagline?,
  signoff?, placeholder?}; body = free Markdown, convention: h2 sections
  currently/finished/reading (owner's structure) rendered as gold mono
  labels.
- /now/ = 2:1 layout (current entry + sidebar archive links); honest age
  stamp computed client-side ("updated N days ago"); optional italic
  sign-off ("a sentence for future-you").
- /now/archive/ DELETED (owner: two-tier archive = overcomplicated at 3
  entries; may resurrect when entries number in the dozens). Sidebar is
  now a miniature spine: rail + nodes (muted, gold on hover) + mono date
  + italic tagline. /now/[date]/ snapshot pages remain (sidebar links).
- Owner: NO titles/taglines for /now entries — the date IS the id.
  Tagline display removed from sidebar + Home tile (field ignored if
  present in frontmatter; signoff still supported).
- /now section headers, SETTLED: Young Serif (display face), GOLD accent
  color, case preserved as written (owner requests; was lowercase mono).
- FUTURE THRESHOLD (agreed with owner): when sidebar reaches ~20 entries
  and outgrows the current entry, collapse older years to one expandable
  rail node each ("↓ 2025 (14)"). Do nothing until then.
- Home /now tile LIVE: current tagline + updated month.
- 3 placeholder entries (2026-04/06/08). PAGE LIST NOW COMPLETE.

### Step 3 — BLOG: DELIVERED, awaiting review
- Content collection (src/content.config.ts): blog = Markdown in
  src/content/blog/, frontmatter {title, description, date, draft?,
  placeholder?}. placeholder:true renders a visible "never ships" banner.
- /blog/ index = timeline spine (date rail + nodes + titles + descriptions);
  /blog/[slug]/ post template = Young Serif title, mono date, .prose body
  (prose typography now in global.css, shared with future pages).
- One placeholder post exercising h2/list/blockquote/code/link.
- Home blog tile is now LIVE data: latest post title + real count.
- Owner approved blog ("really cool, nothing to change") + asked about
  markdown shipping/tables/images → pipeline upgraded: GFM on by default;
  .prose table styles (mono lowercase headers, hairline rows); images
  next-to-post → sharp-optimized WebP, lazy, explicit dims, rounded +
  hairline border; Shiki dual-theme (github-light/dark, switches with
  data-theme). Demo table + generated figure added to placeholder post.
- LaTeX: DONE (owner yes) — remark-math + rehype-katex + katex CSS in
  Base.astro; build-time rendering, no client JS; .katex-display scrolls.
  Demo (inline + ECE display eq) in placeholder post. Mermaid still
  possible later if wanted.
- Spine demo: 6 stub posts were added on request, then PRUNED (owner ok,
  2026-08-07). Blog back to the single full demo post.
- Image captions: custom rehypeFigureCaptions plugin (astro.config.mjs) —
  ![alt](./img "caption") → <figure><img/><figcaption>. Alt stays a11y-
  only; no title = no caption. Styled Fraunces italic, --step--1, muted
  (owner: serif not mono, still small).
- Nav links 404 until those pages exist; resume.pdf needs owner's file.
   (order: global layout w/ nav+footer+theme toggle → Home → Blog index +
   one post from template → Projects grid + one case study → /now → /now
   archive; adjusted from original order since About/Contact are folded into
   Home. One page per turn, stop for review after each.)
## Phase 4 — Polish (a11y, SEO/meta, RSS, 404) — NOT STARTED

## Post-build revision — "personality pass" (2026-12-09)
- Owner compared the site with leung.dev, beckpeterson.me and
  samuelratnam.xyz. Diagnosis: the site shows it was designed well, but not
  WHO made it. The first screen was a menu, there were no images, hobbies
  were categories instead of specifics, and tiles showed counts instead of
  content.
- **Step 1 (DONE): Home reorder.** Order is now hello → intro → tiles.
  Hello = portrait photo (src/assets/portrait.jpeg, optimized by
  astro:assets to ~10–28kB WebP) + mono "jakub pieczonka" label + display
  h1 "Hi, I'm Jakub.". The "Who do I do?" heading was removed because the
  hello replaces it. New tokens: --portrait-size (8rem), --portrait-radius
  (= radius-md).
- **Step 2 (NEXT, owner-initiated): style loosening.** Owner says the site
  is "too static… everything is perfect and round… limited to a specific
  shade of colors". Wants middle ground, not a full pivot. This deliberately
  reopens parts of the Phase 1/2 art direction (motion near-still, one
  accent, soft geometry), so discuss before changing tokens.
- **Sketch layer (owner idea, 2026-12-09):** hand-drawn notes and arrows
  in a warm style, placed in a few spots to add life. First use: the Home
  hello is now a photo, a hand-drawn arrow pointing at it, the handwritten
  line "This is Kuba (me)" and the mono h1 "jakub pieczonka". On mobile the
  layout stacks and the arrow rotates to point up. New tokens:
  --font-hand (Caveat), --hand-weight, --sketch-stroke, --sketch-tilt,
  --color-sketch (dark #e6c29a warm chalk, 11:1; light #8b4a24 sepia,
  5.9:1). The sketch color is deliberately NOT the gold accent, so
  handwriting never looks like a link. Global utilities: .hand (text) and
  .sketch (SVG strokes).
- **Typeface count is now 4** (handwriting face, used only for sketch
  annotations). This amends the max-3 constraint per the owner's style
  loosening direction. Provisional.
- Home intro paragraphs now span the full column width (aligned with the
  tiles). The owner found the 68ch measure looked odd on Home. Blog keeps
  the measure.
- Hello: the mono name next to the photo was removed (owner). The page h1
  "Jakub Pieczonka" is now visually hidden (new global .visually-hidden
  utility), so it still exists for search engines and screen readers.
- **Margin notes (owner idea):** each about-section link with a data-note
  attribute gets a thin hand-drawn arrow. The arrow runs from the end of the
  link through the gap between text lines, out past the column edge, to a
  handwritten note in the right page margin saying where the link goes
  (my projects · /now · the blog · goodreads · letterboxd). A script in
  index.astro draws them and redraws on resize and font load. When two
  links share a line, one routes above and one below. If the notes would
  overflow the viewport they are not drawn: they show at ≥1280px, and
  narrower screens get plain links. New token: --sketch-stroke-thin.
- **Margin notes v2 (owner: "all over the place, different directions"):**
  arrows now go to BOTH margins. Each link sets data-note-side (left|right)
  and data-note-from (top|bottom). The arrow leaves the link vertically,
  bows outward and lands roughly horizontally on its note. Crossings are
  handled by the "behind the text" technique: the arrows' SVG layer sits
  under the paragraphs, and the text has a bg-colored halo
  (--sketch-knockout), so letters cut the stroke. The arrows are also
  slightly see-through (--sketch-arrow-opacity 0.85). Note centers snap
  to gaps between lines so no arrow runs along a line like a
  strike-through. Each note is tilted by a stable pseudo-random amount.
  Current routing: my projects ↖ left · /now ↗ right · the blog ↘ right
  · goodreads ↙ left · letterboxd ↘ right.
- **Margin notes v3 (owner: not all to the margins, especially far links;
  use the space above/below):** the attribute is now data-note-at =
  left|right|above|below, with data-note-dx (rem) to nudge band notes
  sideways. Above-notes sit in the band between the hello and the intro
  (hello margin-bottom raised xl → 2xl). Below-notes sit in the band
  between the intro and the tiles (about margin-bottom raised 2xl → 3xl,
  i.e. the tiles moved down). Current routing: my projects ↖ above ·
  /now ↗ right margin · the blog ↘ right margin · goodreads ↓ below ·
  letterboxd ↓ below.
- **Tiles → "pinned scraps" (owner picked option B of 3, 2026-12-09):**
  the bento grid became paper scraps. Each scrap has a seeded, hand-drawn
  wobbly outline: an SVG built at build time by roughRect() in index.astro,
  with a fainter second pen pass and a non-scaling stroke. Rounded corners,
  the 1px border and box-shadow are gone, and drop-shadow follows the
  wobbly shape. Each scrap has its own tilt (--k × --scrap-tilt) and
  nudge on a 12-col desktop grid: staggered, with slight overlaps.
  Narrower screens get a 2-col layout, and phones get 1 col with half
  tilt. Hover/focus straightens and lifts the scrap and turns its note
  gold. Three drawn extras: tape on /now, a paperclip on resume, a
  pushpin on projects (owner asked for one pin; top-down disc + cap,
  sketch-tinted fill via --pin-fill-strength). The mono
  "N featured →" metas became handwritten LIVE notes:
  - projects: "right now: {first ongoing featured project}"
  - /now: the first /now bullet that has no link
  - blog: "{N} posts" (owner changed from latest title)
  - resume: no note (owner removed it)
  - contact: "say hello"
  New tokens: --scrap-tilt, --scrap-outline-opacity, --tape-strength.
- **Background → option B "drawn landscape" (owner: "try B first";
  options were A squared notebook paper, B hand-drawn landscape,
  C maths doodles in the margins).** The filled flat hills and cloud bands
  are replaced by pen drawings, generated at build time in
  src/utils/sketch.ts (seeded):
  - hills(): 4 rolling ridges, each a pen outline with 2 pen lifts, a
    bg-colored fill so near hills hide far ones, and small clusters of
    diagonal hatching on shadow slopes (light from the left).
  - skyLines(): 3 loose pen strokes at the top edge.
  Ink is the sketch color. Strength is set by --landscape-ink (0.5) and
  fades with distance. A and C stay on the table if B doesn't land.
- **Background option A built for comparison (owner: "remember B, show
  me A").** Both are kept, and the switch is BACKGROUND in Base.astro,
  which sets html[data-bg]. ?bg=notebook|landscape in the URL overrides
  it for one page view.
  - notebook (A, current default): squared maths-notebook grid on the
    body. Tokens: --grid-size 1.25rem, --grid-strength 5%, --grid-line.
    No sky or horizon.
  - landscape (B): the hand-drawn hills and sky from above.
  Owner has not decided yet.
- **Background verdict (owner): neither A nor B. "Blank page with drawings
  that mean something to me."** BACKGROUND = 'blank' is now the default:
  plain page plus the existing grain, no grid, no landscape. A and B are
  still in the code, reachable via ?bg=. NEXT: the owner picks the
  personal drawings; Claude proposed candidates.
- **First personal doodle: the "Life is Beautiful" poster (owner's
  favourite film), placed next to the letterboxd note.** It is a
  hand-authored line drawing: strokes traced by eye from the poster with
  scratchpad scripts, then simplified. It shows Guido and Dora kissing
  over the bicycle, with Giosuè in the basket. Shapes are drawn back to
  front, and closed shapes are filled with the page color so nearer
  things hide the lines behind them. There is a little hatching on Dora's
  dark coat and hat.
  - Component: src/components/sketches/LifeIsBeautiful.astro. The
    handwritten caption "life is beautiful" sits in a <figure
    class="doodle" data-doodle-for="letterboxd">.
  - The margin-note script places the doodle to the right of the named
    note and hides it whenever the notes are hidden (<1280px).
  - The letterboxd note moved right (dx 5 → 8). The below-band center is
    now fixed (1.6 lines under the intro). The intro's margin-bottom grew
    to 3xl+2xl+l so the doodle clears the tiles.
  - New token: --doodle-width (6rem).
  - The poster image was moved OUT of public/ (it would have been served
    and deployed) to the session scratchpad.
- **Poster doodle v2 (owner, 2026-12-09): redrawn from a second, cleaner
  poster; now a FRAMED poster with the hand-lettered title.**
  - Owner asked to keep the poster's title lettering but make it look
    drawn in, and to frame the result so it reads as a poster.
  - Frame: hand-ruled picture frame (outer edge, bevel, opening = the
    poster's own border, corner mitres), lines overshoot at corners.
  - Title "LIFE is BEAUTIFUL" in the poster's flared-serif caps, built as
    inked bands (centerline + width per point, wobbly edges): pen outline
    plus lighter ink inside; overlapping strokes darken like real ink.
    The small "(LA VITA E BELLA)" line is left out (unreadable at size).
  - Figures re-traced from the new poster (fedora, Dora's cloche hat,
    Giosuè over the basket, handlebars + bell, front tyre); hatching on
    Dora's dark coat. The handwritten caption was dropped (the title is
    now in the drawing).
  - The component is GENERATED by scratchpad tools (model.py → geom.py →
    tosvg.py); edit points there, not the SVG.
  - Tokens: --doodle-width 6rem → 7.5rem; new --doodle-letter-ink (45%)
    and --doodle-letter-stroke (0.75px).
  - Placement lifted (top = note center − 3.5rem) and the intro's
    margin-bottom grew to 3xl+2xl+xl so the taller poster clears the tiles.
  - The second poster image was moved out of public/ to the scratchpad.
- **Poster moved into the right page margin (owner, 2026-12-09)** so it
  no longer pushes the tiles down. The script places it just past the
  rightmost content (text column or any tile poking out), level with the
  letterboxd note; if the margin can't fit it (viewport under ~1300px)
  it stays hidden. The extra spacing added for the doodle is reverted:
  the intro's margin-bottom is back to 3xl and the below-band note center
  is back to 42% of the gap to the tiles.
  - Follow-up tweak: poster sits 1rem further right and now leans LEFT
    (rotate --sketch-tilt × 0.8, about its top-left corner) so its bottom
    corner swings away from the tiles. The letterboxd note moved to the
    right end of the band below the intro (dx 20, clamped to the column
    edge), right beside the poster; its arrow follows automatically.
- **Letterboxd label: sketched logo + sits above the poster (owner,
  2026-12-09).** The note now starts with the three overlapping Letterboxd
  dots, drawn as wobbly pen circles in sketch ink (no brand colors; the
  insides are lightly inked so overlaps darken: --note-icon-ink 30%).
  Mechanism: <template data-note-icon="NAME"> in the intro section; the
  note script prepends it to the matching note. When the poster fits in
  the margin, its note moves there and sits centered above it (the poster
  hangs 0.5rem below the label); otherwise the note keeps its band spot
  at the column's right end.
- **"page in progress. I ran out of ink" sign-off (owner, 2026-12-09).**
  Handwritten, right-aligned under the tiles (above the footer), slightly
  askew, visible at every width. The second line fades letter by letter
  (with a few seeded dry patches) down to --ink-out-end (0.3), then a
  broken, dashed "dry pen" squiggle. The full sentence is also in a
  visually-hidden span so screen readers read it whole.
  - Moved (owner, same day): now the top-right corner of the hello row,
    opposite the photo, so it's seen on arrival. ≤48rem it drops onto its
    own line under the hello, still right-aligned (the hello note has
    flex-basis 0 so only the aside wraps).
- **Font audition (2026-12-09, open).** Owner: the theme is incoherent —
  4 faces, and Caveat clashes with IBM Plex Mono. New token role
  --font-label (+ --label-size/-tracking/-style) splits UI labels from
  code (--font-mono stays for code). Temporary switch: ?hand=caveat|
  architect|shantell|patrick and ?label=mono|serif (session-persisted).
  Claude's recommendation: keep Caveat, set labels in Source Serif 4
  italic → visible faces = Young Serif + Source Serif + Caveat; Plex Mono
  only inside code blocks. Awaiting owner pick.
  - **DECIDED (owner: "I like your recommendation. keep it"):** labels are
    Source Serif 4 italic (--font-label: var(--font-serif), --label-size
    step--1, --label-tracking 0.01em, --label-style italic); Caveat stays.
    Audition switch, trial fonts (Architects Daughter, Shantell Sans,
    Patrick Hand) and --hand-adjust removed. Plex Mono = code only.
- **Inner pages brought into the sketch style (owner: "1A and everything
  you proposed for small pages", no changes to existing text).**
  - Spine 1A: hand-drawn timeline line on /projects, /blog and the /now
    archive (src/scripts/spine.ts via components/sketches/Spine.astro).
    Client-drawn from the real entry heights; seeded wobble + pen lifts;
    nodes are pen loops (gold-filled = featured project / viewed /now
    snapshot, open gold = blog post, muted = archived); "now" + arrowhead
    above the newest entry; below the last entry the ink runs out (dry,
    fading dashes). Old CSS dots remain as invisible anchors; rail
    borders removed. Token --spine-ink (0.6).
  - Page titles (projects, blog, /now, contact) get a hand-drawn
    underline (components/sketches/HandUnderline.astro, --underline-stroke).
  - Nav: the current page is circled with a pen loop (text back to
    --color-text instead of gold).
  - /projects: handwritten "what I'm on now" + arrow after the ongoing
    project's title.
  - /blog: handwritten "~N min read" under each date (220 wpm).
  - Posts: "---" becomes a short wavy pen line (role=separator) and
    blockquotes get a hand-drawn bracket instead of the gold rule
    (rehypePenMarks in astro.config.mjs; applies to all Markdown);
    every post ends with a handwritten "— Kuba".
  - /now: list bullets are hand-drawn dashes (.hand-dashes, mask SVGs);
    "updated N days ago" is a boxed, askew handwritten stamp; the archive
    is a taped paper scrap (components/sketches/Scrap.astro) with its own
    small spine. roughRect moved to src/utils/sketch.ts (shared).
  - /contact: line-drawn paper plane taking off from the email address on
    a dashed, looping flight path (hidden ≤40rem).
  - 404: text unchanged; the "404" runs out of ink (digits fade, dry
    pen stroke after).
  - Owner follow-ups (same day): removed the "what I'm on now" note on
    /projects and the reading-time estimates on /blog; dates on /projects
    (incl. milestones) and /blog are now handwritten (Caveat, step-1,
    askew, one line). Past /now pages show just the date ("snapshot from"
    dropped; the "current →" link stays). /contact: sketched laptop with
    the GitHub mark on screen (github row) and a sketched LinkedIn logo
    (linkedin row), lightly inked, in a right-hand column level with their
    links (link column min 17rem so they align); rows spaced xl; hidden
    ≤40rem like the plane.
  - More owner follow-ups: the "now" label + arrowhead on the spines are
    removed (code too). Nav loop: starts/overshoots at the top and the
    circled link gets 0.5em side margin, so the loop never crosses its
    own letters or the neighbours. /projects status: the "status → …"
    line is replaced by a hand-drawn boxed label after the title (Caveat,
    askew; gold while ongoing, muted otherwise; "status:" kept for screen
    readers) — fewer lines per entry. Trial, owner to confirm.
  - Status label is now OBLIGATORY on every project (owner): schema
    `status: z.string().trim().min(1).default('finished')` in
    src/content.config.ts — omit it and the project shows "finished";
    an empty value fails the build. Boxed label confirmed.
- **404 rewritten (owner, 2026-12-09):** "status → not found" line deleted;
  the old sentence is replaced by the ran-out-of-ink joke — handwritten
  "I ran out of ink to write the page you were looking for", fading
  letter by letter from ~40% in, ending in a dry pen stroke (screen
  readers get the plain sentence). The "404" itself is solid again (one
  fading element is enough). Home's "page in progress" note stays.
  - Nav loop clearance fix #2 (owner: still touched "projects"): loop box
    enlarged (inset -0.4em/-0.85em/-0.45em), circled link margin 0.65em,
    loop radius wobbles mostly outward — clears descenders (p, j) and
    neighbours.
- **Home trims + knot sketch (owner, 2026-12-09).**
  - "page in progress. I ran out of ink" removed from Home (lives only on
    the 404 now; --ink-out-end still used there).
  - Margin notes for "I'm doing" (/now) and "what I'm thinking" (the blog)
    removed; the links stay.
  - "my projects" note above "untangling the knots" replaced by a
    drawing: me as a stick figure (left) pulling a wavy thread out of a
    tangled knot labelled "AI safety" (right). Knot = trefoil traced ~2.2×
    while turning/breathing + a loose end (built in index.astro). New note
    mode data-note-sketch: the note is only the <template> drawing, no
    text and no arrow, centered above its phrase. Token
    --note-sketch-width (13rem). The hello→intro band is taller (3xl+l)
    at ≥80rem, where notes show.
  - Knot sketch v2 (owner: more detail, figure with volume, much more
    tangled but still thread-like): components/sketches/AiSafetyKnot.astro,
    GENERATED by scratchpad knot tools (sketch.py → gen.py). Figure is
    outlined (head with hair + face, lightly inked jacket and hands,
    two-line arms and legs, filled shoes, shading strokes, ground line),
    leaning back ~9° pulling a taut thread. Tangle = seeded random walk
    (~640 steps, wandering turn rate, steered into an ellipse) + loose
    end; drawn in short pieces over page-colored halos (--knot-halo 3px)
    so crossings read over/under like real thread. --note-sketch-width
    15rem; drawing-only notes above the text now sit just clear of it
    (bottom 0.6rem above the intro), rising into the empty right side of
    the hello row; hello→intro band back to 3xl at ≥80rem.
- **Footer: "back to top ↑" removed everywhere (owner).** Only the name
  remains.
  - Knot sketch tweak (owner: "perfect!"): knot moved ~12 units down
    (center y 60 in the 220×112 viewBox), the taut thread now slopes
    gently down into it, and the "AI safety" label sits ABOVE the knot.
    Figure unchanged.
  - Knot sketch ↔ link (owner: unclear what it refers to): a short pen
    arrow now curves from "untangling the knots" up to the bottom of the
    knot (drawing-only notes get their own arrow branch: tip at 68%
    across / 84% down the drawing). Drawing lifted to 1.4rem above the
    intro to leave room for the arrow.
  - Knot arrow now arrives pointing UP into the knot (owner: it pointed
    right); the curve leaves the link upward and its last control point
    sits right under the tip.
  - Knot arrow v3 (owner): short and almost straight — leaves the middle
    of the link, goes straight up (slight bow) and points at the middle
    of the drawing (tip at 78% of its height, same x as the start).
  - Knot calmed (owner: "went overboard"): tangle random walk 640 → 510
    steps; everything else unchanged.
  - Intro wording (owner): "…untangling the knots of AI Safety." ("research"
    dropped).
  - Knot smaller (owner: area too large; thread width unchanged): tangle
    ellipse 36×30 → 25×21 around (146,60), tighter curls (step 1.6, turn
    ±0.42, stronger steering), 400 steps, seed 4; label moved down to sit
    just above it. Drawing cropped to its content (viewBox 176×112) and
    --note-sketch-width 15rem → 12rem, so the figure keeps its size.
- **Drawing tools moved into the repo (owner, 2026-12-10):** tools/sketch/
  (poster/ + knot/, README, .gitignore for previews and reference images).
  Regenerating from them reproduces both components byte-for-byte (only
  the header comments changed to point here). Reference posters stay OUT
  of the repo.
- **Palette: stays as is for now (owner).** The deferred "loosen the
  palette" step is dropped for the moment — one old-gold accent, sketch
  ink in --color-sketch.
- Next: more personal drawings on Home.
- **Journey map (owner, 2026-12-10):** rough outlines of Great Britain,
  the Netherlands and Poland (simplified real borders; Poland slid west,
  Britain nudged west, NL drawn 1.5×), lightly inked, with Gdańsk → Delft
  → Cambridge marked by dots + handwritten labels and joined by pen
  arrows. Sits in the LEFT margin level with "I left Poland for the
  Netherlands, and then left the Netherlands for the UK" (now a
  <span data-note="journey" data-note-sketch data-note-at="left">).
  Generated by tools/sketch/journey/journey.py → JourneyMap.astro; token
  --journey-map-width (14rem). Note script: [data-note] may be any
  element; a margin drawing that doesn't fit hides itself instead of
  dropping all notes; margin drawings get no arrow (they sit level with
  their sentence). First attempt (coastline map with landmark icons)
  rejected by owner in favour of country shapes.
  - Map labels were hidden by borders/arrows (owner): each label now has a
    page-colored halo (SVG stroke + paint-order: stroke) that cuts the
    lines beneath it; token --map-label-halo (4px).
- **Photo on a sticky note (owner, 2026-12-10).** The portrait sits on a
  hand-drawn square of note paper: pen outline, a darker adhesive band
  along the top, the bottom-right corner curling up, tilted -2.5deg; the
  photo is a square-cornered print (counter-tilted slightly). Tokens:
  --sticky-paper (per theme: dark = accent 50% into surface; light = the
  dark theme's gold #d9a441 45% into surface, so it reads sticky-note
  yellow, not beige), --sticky-pad, --sticky-tilt; --portrait-radius
  md → 2px.
  - Sticky note v2 (owner: the photo looked "floating"): the photo is now
    taped down with two diagonal strips at its top corners
    (--photo-tape-strength 45%), sits slightly off-square relative to the
    note, has a small shadow, and the note shows more paper below than
    above (top-heavy placement, like a hand-stuck print).
- **Drawing purpose + budget adopted (owner, 2026-12-10)** — see CLAUDE.md
  "Drawings: purpose + budget": anchored, personal (ideally funny), one
  per intro paragraph on Home, never in the way; new Home drawings
  replace, never add.
- **Journey map DELETED (owner: "isn't funny and doesn't introduce
  anything new about me").** Removed JourneyMap.astro, tools/sketch/journey,
  the <span> anchor and tokens --journey-map-width / --map-label-halo.
  The note-script capabilities it added stay (any element may carry
  data-note; margin drawings that don't fit hide alone; margin drawings
  have no arrow). Paragraph 2 slot is free.
- **goodreads note mirrors letterboxd (owner, 2026-12-10):** it now hangs
  in the LEFT page margin at the band level, arrow sweeping out from
  "reading books"; a goodreads drawing will hang under it later (like the
  poster under letterboxd). Mechanism: new link attribute
  data-note-hang="left|right" (letterboxd now says "right" explicitly; a
  doodle alone still implies right); a doodle for a left-hanging note
  hangs under it in the left margin; if the margin is too narrow the
  doodle hides and the note keeps its band spot.
- **goodreads book drawing (owner, 2026-12-10):** from the owner's
  goodreads screenshot (moved OUT of public/ to the scratchpad; never
  commit it). Kept: the goodreads wordmark above (now the note itself —
  GoodreadsMark.astro, display-serif lettering drawn in: pen outline +
  light ink fill, --goodreads-mark-width 7rem) and the book; dropped: the
  nav buttons and the cover's small blurb text. The book (BookCover.astro,
  generated by tools/sketch/book/book.py): cover, Caveat-lettered title,
  balloon, the running creature, plus the "Read" button under it. Hangs in
  the left margin under the wordmark (data-note-sketch + data-note-hang=
  "left"), leaning the other way from the poster so its bottom swings
  away from the tiles (.doodle[data-side='left']).
  - Fix found on the way: page-level `.about .mn-sketch` width (12rem)
    overrode per-drawing widths; drawing components now use
    `svg.mn-sketch.<name>` (the deleted journey map had silently been
    12rem too).
- **Hobbies sentence reordered + letterboxd lifted (owner, 2026-12-10):**
  "…reading books, playing games, or watching movies — plus a few…"
  (order only; wording unchanged). letterboxd note gets data-note-lift:
  when hung in the right margin it rises to just above its link's line,
  and its arrow leaves the TOP of "watching movies", runs out along the
  line gap into the note — no longer a mirror of the goodreads sweep.
  The poster hangs under it, so it rose with it.
- **Responsive sketch layer (owner, 2026-12-10): drawings sit in the text
  below the wide breakpoint; arrows adjusted; drawings NOT links; contact
  sketches stay hidden on phones.**
  - One breakpoint, 85rem (1360px): `WIDE` matchMedia in the Home script
    + matching @media rules (keep in sync). ≥85rem = the margin layout as
    before (knot in the band above the intro, goodreads/book left margin,
    letterboxd/poster right margin).
  - Below 85rem (section gets .mn-flow): the knot sits in the flow above
    the intro (slot .flow-knot, offset by the script to sit over
    "untangling the knots", height reserved by CSS so nothing jumps; on
    64–85rem it rises into the hello row's empty right side); the book and
    the poster stand side by side after the hobbies paragraph
    (.doodle-row), each under its own label (goodreads mark / sketched
    letterboxd logo + "letterboxd", cloned from the note templates). Short
    pen arrows from each link to its drawing (up into the knot's middle;
    down onto the labels), passing behind text like the margin arrows.
  - Checked at 390/600/768/900/1000/1200/1366/1440/1520: no horizontal
    overflow anywhere; inner pages (projects, blog, post, /now, past /now,
    contact, 404) also overflow-free at 390/700/1000.
- **Merged to main + pushed (owner, 2026-12-10):** main fast-forwarded to
  home-sketch-style at da3c855.
- **/now archive spine on phones (owner noticed it vanished):** the old
  rule hiding the archive nodes below 48rem (left over from the pre-scrap
  sidebar with a top border) is removed on /now and past /now pages; the
  taped archive scrap keeps its hand-drawn spine at every width.
- **Spine nodes realigned (owner: dots drifted off the line).** Not
  intended: the spine script measured nodes in screen space, but the
  /now archive sits on a ROTATED paper scrap, so positions drifted further
  down the list. It now measures with offsetLeft/offsetTop (transform-
  free, in the host's own coordinates), and the line's hand drift fades
  to zero near each node so it passes straight through every loop.
- **Background audition #2 (owner picked ideas 1–3 to try, 2026-12-10):**
  built as switchable layers, default still 'blank'. ?bg= now takes a
  comma list (data-bg is space-separated; CSS uses [data-bg~=…]).
  - paper: page-length layer of short faint fibres + soft mottling (SVG
    noise → alpha mask over --color-text; --paper-strength).
  - coffee: two coffee-cup rings (utils/sketch.ts coffeeRing: band thick
    on one side, faint wash, partial second ring, splashes) — top right
    half off the page, lower left; --coffee-ink / --coffee-strength.
  - folds: sheet folded in four then opened — soft vertical crease down
    the middle, horizontal crease a third down, facet shading;
    --fold-shadow / --fold-light / --fold-facet. All per-theme tokens.
  - **VERDICT: none of the three (owner: "none of these look good").**
    All three removed again (code reverted to the committed state);
    background stays 'blank'.
- **Background audition #3 (owner: pursue mug stains — thicker, with
  volume, uneven; plus try crumpled paper):**
  - coffee (CoffeeStain.astro + coffeeStain() in utils/sketch.ts): rim
    wobbles (low harmonics, not a circle), dried edge band from hairline to
    ~15 units thick with lumps, soft blurred body + crisp roughened outer
    edge (SVG turbulence displacement), faint mottled wash that darkens
    toward the rim, partial second ring, droplets + a drip. Two stains:
    top right (half off the page) and lower left. --coffee-ink/-strength.
  - crumple (CrumpledPaper.astro + crumple()): paper balled up and
    smoothed out — an irregular triangle mesh (heavily jittered grid,
    random diagonals): every facet its own faint shade, ~40% of the edges
    drawn as faint creases. First tries (noise lighting → looked like
    leather; long full-page creases → looked like shattered glass) dropped.
    --crumple-light/-dark/-facet/-line per theme.
  - ?bg= takes a comma list again (data-bg space-separated, [data-bg~=]).
  - **VERDICT: rejected too (owner, 2026-12-11: "they didn't work").**
    Both removed, including the comma-list ?bg= handling; background
    stays 'blank'.
- **Blog post links (owner, 2026-12-10):** blog frontmatter gains the same
  optional `links: [{label, url}]` field as projects; rendered muted on the
  date line at the top ("date · substack ↗"), gold on hover (first placed
  under the body; owner moved it to the top same day). Unlike projects, the post title is NOT made
  clickable. First use: EAGx post → "substack ↗".
- **Drawings flickered on tile hover — fixed (owner noticed on the book's
  title, 2026-12-11).** Positions never changed. While a tile animates,
  the browser lifts everything painted after it into separate layers, and
  lettering there is anti-aliased differently. The drawings (and the last
  intro paragraph's layer) were painted after the tiles. Now `.about` is
  isolated and painted first, `.tiles` has z-index 1, and each tile is a
  permanent layer (will-change). New Home drawings: keep them inside
  `.about`, i.e. painted before the tiles.
- **Phone pass + arrow tips (owner, 2026-12-11; phones are probably what
  most people open the site on).**
  - Arrow tips: all script-drawn arrows go through one `pen()` helper; the
    head follows the last 9px of drawn line, not the curve's mathematical
    end tangent (they differ on short bent arrows → tips looked twisted).
  - Home ≤40rem: photo and "This is / Kuba (me)" side by side, arrow under
    the words; tighter gaps around the knot, the cards and the tiles.
  - Flow-layout arrows (<85rem): a link that opens its line sends its
    arrow out through the left page gutter instead of across the text;
    the book/poster cards take the same left-to-right order as their
    links, so their arrows never cross.
  - Inner pages ≤40rem: header is two rows (name + theme button, then the
    links with taller tap targets); project status label gets air under
    the title.
  - **Arrows never run through words (owner, same day).** Below 85rem an
    arrow with text in its way goes round it: along the gap between two
    lines to the nearer side, through the page gutter, then swings in to
    its drawing (left card round the left, right card round the right).
    Safety net at every width: `pen()` lifts the stroke over each line of
    text and resumes in the gap after it (`wordBands()`), for cases where
    going round would be too long (> 14rem along the line).
- **The book and the poster are links after all (owner, 2026-12-11;
  reverses 2026-12-10):** book → goodreads, poster → letterboxd, at every
  width, new tab, no hover effect. URLs live once, as constants in
  index.astro.
