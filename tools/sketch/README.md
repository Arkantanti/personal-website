# Sketch tools

Python scripts (Pillow) that generate the site's hand-drawn line drawings
as Astro components. The components in `src/components/sketches/` that say
"GENERATED" come from here: change the points in these scripts and
regenerate; don't hand-edit the SVG.

Run from the repo root with `python -I …`.

## Life is Beautiful poster → `src/components/sketches/LifeIsBeautiful.astro`

- `poster/model.py`: the drawing itself, in the reference poster's pixel
  coordinates (322×489): picture frame, title letters (centerline + width
  per point), and figure strokes drawn back to front (`fill=1` strokes are
  filled with the page color so nearer things hide farther lines).
- `poster/geom.py`: turns the model into polygons and pen strokes.
- `poster/tosvg.py`: writes the component.
- `poster/preview.py`: `overlay <poster.jpg>` draws the lines in red over
  the faded reference; `small [px] [solid|tint]` renders it at real size in
  both themes.
- `poster/grid.py`: enlarges a region of the reference with a labelled
  pixel grid, to read coordinates off it.

The reference poster image is not in the repo. It is copyrighted, so never
commit it or put it in `public/`.

## AI-safety knot → `src/components/sketches/AiSafetyKnot.astro`

- `knot/sketch.py`: the figure (outlined, leaning back) and the tangle (a
  seeded random walk steered into an ellipse). `python -I sketch.py [seed]`
  writes `preview.png`; the site uses seed 4.
- `knot/gen.py`: writes the component. It draws the thread in short pieces
  over page-colored halos so the crossings read as over/under.

## Book under the goodreads note → `src/components/sketches/BookCover.astro`

- `book/book.py`: "Solutions and Other Problems" (Allie Brosh) — cover,
  hand-lettered title, balloon, the running creature — plus goodreads'
  "Read" button. Coordinates are in the reference screenshot's pixels;
  `python -I book.py <reference.png>` also writes `overlay.png` (the lines
  in red over the faded reference). The reference is not in the repo.

The goodreads wordmark above it (`GoodreadsMark.astro`) is hand-written
SVG, not generated.

Previews and `out.json` are git-ignored.
