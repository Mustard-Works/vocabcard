# PROOF - OPR.0.4.0.3 v0.4.0 capacity evidence and split rule — measure each band, apply a budget with floors, and measure the rule's cost on the real index

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

**Start: `c6dacc3bdc5d434ef59ca887964d1d0de51122d6`** on `feature/v0.4.0`. This round builds the
**measurement half** only. `SPEC.md` items 3–5 and the proof item marked `(GATED with items 3–5)`
are **gated on the owner's open decision `qitem-20261231235447-9dd3070328573fd5`** (*"Card text
budget: shared with floors (recommended), fixed split, or separate caps?"*), and they stay
unticked here: no rule shape, no floors, no budget, no per-field maximum and no case 16 was built
this round. The recommended shape A resembles the owner's direction; a recommendation is not the
decision.

Every number below is a rendered measurement of the shipping sheet on **build 1223 · Google
Chrome for Testing 148.0.7778.96**, with the four font digests `7fb917c8…` (Atkinson regular),
`5a3b0c8c…` (Atkinson bold), `97b2d4da…` (Source Serif 4 roman) and `15fbc7e4…` (Source Serif 4
italic) recorded in the file.

### Proof item 1 — the six-row paired capacity table

`plugins/vocabcard/skills/vocab-core/data/capacity.json` (sha256
`3115a95e927632427656e50e5e90fa59e366db4e03538dfe19856da5366a26b4`, 47,939 bytes) parses to
`vocabcard.capacity/v1` with exactly six band rows, each carrying `band`, `grid`, `type_scale`,
`definition_pt`, `example_pt`, a `pairs` list of `{definition_chars, example_chars}` points,
`curve`, integer `definition_capacity_chars` and `example_capacity_chars`, the browser path and
version, and the four font digests. It is labelled `"not a budget"` in both the file-level
`isolated_maxima` field and the `note`.

| band | layout | def/ex pt | definition alone | example alone | `pairs` |
|---|---|---|---|---|---|
| k-2 | 2x2 `extra-large` | 20.0 / 15.0 | 398 chars | 728 chars | **full**: every integer 1–398 |
| 3-5 | 2x3 `large` | 17.0 / 13.0 | 353 | 589 | `sampled: 1, 12, 24, 48, 72, 96, 120, 160, 220, 300, 353` |
| 6-8 | 2x4 `standard` | 14.0 / 11.0 | 351 | 639 | `sampled: 1, 12, 24, 48, 72, 96, 120, 160, 220, 300, 351` |
| 9-12 | 2x4 `standard` | 14.0 / 11.0 | 351 | 639 | `sampled: 1, 12, 24, 48, 72, 96, 120, 160, 220, 300, 351` |
| college | 2x5 `compact-medium` | 12.0 / 9.5 | 390 | 592 | `sampled: 1, 12, 24, 48, 72, 96, 120, 160, 220, 300, 390` |
| gre | 2x6 `compact` | 10.5 / 8.5 | 384 | 576 | `sampled: 1, 12, 24, 48, 72, 96, 120, 160, 220, 300, 384` |

The k-2 curve's first points are `(1, 643) … (34, 643), (35, 600) … (368, 44), (369, 0) … (398, 0)`:
the example capacity falls in single example-line steps (~43–50 characters) as the definition
grows, and reaches 0 at 369 characters, where a one-character example already overflows beside
the definition, so the example is absent and the point measures the definition alone. The
`example_capacity_chars` maxima are never added to anything: they are a secondary figure of one
field with the other missing.

**Method.** The routine is
`~/.hacf/vocabcard-hacf/data/proof/OPR.0.4.0.3/measure_capacity.py` — outside the repository, as
this project's proof scripts are; it adds no product code. A probe is one `.back-cell` marked up
exactly as `back_cells` marks it (a `.def` and an `.ex` as siblings, or one field with the other
absent) inside a page built by the renderer's own `fill_sheet`, wrapped by the renderer's own
`build_document` (page box, grid, stylesheet, `--def-gap`, the four faces), and read by the
renderer's own `open_document`, `check_fonts` and `measure_back_cells` — top-aligned, clipped,
re-measured, the larger of the two passes. Thousands of probes are batched into one document
per round and each bisection round renders all definition lengths at once. The measurement text
is a fixed English filler per field, so character count N is always the same N characters and
the curve is reproducible. Run:
`uv run python ~/.hacf/vocabcard-hacf/data/proof/OPR.0.4.0.3/measure_capacity.py`
(**job `v040-exec-03-capacity-final` rc=0**, log `measure.log`). Two independent runs produced
the same six rows to the character.

### Proof item 2 — the oracle

```console
$ uv run pytest tests/test_render_duplex.py -k "split or capacity" -v
collected 38 items / 37 deselected / 1 selected
tests/test_render_duplex.py::test_the_capacity_table_is_six_paired_curves_labelled_evidence_not_a_rule PASSED [100%]
======================= 1 passed, 37 deselected in 0.04s =======================
job=v040-exec-03-pytest-capacity-v rc=0
```

Case 17 is named in the output. **Case 16 is absent by design** — the split rule is gated, so it
is named only when items 3–5 are unblocked and built. Case 17 asserts the six rows, the k-2
curve at every integer length, the five named samplings, the non-increasing paired curve, the
integer capacities, the build and four digests per row, the `note`'s evidence-not-rule terms and
the "not a budget" label; it needs no browser and no fixture deck.

### Proof item 3 — (GATED with items 3–5), not built

The three-word-definition-plus-200-character-example refusal, the balanced pass and the absence
of a per-field maximum in the report are **not built**. They are gated with items 3–5 on
`qitem-20261231235447-9dd3070328573fd5`; this box stays unticked and no rule was invented to make
it tickable.

### Proof item 4 — the candidate rule's consequence on the real index

Read-only run over all **73,204 senses** (18,792 carry a usable example text; 54,412 carry none
and are the separate bucket):

```console
$ uv run python ~/.hacf/vocabcard-hacf/data/proof/OPR.0.4.0.3/consequence.py
$ sqlite3 .cache/index.sqlite?mode=ro   # the script's only open: sqlite3 uri mode=ro
job=v040-exec-03-consequence rc=0
browser: build 1223 · Google Chrome for Testing 148.0.7778.96
senses: 73204 (18792 with an example, 54412 without)
unique definition/example pairs: 72450
```

**The candidate's provisional constants** (named by the proof, not the rule the slice records):
shape A — floors of **3 definition words** and **4 example words**, a shared budget of **240
characters** on `definition_chars + example_chars`, and no per-field maximum. The definition is
the sense's first gloss and the example its first non-empty example text. A sense with no example
is recorded separately: the example floor cannot apply, so it is judged by the definition floor
and the budget against an empty example.

| band | (a) cards changed vs no rule | (b) refused by the rule | (d) cannot fit at full budget |
|---|---|---|---|
| k-2 | 954 | 962 | **34** (19 with example, 15 without) |
| 3-5 | 942 | 962 | **39** (28 / 11) |
| 6-8 | 937 | 962 | **39** (28 / 11) |
| 9-12 | 937 | 962 | **39** (28 / 11) |
| college | 938 | 962 | **36** (28 / 8) |
| gre | 929 | 962 | **41** (35 / 6) |

(b) is the same 962 at every band because the rule's text tests do not read the layout: 414
cards fail the definition floor, 260 the example floor and 296 the shared budget (a card can
break more than one), and 213 of the refused cards are in the no-example bucket. (a) differs by
band because it counts the refused cards that would physically have printed: 954 at k-2, 929 at
gre, the remaining 8 and 33 respectively already overflow.

(c) length distributions, **before** the rule and **after** it (the text tests are
band-independent, so the figures are the same at all six layouts):

| | p50 | p90 | p95 | max |
|---|---|---|---|---|
| definition characters, before (73,204) | 53 | 87 | 104 | 555 |
| definition characters, after (72,242) | 53 | 86 | 102 | 237 |
| example characters, before (18,792) | 52 | 83 | 95 | 588 |
| example characters, after (18,043) | 52 | 82 | 93 | 183 |

### Proof item 5 — the gap between refusals and "cannot fit"

**At k-2 the candidate rule refuses 962 senses (1.31%) while only 34 (0.05%) cannot fit at full
budget — the rule's own cost is 28× the measured physical floor; at gre it refuses 962 (1.31%)
against 41 (0.06%), 23×.** The gap is the rule's price as a design choice, not a property of the
sheet.

### Proof item 6 — the definition is OPEN, the example's window is SETTLED

**The definition length is OPEN**: this build carries no definition-length rule, the slice does
not settle it, and it stays open until the owner answers the shape question. **The example's
4–18-token window is SETTLED**: it is v0.3.0's window, stated in `missions/release-0.3.0/SPEC.md`
§5.3 and tested in `tests/test_disambiguate.py` case 11, and nothing here reopens it. As
measurement evidence — not a decision and not the owner's instruction — the definition field over
the real index measures **median 10 words**, **p95 19 words / 104 characters**, **96.3% at or
below 20 words**, **97.3% at or below 120 characters**, with **92 senses carrying two glosses**,
over **73,204 senses**, run **read-only against `.cache/index.sqlite` on 2026-12-31**
(`uv run python ~/.hacf/vocabcard-hacf/data/proof/OPR.0.4.0.3/index_stats.py`, rc=0, log
`index-stats.log`) and reproduced from the same data by this round. These figures inform the
choice; they do not set a constant. Items 3–5 are **gated** on
`qitem-20261231235447-9dd3070328573fd5`.

### Proof item 7 — the fixed per-field cap is withheld and absent

A fixed per-field character cap and a shared budget with floors are different shapes. The
fixed-cap question waits for the owner; the recommended shape A adds no cap to `deck.schema.json`,
none to `lint.py` and no per-field maximum to the renderer, and this round changed none of the
three. Structural check (`uv run python …/structure.py`, **rc=0**, log `structure.log`):

```console
schema cards.definition: keys=['description', 'minLength', 'type'] maximum=[]
schema cards.example_sentence: keys=['description', 'minLength', 'type'] maximum=[]
schema numeric limits: ['.properties.print.properties.cards_per_page.maximum']
lint.py cap-like names: []
renderer cap-like tokens: ['budget', 'definition_chars', 'example_chars']
renderer length comparisons: []
PASS: no per-field cap in deck.schema.json, lint.py or render_duplex.py
```

The schema's only numeric limit is `cards_per_page.maximum = 12`, and `minLength: 1` on the two
text fields is the pre-existing non-empty guard, not a floor. The renderer's `split` block is
still `{floors: {definition_words: 0, example_words: 0}, budget_chars: 0, applied: false}`, and
its `definition_chars`/`example_chars` are the report's per-card character counts, compared with
nothing.

## Artifacts

- proof/03-qa.md - qa PASS: gre re-measured from scratch reproduces all 11 paired points and both maxima (384/576); case 17 and 212 tests pass; 73,204 senses read-only give 962 refusals at every band against 34-41 that cannot fit; the gated rule half is correctly unbuilt.

## The licence gate, run last

```console
$ uvx --with charset-normalizer 'reuse==6.3.0' lint
* Bad licenses: 0
* Missing licenses: 0
* Unused licenses: CC-BY-4.0, CC-BY-SA-4.0, CC0-1.0
* Used licenses: Apache-2.0, MIT, OFL-1.1
* Read errors: 0
* Invalid SPDX License Expressions: 0
* Files with copyright information: 421 / 421
* Files with license information: 421 / 421
job=v040-exec-03-licence rc=?   # observed exit 1 (the three unused data licences)
```

Both SPDX counts are full at **421 / 421** (up from 420: this round's new `data/capacity.json`),
`Bad licenses: 0`, `Missing licenses: 0`, and there is no missing-copyright section — the
missing-section check is the two 421/421 lines, not the exit code. The exit 1 is the three unused
data licences the repository holds on purpose (CC-BY-4.0, CC-BY-SA-4.0, CC0-1.0 for the data it
cites), the form the previous audits record.

## Residue / caveats

- **Items 3–5 and proof item 3 are gated, not done**, on
  `qitem-20261231235447-9dd3070328573fd5`. A "fixed split" (B) or "separate caps" (C) answer
  replans them; B cannot express a short definition buying a longer example, and C is the shape
  being withdrawn.
- **The consequence figures are about a candidate, not the rule.** The constants (3 / 4 / 240)
  are provisional and named by the proof; the lead judges the four figures before any constant is
  treated as settled, and the slice records no constant while the shape is open.
- **`render_duplex.py` is listed in the slice's `hacf_touches` and is unchanged this round.** The
  measurement half needed no product code: the capacity routine calls the renderer's own
  functions from outside the repository, and the committed evidence is `data/capacity.json`. The
  rule half, when unblocked, is what edits the renderer and adds case 16.
- **The table is measured on Letter**, the mockup's page and the deck default; each row records
  `page_size: "letter"`. A4 is not tabled here.
- **The capacity curve's text is a fixed filler passage**, not real dictionary prose; the
  consequence run is what applies real definitions and examples. Characters, not words, are the
  measured unit.
- **The `sampled` rows are 11 points each**, so their curve is a sample and is named as one; the
  k-2 row is the only full curve.
- The proof scripts, logs and `consequence.json` live under
  `~/.hacf/vocabcard-hacf/data/proof/OPR.0.4.0.3/` and are not committed, as this project keeps
  its proof runs.
