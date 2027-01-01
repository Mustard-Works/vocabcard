# Add a grid and type scale

A grid is two columns by N rows; a type scale is five point sizes. Together they make one **physical
layout**, and a physical layout is the unit the text budget is measured on. That is why this page is the
one that cannot be finished in an editor.

## The two halves

**The grid** is `print.grid`, one of `2x2`, `2x3`, `2x4`, `2x5`, `2x6` — stated in numbers, two columns by
N rows, and `cards_per_page` may not exceed `N x 2`. The renderer sets `--cols` and `--rows` from it and
fills row-major, so the backs mirror cell for cell and a long-edge flip puts each definition behind its own
word.

**The type scale** is `print.type_scale`, one of `extra-large`, `large`, `standard`, `compact-medium`,
`compact`. It sets `--word-size`, `--def-size`, `--ex-size` and `--colophon-size` in `templates/styles.css`.

The schema allows any grid with any type scale, which is **twenty-five** legal pairs.

## Only five of the twenty-five have a budget

`BUDGET_CHARS` in `lint.py` holds five entries, keyed by the pair:

| Pair | Budget `B` |
| --- | --- |
| `2x2` / `extra-large` | 369 |
| `2x3` / `large` | 281 |
| `2x4` / `standard` | 309 |
| `2x5` / `compact-medium` | 293 |
| `2x6` / `compact` | 278 |

A deck on any other pair fails with `budget_unmeasured` — an **error**, not a warning — and the line names
all five measured pairs. This is the design working: a layout with no measured number would otherwise
print under a rule that silently did not apply.

So adding a pair is two jobs, and only the first is code.

## Job one: make the layout exist

1. **`schemas/deck.schema.json`** — add the value if you are adding a new grid or a new scale. The enum
   is the whole vocabulary.
2. **`templates/styles.css`** — a new scale needs its `.scale-<name>` block with all four sizes. A new
   grid needs nothing: the renderer derives columns and rows from the `2xN` value.

## Job two: measure it, or leave it refused

`data/capacity.json` records the capacity curve per band and layout as a **paired** curve — the longest
example that still fits beside each definition length, the two fields rendered together at that band's
sizes. The isolated maxima are recorded beside it and labelled *not a budget*, because on `k-2` the
isolated maxima sum to 1,126 characters while the pair carries at most 677: summing them overstates the
paired maximum by 75%.

To add a pair:

1. Render the curve for that pair on Letter and record it in `data/capacity.json`.
2. Take the exact minimum paired total and add it to `BUDGET_CHARS`.
3. Add a test pinning the constant to the curve, so the number cannot drift from its evidence.

The five existing numbers are the exact minima of their rows. A number you chose rather than read is a
different thing, and `BUDGET_CHARS`' comment says the constants are never read from the curve at run time
precisely so that the table remains the stated choice.

## Check it

```sh
uv run pytest tests/test_lint.py tests/test_render_duplex.py
# on a deck using the new pair
uv run python plugins/vocabcard/skills/vocab-core/scripts/lint.py --allow-draft deck.yaml
uv run python plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py deck.yaml --out build/
```

Before the measurement exists, the linter must fail `budget_unmeasured` and the renderer must still print —
those two facts together are the correct state, not a bug. After it, the linter is silent on a compliant
deck and `fit_report.json` reads `pass: true`.

## What it does not do

A bigger cell is not a licence to keep bad text. The rule refuses and never shortens, and `vocab-restyle`
cannot rescue an over-long card by shrinking type — the routes are a shorter gloss of the same sense, a
different word, or accepting a smaller deck.
