# Add a theme

A theme is five CSS custom properties and one schema word. There is no theme file to load and no plugin
point: the theme is a class on the `<body>`, and the stylesheet reads its colours from variables.

## What a theme is made of

The sheet takes every colour from five variables:

| Variable | What it paints |
| --- | --- |
| `--paper` | The cell and page ground. |
| `--ink` | The word on the front, the definition on the back. |
| `--muted` | The example sentence and the secondary lines. |
| `--cut` | The dashed scissor lines between cells. |
| `--accent` | The wordmark and the rules. |

`color` and `mono` are the two print themes; `dark` exists as a screen reading only, and a print run
asking for it exits 2 with one line and leaves the HTML behind.

## The three files

1. **`templates/styles.css`** — add a `.theme-<name>` block beside `.theme-color`, setting all five
   variables. Leaving one unset inherits the `:root` value from the `color` theme, which is how a "new"
   theme quietly turns out to be the old one on the parts you forgot.
2. **`schemas/deck.schema.json`** — add the name to the `print.theme` enum. Until you do, `validate.py`
   refuses the deck and `render_duplex.py` never sees it.
3. **Nothing else, if it is a print theme.** The renderer passes the value straight through as
   `theme-<value>`, so a new print theme needs no Python.

If you want a *screen-only* theme, that is a fourth change and a different job: the dark refusal is a
single literal (`DARK_REFUSAL` in `render_duplex.py`), so a second screen-only theme needs its own
branch there. Do not add a print theme that way round.

## The measurement will move, and you have to decide what that means

`COLOPHON_CLEARANCE_FLOOR_IN` is 0.20in of *painted ink*, and ink is counted by comparing a pixel's luma
to the theme's paper (`CLEARANCE_LUMA_THRESHOLD`, 8.0 levels). Both numbers were read off the `color`
theme — paper luma 252.9, muted ink 101.4 — and cross-checked against an independent |ΔRGB| > 24 reading
of the same glyph.

A theme whose `--muted` sits close to its `--paper` paints less ink and clears the floor more easily; one
with a heavy ground can read as ink everywhere. Neither is wrong, but the clearance figure in a fit report
is only comparable between themes when you say which theme produced it. Change a theme's palette and
re-render a deck before you trust the old clearance number.

## Check it

```sh
D=plugins/vocabcard/skills/vocab-core/examples/k-2/deck.yaml
uv run python plugins/vocabcard/skills/vocab-core/scripts/validate.py "$D"
uv run python plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py "$D" --out build/ --preview 1
uv run pytest tests/test_render_duplex.py
```

Read the PNG the preview writes, then read `fit_report.json` from a full render: `pass: true`, zero
overflow, and a clearance above the floor. The preview proves the palette; only the full run proves the
gate.

## What it does not do

A theme changes ink, not geometry. The grid, the type scale, the card capacity and the text budget are
untouched, so a new theme can never rescue an over-long card — that is a restyle or a shorter gloss.
