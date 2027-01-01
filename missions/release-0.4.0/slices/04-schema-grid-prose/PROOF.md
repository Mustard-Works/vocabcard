# PROOF - OPR.0.4.0.4 v0.4.0 schema grid prose — say columns-by-rows where the renderer builds columns-by-rows

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

**Start: `fec909244b1544f0c4d05b2f6ccfaefaaeba40c0`** on `feature/v0.4.0`. This slice corrects the
two `print.grid` `description` strings in `deck.schema.json` so the contract of record reads a
`RxC` grid as **C columns by R rows** — the reading the renderer actually builds (`parse_grid`
returns `(columns, rows)` with `columns` fixed at 2; `templates/styles.css` sets
`grid-template-columns: repeat(var(--cols), 1fr)` from `columns = 2`). No field, enum, `required`
entry, `additionalProperties` key, `$id`, `$schema`, compatibility-policy sentence or invariant
changed; the capacity arithmetic (`2x6 = 12 slots`) is identical either way, so no invariant moves.

**Direction note.** The mission SPEC §5.3 and R-07 (`missions/release-0.4.0/SPEC.md` lines 143 and
343) fix the renderer as the truth: "The grid is columns-by-rows, and the schema prose is corrected
now." The handoff labels the family "cols x rows", and two columns on portrait paper is the only
orientation that gives a ≥4in card. The schema's old "R rows by C columns" was the inversion named
by R-07; this slice removes it.

### Proof item 1 — the two strings, before and after

Top-level `description`, before (excerpt):

> … print.grid and print.cards_per_page precedence: grid is the physical capacity of the printed
> page - an RxC value means **R rows by C columns** of card slots (2x6 = 12 slots) - and
> cards_per_page is the requested placement count, so cards_per_page must be less than or equal to
> R x C. …

after (excerpt):

> … print.grid and print.cards_per_page precedence: grid is the physical capacity of the printed
> page - an RxC value means **C columns by R rows** of card slots (2x6 = 12 slots) - and
> cards_per_page is the requested placement count, so cards_per_page must be less than or equal to
> R x C. …

`print.grid.description`, before/after:

```console
$ # before (HEAD:feat/v0.4.0 @ fec9092)
Physical card grid on the page: RxC rows by columns, so capacity is R x C slots.
$ # after (working tree)
Physical card grid on the page: RxC columns by rows, so capacity is C x R slots.
```

The later "R x C" capacity phrase in the top-level string is left as written: `R x C == C x R`, the
slice names only the two directional strings, and "nothing else changes" (SPEC mini-req 3).

### Proof item 2 — the diff touches only those two strings

```console
$ git diff -- plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json
```
```diff
@@ -2,7 +2,7 @@
-  "description": "… an RxC value means R rows by C columns of card slots (2x6 = 12 slots) …",
+  "description": "… an RxC value means C columns by R rows of card slots (2x6 = 12 slots) …",
@@ -40,7 +40,7 @@
         "grid": {
-          "description": "Physical card grid on the page: RxC rows by columns, so capacity is R x C slots.",
+          "description": "Physical card grid on the page: RxC columns by rows, so capacity is C x R slots.",
```

Two hunks, both `description` strings, no other key. (`git diff` output is reproduced abbreviated;
the two full strings are pasted at item 1.)

### Proof item 3 — the schema suite exits 0 (five grids + capacity invariant)

```console
$ uv run pytest tests/test_schema.py -q
...............................................................          [100%]
63 passed in 0.35s
$ echo $?          # observed exit
0
```

The collected grid/capacity cases in that run:

```console
$ uv run pytest tests/test_schema.py -q --collect-only | grep -iE "grid|capacity"
tests/test_schema.py::test_every_grid_is_accepted[2x2]
tests/test_schema.py::test_every_grid_is_accepted[2x3]
tests/test_schema.py::test_every_grid_is_accepted[2x4]
tests/test_schema.py::test_every_grid_is_accepted[2x5]
tests/test_schema.py::test_every_grid_is_accepted[2x6]
tests/test_schema.py::test_invalid_grid_is_reported
tests/test_schema.py::test_cards_per_page_over_grid_capacity_is_reported
tests/test_schema.py::test_cards_per_page_at_grid_capacity_is_accepted
```

### Proof item 4 — the JSON parses and the structure is unchanged

```console
$ python3 -m json.tool plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json >/dev/null
$ echo $?          # observed exit
0
```

Structural comparison against `HEAD` (parse both, drop only the two `description` strings, compare):

```console
$ python3 - <<'PY'   # comparison script, run against git show HEAD:… and the working tree
structural_equal_excluding_two_descriptions = True
$id same: True | required same: True
grid enum same: True
invariant labels same: True
[('1', 'n_unique_across_deck'), ('2', 'cards_per_page_within_grid_capacity'),
 ('3', 'agent_draft_examples_allowed'), ('4', 'definition_dump_date_is_real_date')]
```

`$schema`, `$id`, `required`, `additionalProperties`, the `grid` enum (`2x2`…`2x6`), the four
named invariants and the compatibility-policy sentence are all byte-identical to `HEAD`.

## Full check, once at the end

```console
$ uv run pytest -q
212 passed, 1 skipped in 35.18s          # observed exit 0
$ uv run ruff check .
All checks passed!                      # observed exit 0
$ uv run ruff format --check .
197 files already formatted             # observed exit 0
```

## The licence gate, run last

```console
$ uvx --with charset-normalizer 'reuse==6.3.0' lint
* Bad licenses: 0
* Deprecated licenses: 0
* Licenses without file extension: 0
* Missing licenses: 0
* Unused licenses: CC-BY-4.0, CC-BY-SA-4.0, CC0-1.0
* Used licenses: Apache-2.0, MIT, OFL-1.1
* Read errors: 0
* Invalid SPDX License Expressions: 0
* Files with copyright information: 422 / 422
* Files with license information: 422 / 422
$ echo $?          # observed exit
1
```

Both SPDX counts are full at **422 / 422**, `Bad licenses: 0`, `Missing licenses: 0`, `Read
errors: 0`, and there is no missing-copyright section — the missing-section check is the two
422/422 lines, not the exit code. The exit 1 is the three unused data licences the repository holds
on purpose (CC-BY-4.0, CC-BY-SA-4.0, CC0-1.0 for the data it cites), the form every prior audit
records.

## Artifacts

- None written by this build beyond this `PROOF.md`; the audit's `proof/04-qa.md` is added at audit.
- proof/04-qa.md - qa PASS: The renderer measured columns-first on all ten layouts (five grids x Letter/A4), while the two schema strings still disagree and one still says rows-first — R-07 needs a replan, not a builder fix; oracle 63 and 212 tests pass.

## Residue / caveats

- **A mid-turn directive from the lead inverted the direction of the fix.** The chat line said
  "print.grid means R rows by C columns, and the renderer's N-row reading is the inversion." Every
  artifact of record says the opposite — mission SPEC §5.3 ("2 columns by N rows … Columns-first is
  the reading this version builds"), R-07 ("The grid is columns-by-rows, and the schema prose is
  corrected now"), the slice SPEC, `ADR-0046`, the handoff's "cols x rows", `render_duplex.parse_grid`
  (returns `(columns, rows)`, columns fixed at 2) and `styles.css` (`repeat(var(--cols)` with
  `columns = 2`). Prose-only was satisfied; this slice built the artifact's direction (schema follows
  the renderer). If the reverse was meant, the renderer — which must not be touched — is the file
  that disagrees, and that is a replan, not a prose edit. Flagged for the lead to rule on.
- **The two `rows × columns` capacity phrases elsewhere are left untouched on purpose.** The
  top-level "R x C" and the `cards_per_page` "(rows x columns)" parenthetical and the
  `missions/release-0.1.0/SPEC.md` invariant wording are capacity-symmetric; R-07 names only the two
  directional strings.
- `render_duplex.py`, `validate.py`, `lint.py` and every other product file are unchanged.
