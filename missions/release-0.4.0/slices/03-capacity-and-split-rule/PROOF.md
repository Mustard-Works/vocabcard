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

**The headline: 1,126 is a sum of two maxima; 643 is what the pair carries.**

The k-2 row's isolated maxima are **398 definition characters** and **728 example characters** —
**1,126 summed**. The paired curve never reaches that sum: the most example text that ever fits
beside a definition is **643 characters** (at definitions of 1–34 characters), and the largest
definition-plus-example total anywhere on the k-2 curve is **677** (a 34-character definition
beside that 643). Summing the two maxima therefore **overstates the paired maximum by 75%**
(1,126 against 643) and **the best pair of all by 66%** (1,126 against 677). This is the strongest
result of the measurement and the reason the paired-curve amendment exists: a budget built from
1,126 promises more text than any card can print. It belongs in the body of the proof, not in a
table note.

The k-2 curve's first points are `(1, 643) … (34, 643), (35, 600) … (368, 44), (369, 0) … (398, 0)`:
the example capacity falls in single example-line steps (~43–50 characters) as the definition
grows, and reaches 0 at 369 characters, where a one-character example already overflows beside
the definition, so the example is absent and the point measures the definition alone. The
`example_capacity_chars` maxima are never added to anything: they are a secondary figure of one
field with the other missing.

**The minimum paired total per band — the worst case a budget must respect.**

At each definition length `d` the layout carries totals up to `d + example_chars(d)`, so the band's
worst case is the **minimum of that total over the curve**: the largest total the band is
guaranteed to carry at every definition length, and therefore the **highest per-band budget that
is honoured at every definition length** — any admitted card has a total no larger than the floor,
and the floor is no larger than the most the cell carries at that card's definition length:

| band | curve | **minimum paired total (worst case)** | where it is reached |
|---|---|---|---|
| k-2 | full | **369** | exact, at `d = 369` (example 0); from 369 to 398 the total is the definition alone |
| 3-5 | sampled | **220** | bracket of the `(220, 300]` gap: `220 + ex(300)` = 220 |
| 6-8 | sampled | **277** | bracket of the `(160, 220]` gap: `160 + 117` |
| 9-12 | sampled | **277** | the same 2x4 row as 6-8 (one layout, two bands) |
| college | sampled | **220** | bracket of the `(220, 300]` gap: `220 + 0` |
| gre | sampled | **220** | bracket of the `(220, 300]` gap: `220 + 0` |

**The curve is monotone in all six rows, and that is what licenses eleven points.** The example
capacity is **non-increasing in the definition length** at every row (0 violations, checked point
by point): a longer definition never buys a longer example. Monotonicity is what makes a sample
sound — for any unsampled length `d` between measured points `d_i < d < d_{i+1}`, the example
capacity is bracketed, `ex(d_{i+1}) ≤ ex(d) ≤ ex(d_i)`, so an unsampled length cannot hide a value
outside its neighbours' brackets. **The total `d + ex(d)` is not monotone** (3-5 rises from 542 to
565 before it falls), so the sampled point's own minimum is not the worst case: the bracketed floor
is, and it sits up to **80 characters lower** (3-5: 300 at its sampled minimum, 220 guaranteed).
The k-2 row is the only full curve, so its 369 is exact.

**What that says about the candidate's 240-character budget — stated, not applied, because the
constants are the owner's choice.** 240 sits **above** the guaranteed floor of five of the six
bands (220–277) and **below** k-2's (369). At those five bands the sample cannot rule out a
definition length where the layout carries less than 240 in total, which would admit a card that
still overflows the cell; a full curve per band, or a per-band budget, is what would settle it. At
k-2 the same 240 is **1.5× under that band's worst case (369)** and **2.7× under the paired
maximum (643)**.

Derivation, from the committed `data/capacity.json` only — no browser, no index
(`uv run python ~/.hacf/vocabcard-hacf/data/proof/OPR.0.4.0.3/paired_totals.py`, observed exit 0):

```console
capacity: …/data/capacity.json (6 rows)
k-2    n=398 full     ex non-increasing=True  max ex=643 max total=677 (at d=34) min total measured=369 (at d=369) floor=369 [exact, at d=369]
3-5    n= 11 sampled: ex non-increasing=True  max ex=541 max total=565 (at d=24) min total measured=300 (at d=300) floor=220 [bracket, gap (220, 300] ex=0]
6-8    n= 11 sampled: ex non-increasing=True  max ex=527 max total=551 (at d=24) min total measured=337 (at d=220) floor=277 [bracket, gap (160, 220] ex=117]
9-12   n= 11 sampled: ex non-increasing=True  max ex=527 max total=551 (at d=24) min total measured=337 (at d=220) floor=277 [bracket, gap (160, 220] ex=117]
college n= 11 sampled: ex non-increasing=True  max ex=460 max total=508 (at d=48) min total measured=300 (at d=300) floor=220 [bracket, gap (220, 300] ex=0]
gre    n= 11 sampled: ex non-increasing=True  max ex=432 max total=480 (at d=48) min total measured=300 (at d=300) floor=220 [bracket, gap (220, 300] ex=0]
```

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
(**job `v040-exec-03-capacity-final` `rc=?` at `2027-01-01T01:02:23Z`** — the host records no exit
code; observed exit 0, and `measure.log` ends with the complete six-row write). Two independent
runs produced the same six rows to the character.

### Proof item 2 — the oracle

```console
$ uv run pytest tests/test_render_duplex.py -k "split or capacity" -v
collected 38 items / 37 deselected / 1 selected
tests/test_render_duplex.py::test_the_capacity_table_is_six_paired_curves_labelled_evidence_not_a_rule PASSED [100%]
======================= 1 passed, 37 deselected in 0.04s =======================
job=v040-exec-03-pytest-capacity-v rc=? at=2027-01-01T01:02:27Z   # host records no exit code; observed exit 0
```

Re-run by this round on 2027-01-01: `1 passed, 37 deselected in 0.08s`, observed exit 0. Case 17
is named in the output. **Case 16 is absent by design** — the split rule is gated, so it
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
job=v040-exec-03-consequence rc=? at=2027-01-01T01:02:04Z   # host records no exit code; the run's own log ends rc=0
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

**(b) is flat at 962 at every band by construction, not by measurement.** None of the candidate's
three tests reads the band, the grid or the type scale: the definition floor counts definition
words, the example floor counts example words, and the shared budget compares
`definition_chars + example_chars`. A count that no test can make vary with the layout is one
number repeated six times, not six results — the candidate is an **editorial** rule wearing a
capacity table, and 962 (1.31% of 73,204) is what it refuses at every layout. How the 962 divide:

| the 962 refusals | count |
|---|---|
| carry an example (the example floor can apply) | 749 |
| carry **no** example (the example floor cannot apply) | **213** |
| *test counts — a card can break more than one* | |
| fail the definition floor | 414 (234 with an example, 180 without) |
| fail the example floor | 260 — every one of them carries an example |
| exceed the shared budget of 240 characters | 296 (263 with an example, 33 without) |

The **213 are refused cards that carry no example at all**, and they are refused by the definition
floor or the shared budget (180 and 33 of them), never by the example floor: an example floor
cannot reach a card with no example. The 54,412 senses with no example are therefore **exempt from
the example floor only** — the definition floor and the budget still apply to them, which is why
the bucket is reported separately instead of being folded into the exemption or into the
example-floor count. The three test counts sum to 970 against 962 refusals because of that overlap.
(a) differs by band because it counts the refused cards that would physically have printed: 954 at
k-2, 929 at gre, the remaining 8 and 33 respectively already overflow.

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
sheet. The 962 is band-independent by construction (item 4), so this ratio moves with (d) alone:
the rule costs 28× the physical floor where the sheet is most forgiving and 23× where it is least.

### Proof item 6 — the definition is OPEN, the example's window is SETTLED

**The definition length is OPEN**: this build carries no definition-length rule, the slice does
not settle it, and it stays open until the owner answers the shape question. **The example's
4–18-token window is SETTLED**: it is v0.3.0's window, stated in `missions/release-0.3.0/SPEC.md`
§5.3 and tested in `tests/test_disambiguate.py` case 11, and nothing here reopens it. As
measurement evidence — not a decision and not the owner's instruction — the definition field over
the real index measures **median 10 words**, **p95 19 words / 104 characters**, **96.3% at or
below 20 words**, **97.3% at or below 120 characters**, with **92 senses carrying two glosses**,
over **73,204 senses**, run **read-only against `.cache/index.sqlite` on 2026-12-31**
(`uv run python ~/.hacf/vocabcard-hacf/data/proof/OPR.0.4.0.3/index_stats.py`; the host records
no exit code — `rc=?` — observed exit 0, log `index-stats.log`, re-run by this round and identical)
and reproduced from the same data by this round. These figures inform the
choice; they do not set a constant. Items 3–5 are **gated** on
`qitem-20261231235447-9dd3070328573fd5`.

### Proof item 7 — the fixed per-field cap is withheld and absent

A fixed per-field character cap and a shared budget with floors are different shapes. The
fixed-cap question waits for the owner; the recommended shape A adds no cap to `deck.schema.json`,
none to `lint.py` and no per-field maximum to the renderer, and this round changed none of the
three. Structural check (`uv run python …/structure.py`; the host records no exit code —
`rc=?` — observed exit 0, log `structure.log`, re-run by this round and identical):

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
  k-2 row is the only full curve. The sample is sound because the example capacity is
  non-increasing in all six rows, and each per-band minimum paired total is bracketed from that
  monotonicity rather than measured: 220–277 at the five sampled bands against 369 exact at k-2.
- **The candidate's 240-character budget is above the guaranteed worst case of five of the six
  bands** (220–277) and below k-2's 369, so this sample cannot show it safe at every band — a full
  curve per band would. The constant is untouched: it is the owner's choice, and this proof states
  the figure only.
- The proof scripts, logs and `consequence.json` live under
  `~/.hacf/vocabcard-hacf/data/proof/OPR.0.4.0.3/` and are not committed, as this project keeps
  its proof runs.
