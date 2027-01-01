---
name: vocab-restyle
description: The print-only step — change one or more of the deck's five `print` keys (`page_size`, `grid`, `cards_per_page`, `type_scale`, `theme`) and nothing else, preview the worst-looking card with `render_duplex.py <deck> --out build/ --preview N` before any full render, and re-enter `vocab-review` and then `vocab-render` because a new grid changes the fit and the per-week page arithmetic. States that a restyle needs no re-approval, because the seal covers ten text and provenance fields none of which this skill touches, and that a print-block refusal returns here rather than to `vocab-draft`.
---

# vocab-restyle — the print block, a preview first, and no new seal

This is step 6 of the chain and the only step that changes the sheet without touching the deck's
content. It edits one object — the deck's `print` block — shows the person a preview of the
worst-looking card before anything is printed, and then re-enters `vocab-review` and `vocab-render`,
because a new grid changes the fit and the per-week page arithmetic.

The scripts, their exit codes, the paths and the refusals are in `../vocab-core/SKILL.md` §1, §2, §4
and §6. This file cites it rather than restating it, and every command below runs under `python3` with
the project's environment — on this host `.venv/bin/python`, where Playwright lives.

**G6 is this skill's gate: the preview, before a full re-render** (mission §5.5). Its successor is
`vocab-review`. A print-block refusal is not a successor — it is a return here — and §6 says which
line travelled with it.

---

## 1. The five keys, and everything that is out of reach

A restyle edits the deck's `print` block, and only that object. The schema's `print` is closed
(`schemas/deck.schema.json:34`, `additionalProperties: false`) and requires exactly five keys (`:35`):

| Key | Domain | What a change does |
|---|---|---|
| `print.page_size` | `letter`, `a4` (`:37`) | The paper, and with it every cell's geometry |
| `print.grid` | `2x2 … 2x6` (`:42`) | The columns × rows on the page; capacity is 2 × N |
| `print.cards_per_page` | 4 … 12 (`:47`) | How many cards a page places; it drives the week arithmetic |
| `print.type_scale` | `extra-large`, `large`, `standard`, `compact-medium`, `compact` (`:53`) | The three type sizes `templates/styles.css:85–113` sets |
| `print.theme` | `color`, `dark`, `mono` (`:58`) | The ink palette, `templates/styles.css:53–77`; `dark` is screen-only (§7) |

**There is no sixth place for any of them.** The deck's top level is closed too (`:7`) and carries no
type scale, no colour and no geometry of its own: every presentation value this skill may change lives
inside `print`. The slice's wording — that `type_scale` "may also change on the deck" — has no second
field to point at, and this file says so rather than inventing one.

**Out of reach, all of it:** `cards[i].word`, `part_of_speech`, `definition`, `example_sentence`, every
`cards[i].provenance.*` field, `cards[i].approval_hash`, `cards[i].n`, `cards[i].week`, and the deck's
`grade_band`, `title`, `description` and `source_policy`. A change that needs one of those is not a
restyle; it is `vocab-draft`'s, `vocab-fetch`'s or `vocab-new`'s work, and §9 says which.

## 2. A restyle needs no re-approval, and the reason is the seal's field list

The seal covers exactly ten fields — the four card text fields `word`, `part_of_speech`, `definition`
and `example_sentence`, and the six provenance fields `definition_dump_date`, `definition_license`,
`definition_url`, `example_id`, `example_license` and `example_source`
(`scripts/approval_hash.py:83–94`, `CANONICAL_FIELDS`). **Not one of them is a `print` key.** The two
sets are disjoint by construction, so a restyle cannot move a hash; measured, three sealed cards still
report `match` after a page-size change, a grid change and a theme change (§10.5).

That is why this step does not re-run the seal, and why it does not send the deck back through
`vocab-draft`. `approval_hash.py --write --re-approve` exists for a **changed card text** and nothing
else (`../vocab-draft/SKILL.md`); running it here would ask the person to re-approve text nobody
edited. The seal is draft's act, under the validate gate; a restyle has nothing to seal.

## 3. The preview comes first — G6

The order is fixed:

```text
edit the print block → preview the worst-looking card → show it → vocab-review → vocab-render
```

- **Preview the card most likely to fail**: the longest definition, the longest example, the fullest
  back face. The command is `render_duplex.py <deck> --out build/ --preview N`
  (`../vocab-core/SKILL.md` §1); it writes `preview-card-N.png` beside `<deck>.html` (`:1104–1106`).
- **Show the preview to the person.** G6 is their gate — the print block stays as previewed, or it is
  reverted (mission §5.5). No full render happens until they have seen the card.
- **Never offer the full render first**, and never run one "to see whether it works". The preview is
  the cheaper check and it is the gate; a full render before it inverts G6.

**`--preview` exits 0 on an overflow, by design.** `run_preview` returns 0 whatever `overflow_px` it
measured (`scripts/render_duplex.py:1025`, `:1052`) and prints the card's entry plus
`… (a preview is the diagnostic path, not the gate)` (`:1047–1051`). Measured on an over-long card:
`overflow_px=130` and `rc=0` (§10.4). So:

- the preview **informs** and never gates. Its exit 0 is not evidence the deck fits, not a pass, and
  is never reported as one;
- it writes a **PNG**, not a PDF, and no `fit_report.json`. The gate is the print run's `pass` in
  `fit_report.json` (`../vocab-render/SKILL.md` §5);
- it still refuses what it cannot do — `require_cards` and `read_layout` run as usual
  (`:1085–1086`), the browser and fonts are still required, and a number outside the deck's card range
  is refused (`:1091–1097`). `require_approved` is the one check it skips (`:1087–1089`);
- it is **the only way to see a `dark` card** (§7).

**A preview that overflows is not a repair this skill makes.** The line says the card is long for its
cell. The renderer does not resize text, and a wider grid or a smaller `type_scale` is not a remedy for
a card that is too long — that is `vocab-draft`'s, with the fit report (`../vocab-render/SKILL.md`
§3.1, row 5). Measured: moving the same over-long card from letter to a4 changed its overflow from
130 px to 132 px and did not rescue it (§10.6).

## 4. Re-enter `vocab-review`, then `vocab-render` — never straight to render

A changed grid or `cards_per_page` changes the fit of every cell and the per-week page arithmetic, so
the deck is re-verified before it is re-printed:

```text
python3 plugins/vocabcard/skills/vocab-core/scripts/validate.py deck.yaml
python3 plugins/vocabcard/skills/vocab-core/scripts/lint.py deck.yaml --strict
```

then `vocab-render`. **Review first is the gate that catches what the renderer lets through.** Measured
on this host, two print blocks the renderer prints happily are refused by the validator (§10.3):

```text
$ validate.py walk/cpp-below-floor.yaml                       # print.cards_per_page: 3
print.cards_per_page: 3 is less than the minimum of 4                                    rc=1
$ render_duplex.py walk/cpp-below-floor.yaml --out build-09-cpp3/
render_duplex.py: wrote cpp-below-floor.pdf, cpp-below-floor.html, fit_report.json; pass=true …   rc=0

$ validate.py walk/grid-2x7.yaml                              # print.grid: 2x7
print.grid: '2x7' is not one of ['2x2', '2x3', '2x4', '2x5', '2x6']                      rc=1
$ render_duplex.py walk/grid-2x7.yaml --out build-10-2x7/ --preview 1
render_duplex.py: wrote preview-card-1.png; overflow_px=0 (a preview is the diagnostic path, not the gate)   rc=0
```

The renderer's own floor is `cards_per_page >= 1` (`scripts/render_duplex.py:275–277`) and its grid
parser takes any `2xN` (`:194–201`); the schema's are 4 and `2x6`. A restyle that skips review can
therefore print a deck at a setting the schema forbids — which is why the re-entry order is review and
then render, not render alone.

## 5. The page-fill acceptance: what a restyle re-asks, and what it does not

`lint.py --strict` exits 3 with a `page_fill` warning whenever a week's card count is not a multiple of
`cards_per_page` (`../vocab-review/SKILL.md` §6). G4's acceptance of that warning is the human's word
and one run's output — it is **not a field** — so a restyle says where that acceptance stands:

| The change | The previous G4 acceptance |
|---|---|
| Same session; `page_size`, `type_scale` or `theme` changed | **Still applies.** The arithmetic is untouched: measured, letter → a4 reproduced the identical line, `week 1: 3 cards leave 1 empty slot(s) at cards_per_page=4` (§10.2) |
| Same session; `cards_per_page` or `grid` changed | **Does not carry.** The line's own numbers move with the setting — the same three cards at `cards_per_page: 6` warn `week 1: 3 cards leave 3 empty slot(s) at cards_per_page=6` (§10.3) — so the warning is presented again as G4's decision |
| A fresh session, any change | **Ask again, and say why**: no field records the acceptance, so nothing in the deck can tell a new session it happened (mission §5.5) |

Present it as review does: **fix** — re-enter the skill that owns what changes, here `vocab-restyle`
for `grid` or `cards_per_page` — or **accept**, re-running `lint.py` without `--strict`. The warning
line is the artefact. An empty slot is never a defect to engineer away by adding cards or lowering
`cards_per_page`.

`week` is **not** one of the five keys, and a restyle does not rewrite it: the page-fill line is
recomputed from the existing `week` values at the new `cards_per_page`. `n` and `week` are positional
assignments `vocab-new` and `vocab-fetch` make (`../vocab-core/SKILL.md` §5), and outside this skill's
reach even though the seal does not cover them.

## 6. The print-block refusal returns here

When `vocab-render` reports exit 1 with **no `fit_report.json`** and a line from `read_layout`, the deck
comes back to this skill: the print block is what failed, and no other skill owns a print key.

`read_layout` refuses in six places (`scripts/render_duplex.py:264–291`): no `print` block
(`:267–268`), a `page_size` that is not `letter`/`a4` (`:270–271`), a non-integer `cards_per_page`
(`:274–275`), a `cards_per_page` below 1 (`:276–277`), the grid-capacity line (`:280–283`), and a grid
that is not `2xN` (`:194–201`). The one a restyle actually produces is the capacity line:

```text
$ render_duplex.py walk/broken-grid.yaml --out build-03-broken/     # grid 2x2, cards_per_page 8
render_duplex.py: print.cards_per_page 8 exceeds the 2x2 grid capacity of 4   rc=1
→ no fit_report.json, and the --out directory was never created: read_layout runs before
  mkdir (":1104"). The corrected print block — grid 2x3, cards_per_page 6 — re-renders at rc=0
  (§10.3).
```

**Never route a print-block refusal to `vocab-draft`.** Draft owns text and the seal and writes no
print field; a draft round on this deck would change a card to make a geometry error go away, which is
the one thing the chain must not do. The same defect is caught earlier on the ordered path: the
validator's capacity invariant prints `print.cards_per_page: 8 exceeds the 2x2 grid capacity of 4
(cards_per_page_within_grid_capacity)` and exits 1 (`scripts/validate.py:155–172`). Both lines are
true, each of its own script, and either way the deck returns here.

## 7. `dark` is screen-only, and setting it is a restyle that says so

`theme` is a print key, so a person can ask for `dark` here — and that deck then prints nothing. The
renderer refuses a `dark` print run at exit **2** with its one line (`scripts/render_duplex.py:59–60`,
`:1108–1109`), writing only `<deck>.html`. Say that out loud **at the moment the theme changes**,
before the preview, not after a failed print.

- **The preview is fine**, and is the only way to see the card: `--preview N` skips the theme check
  (`:1108`), exits 0 and leaves `preview-card-N.png` beside `dark.html` (§10.7).
- **A full render refuses:**
  `render_duplex.py: deck theme "dark" is screen-only; print themes are color and mono; use --preview <n> for a dark card`,
  exit 2, `<deck>.html` written before it (`:1104–1109`). Never re-run it "to see whether it works", and
  never substitute `color` for a person's `dark` without asking.
- **Changing the theme back** to `color` or `mono` is itself a restyle: it re-enters review and render
  like any other change, and it is the person's decision, not this skill's default.

## 8. The capacity table is evidence, not a rule

`data/capacity.json` is a set of **measurements**. It carries one row per band — `grid`, `type_scale`,
the definition and example sizes, the four face digests and the browser build they were taken in — read
at `page_size: letter` and `theme: color`, as the file's own `page_size`, `theme` and `note` keys say.
`vocab-new` reads a band's row for its defaults; that is its whole job.

- **Read it as measurement.** When a restyle touches `grid` or `type_scale`, cite the row and the
  configuration it was measured in; it is the recorded evidence of what fitted there.
- **It is not a rule.** No value in it forbids a grid or a type scale, and none is enforced anywhere.
  Once a deck moves off its band's row, the row no longer describes that deck — say so, and let the
  preview and the fit report answer instead.
- **The length rule exists, and this file does not own it.** `lint.py` gates a card's text **before**
  the renderer: at most two sentences, a non-empty definition, at least four words in it, at least
  four in the example, and definition plus example within the band's `B`
  (`../vocab-core/SKILL.md` §7). The fit gate stays the only **physical** gate. `capacity.json`'s
  per-field figures remain a secondary measurement: its own `isolated_maxima` key says they are not a
  budget and are never added, and the row's `exact_min_paired_total` is the evidence the shared
  budget was chosen above, not the budget itself. **A restyle onto a `(grid, type_scale)` pair the
  table never measured makes `lint.py` refuse the deck (`budget_unmeasured`)**, so cite a measured
  pair or expect a refusal — either way the remedy is a measured layout, never a hand-shortened
  card. Do not invent a length at a preview that overflows, and do not read a card's length as a
  licence to change a grid.

## 9. What a restyle never does

- **Never edits a card** — no word, part of speech, definition, example, `n`, `week`, provenance field
  or `approval_hash` (§1).
- **Never re-runs the seal.** `approval_hash.py --write` and `--write --re-approve` are `vocab-draft`'s,
  under the validate gate; a restyle has nothing to seal (§2).
- **Never offers a full render before the preview**, and never runs one to test a change (§3).
- **Never treats a preview's exit 0 as evidence the deck fits**, and never reports a PNG as the print.
- **Never sends a print-block refusal to `vocab-draft`** (§6).
- **Never claims the renderer will resize text** to make a grid work: it has no such flag
  (`scripts/render_duplex.py:7–11`), and a smaller face on a teaching card is exactly what the owner
  ruled out.
- **Never changes another file.** This skill's whole write is the deck's `print` block: it runs no
  script that writes, and produces no report, no PDF and no second deck. A change that needs a second
  file is a different slice's work, and it stops here.

## 10. The walk, pasted

Every line below was printed by the command above it, on this host, against
`plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py` at `0e658fd`, under `.venv/bin/python`.
The deck is the chain's own three-card `k-2` walk deck (`apple`, `river`, `beaver` — mission §5.10
check 6), copied per step and changed **only** in its `print` block. Transcripts and the PNGs are kept
under the slice's proof data.

### 10.1 The baseline — letter, 2x2, 4, extra-large, color

```text
$ render_duplex.py walk/walk.yaml --out build-00-baseline/
render_duplex.py: wrote walk.pdf, walk.html, fit_report.json; pass=true max_overflow_px=0 colophon_overflow_px=0 colophon_clearance_in=0.3255   rc=0
```

### 10.2 A page-size change: letter → a4, preview first

```text
print block before          print block after
print:                      print:
  page_size: letter           page_size: a4
  grid: 2x2                   grid: 2x2
  cards_per_page: 4           cards_per_page: 4
  type_scale: extra-large     type_scale: extra-large
  theme: color                theme: color

$ render_duplex.py walk/restyle-a4.yaml --out build-01-a4-preview/ --preview 3
{"back_col": 1, "back_row": 1, "col": 0, "definition_chars": 85, "example_chars": 41, "n": 3, "overflow_px": 0, "row": 1, "sheet": 1, "split_violations": []}
render_duplex.py: wrote preview-card-3.png; overflow_px=0 (a preview is the diagnostic path, not the gate)   rc=0
→ previewed before any full render: G6's gate. exit 0 is the preview's own path, not a fit verdict.

# after the person has seen the card — review, then render
$ validate.py walk/restyle-a4.yaml
(no output)                                                                       rc=0
$ lint.py walk/restyle-a4.yaml --strict
warning: week 1: 3 cards leave 1 empty slot(s) at cards_per_page=4 (page_fill)    rc=3
$ render_duplex.py walk/restyle-a4.yaml --out build-05-a4/
render_duplex.py: wrote restyle-a4.pdf, restyle-a4.html, fit_report.json; pass=true max_overflow_px=0 colophon_overflow_px=0 colophon_clearance_in=0.3359   rc=0

fit_report.json: pass true · sheets 1 · pages 2 · page_size a4 · grid 2x2 · cards_per_page 4
                 type_scale extra-large · theme color · colophon_clearance_in 0.3359 (floor 0.2)
PDF: 2 pages, MediaBox 0 0 594.96 841.92
→ the page-fill line is byte-identical to the baseline: a page-size change does not move the
  week arithmetic, so a G4 acceptance already given still applies (§5). The PDF's box is A4
  quantised by Chromium; PAGE_SIZES' nominal 595.28 × 841.89 pt (":148–160") is the CSS
  geometry, not what the printer sees.
```

### 10.3 A grid change: the broken print block, the return here, the corrected re-render

```text
$ render_duplex.py walk/broken-grid.yaml --out build-03-broken/      # grid 2x2, cards_per_page 8
render_duplex.py: print.cards_per_page 8 exceeds the 2x2 grid capacity of 4   rc=1
stdout empty; no fit_report.json; build-03-broken/ was not created.

$ validate.py walk/broken-grid.yaml                                  # review, the same defect earlier
print.cards_per_page: 8 exceeds the 2x2 grid capacity of 4 (cards_per_page_within_grid_capacity)   rc=1
→ row 2, and the line names both numbers: the print block is this skill's. Back here, not to draft.

# corrected print block: grid 2x3, cards_per_page 6
print:
  page_size: letter
  grid: 2x3
  cards_per_page: 6
  type_scale: extra-large
  theme: color

$ validate.py walk/restyle-grid.yaml
(no output)                                                                       rc=0
$ lint.py walk/restyle-grid.yaml --strict
warning: week 1: 3 cards leave 3 empty slot(s) at cards_per_page=6 (page_fill)    rc=3
$ render_duplex.py walk/restyle-grid.yaml --out build-04-grid/
render_duplex.py: wrote restyle-grid.pdf, restyle-grid.html, fit_report.json; pass=true max_overflow_px=0 colophon_overflow_px=0 colophon_clearance_in=0.3255   rc=0

→ the page-fill line moved with cards_per_page — 3 empty slots at 6, not 1 at 4 — so the
  earlier G4 acceptance does not carry and the warning goes back to the person (§5).
```

The two settings the renderer accepts and the schema refuses, measured on the same deck:

```text
$ validate.py walk/cpp-below-floor.yaml                    # print.cards_per_page: 3
print.cards_per_page: 3 is less than the minimum of 4                                     rc=1
$ render_duplex.py walk/cpp-below-floor.yaml --out build-09-cpp3/
render_duplex.py: wrote cpp-below-floor.pdf, cpp-below-floor.html, fit_report.json; pass=true …   rc=0

$ validate.py walk/grid-2x7.yaml                           # print.grid: 2x7
print.grid: '2x7' is not one of ['2x2', '2x3', '2x4', '2x5', '2x6']                       rc=1
$ render_duplex.py walk/grid-2x7.yaml --out build-10-2x7/ --preview 1
render_duplex.py: wrote preview-card-1.png; overflow_px=0 (a preview is the diagnostic path, not the gate)   rc=0
→ review is what stops both. Handing straight to render would have printed them.
```

### 10.4 The preview on an over-long card — exit 0, and it is not a pass

Card 2's definition lengthened to 451 characters; the preview renders it and reports the overflow:

```text
$ render_duplex.py walk/overlong.yaml --out build-02-overlong-preview/ --preview 2
{"back_col": 0, "back_row": 0, "col": 1, "definition_chars": 451, "example_chars": 28, "n": 2, "overflow_px": 130, "row": 0, "sheet": 1, "split_violations": []}
render_duplex.py: wrote preview-card-2.png; overflow_px=130 (a preview is the diagnostic path, not the gate)   rc=0
→ 130 px of overflow and exit 0: the preview informs and never gates. This is not a pass, and
  the remedy for the card is vocab-draft's with the fit report, not a new grid.
```

### 10.5 The seal after three restyles — every card still matches

Each of the three restyled decks (a4, grid 2x3/6, theme dark) compared against the walk deck:

```text
restyle-a4:   cards identical=True   print keys changed=['page_size']              non-print keys changed=[]
restyle-grid: cards identical=True   print keys changed=['grid', 'cards_per_page'] non-print keys changed=[]
restyle-dark: cards identical=True   print keys changed=['theme']                  non-print keys changed=[]

$ approval_hash.py walk/restyle-a4.yaml          # read-only match, not a seal
card 1: 8bb8a9da91b6d45146b561b0755c22ac658650439deacf96953db97923bc7b20 match
card 2: 61c1478a39e381679dc7fd2df9c57416e20350cb5d9d2f03562814f78978bf08 match
card 3: f25eded539833e3ec9de1b18e061b49d1358fd92097204c47158404b5e9af19d match   rc=0
→ the cards are unchanged field for field, and the ten sealed fields are untouched. Nothing to
  re-seal, nothing to re-approve (§2).
```

### 10.6 The same over-long card on a4 — a restyle does not rescue it

```text
$ render_duplex.py walk/overlong-a4.yaml --out build-06-overlong-a4/
render_duplex.py: wrote overlong-a4.pdf, overlong-a4.html, fit_report.json; pass=false max_overflow_px=132 colophon_overflow_px=0 colophon_clearance_in=0.3359   rc=1
stderr: (empty — 0 bytes)
fit_report.json: pass false · card 2 overflow_px 132 · cards 1 and 3 overflow_px 0
→ a page-size change moved the card's overflow from 130 px to 132 px and left it failed. A fit
  failure is draft's (vocab-render §3.1, row 5); restyle must not reach for a grid or a scale.
```

### 10.7 `dark`: the preview shows it, the print refuses it

```text
# theme changed to dark — a restyle, and it says the deck can no longer print
$ render_duplex.py walk/restyle-dark.yaml --out build-07-dark-preview/ --preview 1
{"back_col": 1, "back_row": 0, "col": 0, "definition_chars": 48, "example_chars": 27, "n": 1, "overflow_px": 0, "row": 0, "sheet": 1, "split_violations": []}
render_duplex.py: wrote preview-card-1.png; overflow_px=0 (a preview is the diagnostic path, not the gate)   rc=0
build-07-dark-preview/: restyle-dark.html, preview-card-1.png
→ the only way to see a dark card.

$ render_duplex.py walk/restyle-dark.yaml --out build-08-dark-print/
render_duplex.py: deck theme "dark" is screen-only; print themes are color and mono; use --preview <n> for a dark card   rc=2
build-08-dark-print/: restyle-dark.html
→ exit 2, the theme's own line, and the sheet written before the refusal. No PDF, no report.
```

### 10.8 The restyle's own diff — the print block, and nothing else

```text
$ git diff --no-index -- walk/walk.yaml walk/restyle-a4.yaml
@@ -2,7 +2,7 @@ grade_band: k-2
 title: River and Forest Words
 description: ''
 print:
-  page_size: letter
+  page_size: a4
   grid: 2x2
   cards_per_page: 4
   type_scale: extra-large

$ git diff --no-index -- walk/walk.yaml walk/restyle-grid.yaml
@@ -3,8 +3,8 @@ title: River and Forest Words
 description: ''
 print:
   page_size: letter
-  grid: 2x2
-  cards_per_page: 4
+  grid: 2x3
+  cards_per_page: 6
   type_scale: extra-large
   theme: color
```

Both diffs stop at the `print` block; no card, no hash and no header line appears in either.

## 11. Handoff

A completed restyle hands to **`vocab-review`**, and says that the chain continues to `vocab-render`
from there. Report:

- the key or keys changed, before and after;
- the preview command and its exit code, and the PNG's path — with the explicit note that its exit 0
  is the preview's path and not a fit verdict;
- that the cards and the seal were not touched, and the evidence (a diff confined to `print`, or a
  `match` run) (§10.5);
- where the G4 page-fill acceptance stands after this change (§5);
- for a `dark` theme, the renderer's exit-2 line and the fact that the deck is screen-only from now on
  (§7).

A print-block refusal that comes back here is reported the same way the renderer printed it — the line,
its exit code, and that no `fit_report.json` exists — and it is fixed **in the print block** and
re-entered through review and render.

## 12. No other file changes

The restyle's whole write is the deck's `print` block. It creates no report, no PDF, no PNG of its own
and no second deck: the preview's PNG and HTML belong to the renderer's output directory, and this
skill deletes nothing there either. If a restyle seems to need a card edited, a schema field added or
another skill's file changed, it has stopped being a restyle — say so and hand the row back, rather
than widening the change.
