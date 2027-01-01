# PROOF - OPR.0.4.0.6 v0.4.0 schema grid wording — state the numbers, so both strings say columns-by-rows

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

**Start: `b98667265009e5ae80d2453ddb4e25ac592a4ae1`** on `feature/v0.4.0` — the R-19 replan that
created this slice. Both `deck.schema.json` grid description strings now state the reading in
numbers, in the same order: **a `2xN` value means 2 columns by N rows**, capacity **`N x 2`**. One
pin sits in each suite: `tests/test_schema.py::test_grid_direction_prose_is_columns_first` and
`tests/test_render_duplex.py::test_grid_direction_prose_matches_parse_grid`. No field, enum value,
`required` entry, `additionalProperties` key, invariant, `$id`, `$schema`, compatibility-policy
sentence or `print.cards_per_page` description moved; the file grew 146 bytes and every other key is
deep-equal.

### Proof item 1 — the two strings, before and after

Top-level `description`, grid clause, before (`HEAD` @ `b986672`):

> grid is the physical capacity of the printed page - an RxC value means C columns by R rows of card
> slots (2x6 = 12 slots) - and cards_per_page is the requested placement count, so cards_per_page
> must be less than or equal to R x C.

after:

> grid is the physical capacity of the printed page - a 2xN value means 2 columns by N rows of card
> slots (2x6 = 12 slots; the first number is the column count, the second the row count) - and
> cards_per_page is the requested placement count, so cards_per_page must be less than or equal to
> N x 2.

`print.grid.description`, before:

```console
$ git show HEAD:plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json | ...
Physical card grid on the page: RxC columns by rows, so capacity is C x R slots.
```

after:

```console
$ python3 -c 'import json; ...'
Physical card grid on the page: a 2xN value means 2 columns by N rows (the first number is the
column count, the second the row count), so capacity is N x 2 slots.
```

Both carry the clause verbatim, both name the capacity as `N x 2`, and neither uses a letter for an
axis. `print.cards_per_page.description` is untouched:
"Requested cards placed per page; must not exceed the grid capacity (rows x columns). The capacity
check is semantic and lives in validate.py." — a capacity product, symmetric under either reading.

### Proof item 2 — the diff touches only those two strings

```console
$ git diff -- plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json
```
```diff
@@ -2,7 +2,7 @@
-  "description": "… an RxC value means C columns by R rows of card slots (2x6 = 12 slots) … must be less than or equal to R x C. …",
+  "description": "… a 2xN value means 2 columns by N rows of card slots (2x6 = 12 slots; the first number is the column count, the second the row count) … must be less than or equal to N x 2. …",
@@ -40,7 +40,7 @@
         "grid": {
-          "description": "Physical card grid on the page: RxC columns by rows, so capacity is C x R slots.",
+          "description": "Physical card grid on the page: a 2xN value means 2 columns by N rows (the first number is the column count, the second the row count), so capacity is N x 2 slots.",
           "type": "string",
```

Two changed lines, both `description` values; `type`, the enum and every other line are context.

### Proof item 3 — the schema pin

```console
$ uv run pytest tests/test_schema.py -q
................................................................         [100%]
64 passed in 0.34s
```

Exit 0 (`run=manual rc=0`). The case is
`tests/test_schema.py::test_grid_direction_prose_is_columns_first`: it reads `SCHEMA_PATH`, asserts
the verbatim clause `a 2xN value means 2 columns by N rows` and `N x 2` in both strings, asserts
neither contains `RxC`, `R rows by C columns`, `C columns by R rows` or `rows by columns`, and
asserts every grid enum member (`2x2` … `2x6`) has 2 as its first number. Slice 04's build fails it
on the first assertion — the two strings disagreed with each other and one carried `RxC`.

### Proof item 4 — the renderer pin, with no browser

```console
$ uv run pytest tests/test_render_duplex.py -k grid_direction -q
.                                                                        [100%]
1 passed, 38 deselected in 0.04s
```

Exit 0 (`run=manual rc=0`). The case is
`tests/test_render_duplex.py::test_grid_direction_prose_matches_parse_grid`: for each of the five
enum grids it calls the pure `renderer.parse_grid(value)`, asserts `== (2, N)` with `N` the token's
second number, and asserts both schema strings carry `2 columns by N rows` and `N x 2` — so an edit
to the prose alone or to the parser alone fails. It imports the module by path and takes no fixture,
so it never enters the browser-gated cases; `1 passed, 38 deselected` with no Chromium launched.

### Proof item 5 — the full suite

```console
$ uv run pytest -q
........................................................................ [ 33%]
..................s..................................................... [ 66%]
.......................................................................  [100%]
214 passed, 1 skipped in 34.87s
```

Exit 0 (`run=manual rc=0`). Two cases more than the 212 passed / 1 skipped that slice 04's audit
recorded — the two pins added here; the skip is the pre-existing browser-gated case.

### Proof item 6 — the structural comparison

Parsing both revisions and masking only the two descriptions reports everything else deep-equal:

```console
$ python3 - <<'EOF'  # parse HEAD and the working tree, mask the two strings, compare
deep_equal_after_masking_two_strings: True
$schema equal: True
$id equal: True
title equal: True
type equal: True
additionalProperties equal: True
required equal: True
grid enum: ['2x2', '2x3', '2x4', '2x5', '2x6'] equal: True
print required equal: True
invariants_text_equal: True
compat_policy_equal: True
cards_per_page_description_equal: True
bytes old/new: 9107 9253
```

`$id` is `urn:vocabcard:deck-schema:0.1.0` on both sides; the four named invariants (`(1)`
`n_unique_across_deck`, `(2)` `cards_per_page_within_grid_capacity`, `(3)`
`agent_draft_examples_allowed`, `(4)` `definition_dump_date_is_real_date`) are byte-identical, as is
the compatibility-policy sentence.

### Proof item 7 — both pins fail when the direction is flipped

Each pin was run against a copy of the tree with the prose flipped; the real tree was never mutated
and the scratch copies were deleted afterwards.

The schema pin, against a copy carrying slice 04's old rows-first top-level string:

```console
$ cd /tmp/06-mutation-… && uv run --project … pytest tests/test_schema.py -q -k grid_direction
>           assert GRID_DIRECTION_CLAUSE in text
E           AssertionError: assert 'a 2xN value means 2 columns by N rows' in 'Authoritative
            contract for a VocabCard deck (v0.1.0). …'
1 failed, 63 deselected
```

The renderer pin, against a copy whose `print.grid` description reads the letter form
`C columns by R rows`:

```console
$ cd /tmp/06-mutation2-… && uv run --project … pytest tests/test_render_duplex.py -q -k grid_direction
>               assert f"{columns} columns by N rows" in text, (value, text)
E               AssertionError: ('2x2', 'Physical card grid on the page: an RxC value means C
                columns by R rows, so capacity is C x R slots.')
1 failed, 38 deselected
```

### The sweep (lead's note)

The lines R-19 names already carry the numeric wording at `b986672`: mission `SPEC.md` line 145
(§5.3), line 331 (§5.12 step 6), line 345 (R-07), line 358 (R-19), line 449 (the OPR.0.4.0.6 slice
row, generated from this slice's frontmatter), plus the in-scope list at line 83. A repository-wide
sweep for `RxC`, `C columns by R rows` and `rows by columns` over `missions/`, `docs/` and
`plugins/` finds one remaining line: **OPR.0.4.0.4's mission slice row** (line 447), generated from
slice 04's audited frontmatter. R-19 and the slice's negative space require it left verbatim, and
slice 04's SPEC, PROOF and `04-qa.md` keep their own before/after quotes as the record.

## Artifacts

- proof/06-qa.md - qa PASS: Both schema strings now read "a 2xN value means 2 columns by N rows", matched by the renderer on all ten layouts (five grids x Letter/A4); each pin fails on a reverted wording; oracle 64 + 1 pass, suite 214 passed / 1 skipped.

## Residue / caveats

- The pins assert the clause literally (`2 columns by N rows`, `N x 2`), so a future grid family
  whose first number is not 2 fails both by design; today's enum is `2xN` only.
- `docs/handoff/v0.4.0.md` line 20 still reads "Supported grids (cols x rows)" — correct in
  direction, and the one-line note R-19's "owed paperwork" row asks for is not this slice's scope
  (three named files only). It is left for the slice or docs pass that owns that row.
- The evidence logs for each command above are under
  `~/.hacf/vocabcard-hacf/data/proof/OPR.0.4.0.6/` (`schema-pytest.log`,
  `render-grid-direction-pytest.log`, `full-pytest.log`, `strings-before-after.log`,
  `mission-sweep.log`).
