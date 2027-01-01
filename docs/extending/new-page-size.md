# Add a page size

Letter and A4 ship. A third paper size is a `PageSize` record and one schema word — but it arrives
**outside the text-budget guarantee**, and that is the part worth understanding before you add one.

## What a page size is

`PAGE_SIZES` in `render_duplex.py` holds one `PageSize` per paper size. Each record carries the CSS
`size` string, the width and height as CSS lengths, the same two in PostScript points, and the two in CSS
pixels at 96 per inch:

```python
"a4": PageSize("a4", "210mm 297mm", "210mm", "297mm", 595.28, 841.89, 210 / 25.4 * 96, 297 / 25.4 * 96),
```

The points are what the PDF page box gets; the pixels are what the measurement in the browser works in.
Both must describe the same sheet, and a record that disagrees with itself produces a fit report measured
on one page and printed on another.

## The three places

1. **`render_duplex.py`** — add the `PageSize` entry to `PAGE_SIZES`.
2. **`schemas/deck.schema.json`** — add the name to the `print.page_size` enum.
3. **`lint.py`** — decide what the new size means for the budget, below.

## The budget does not come with it

`lint.py` holds `BUDGET_PAGE = "letter"`. The five measured `(grid, type_scale)` maxima were taken on
Letter, so a deck on any other page size gets a **warning** (`budget_page_unmeasured`), not the guarantee
and not a refusal. That asymmetry is deliberate: A4 is close enough to Letter that refusing it would be
wrong, and identical enough that claiming the guarantee would also be wrong.

So a new page size ships in the same hole A4 already sits in. If you want it inside the guarantee, the
honest route is to measure it — render the capacity curve on that paper and add the row to
`data/capacity.json`, then decide whether the budget keys on paper too. Until then, say "warning" when
you describe it.

## Check it

```sh
D=plugins/vocabcard/skills/vocab-core/examples/k-2/deck.yaml
# set print.page_size in a copy of the deck, then
uv run python plugins/vocabcard/skills/vocab-core/scripts/lint.py --allow-draft copy.yaml
uv run python plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py copy.yaml --out build/
python3 -c "import json;print(json.load(open('build/fit_report.json'))['page_size'])"
```

Three things to see: the linter warns rather than guarantees; the PDF's page box matches the record you
wrote; and `fit_report.json` measures against the same height. A sheet that overflows only on the new size
is a real failure and the gate will catch it, so the check is whether `pass` is true, not whether the
render succeeded.

## What it does not do

A page size does not change the grid. `cards_per_page` may not exceed the grid's capacity, and the grid is
a separate axis — a 2x6 grid on a smaller sheet is a narrower cell, not more cards, and the fit gate will
say so.
