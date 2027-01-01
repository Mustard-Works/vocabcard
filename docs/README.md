# VocabCard documentation

Two kinds of page live here. **Extending** changes what the product can do. **Editing by hand** changes
one deck after the chain has finished with it, without touching any code.

| Page | What it covers |
| --- | --- |
| [Add a theme](extending/new-theme.md) | A print palette: the schema enum, the stylesheet, and the ink threshold that reads it. |
| [Add a page size](extending/new-page-size.md) | Paper geometry, and why the text budget does not travel to it for free. |
| [Add a grid and type scale](extending/new-grid-and-type-scale.md) | A new physical layout, and the capacity measurement it needs before it can print. |
| [Add a grade band](extending/new-grade-band.md) | A band's edition, its content-floor membership, and what it does *not* decide. |
| [Add a lexicon source](extending/new-lexicon-source.md) | A fourth source of example sentences, and the provenance it must carry. |
| [Change the content floor](extending/change-the-content-floor.md) | The school-band word list, and what changing it does not do. |
| [Edit a deck by hand](editing-by-hand.md) | Safe edits, generated files, the commands to re-run, and what a wording change does to the seal. |

## Two rules for every page here

**Check which side of the product you are on.** `plugins/vocabcard/skills/vocab-core/` is the engine:
the schema, the six scripts, the templates, the fonts and the data files. Everything else in the
repository — `tests/`, `docs/`, `missions/`, `spec/`, `lore/`, `.agents/` — never ships inside the
plugin. A change to the engine reaches every deck; a change to a deck reaches one sheet.

**Run the gates before you believe an extension works.** The unit suite, the linter and Ruff are the
floor, and none of them proves a new layout prints:

```sh
uv run pytest tests
uv run ruff check .
uv run ruff format --check .
```

For anything that touches the sheet, render a real deck and read `fit_report.json`. `pass: true` with
`max_overflow_px: 0` is the only evidence that a card fits; the schema accepting a value is not.

## What is deliberately not extensible

Some values are refused rather than configurable, and the refusal is the feature:

- **The clearance floor** (`COLOPHON_CLEARANCE_FLOOR_IN`, 0.20in) is a constant, not a deck key. It is a
  measurement of what a common laser clips, so it moves when the design moves, not per deck.
- **The four faces** are fixed. The renderer fails a run whose face does not load rather than falling
  back to a system font, because a fallback changes every measured number on the sheet.
- **The renderer never downloads a browser.** `playwright install chromium` is the operator's step.
- **The text budget** is keyed by the physical `(grid, type_scale)` pair. Making it a deck key would let a
  deck choose its own guarantee away.
