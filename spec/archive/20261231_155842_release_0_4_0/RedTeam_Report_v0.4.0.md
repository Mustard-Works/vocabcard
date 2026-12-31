# Red Team Report — v0.4.0: the duplex PDF renderer, fit report and colophon

- **Feature:** v0.4.0 — `render_duplex.py`, `card_sheet.html`, `styles.css`, `fit_report.json`, the CC-BY-SA colophon
- **Inputs attacked:** `spec/active/Draft_PRD.md` (436 lines, draft), `docs/handoff/v0.4.0.md`,
  `docs/handoff/v0.4.0/mockup/` (HTML, front and back PNG, 2-page PDF), `schemas/deck.schema.json`,
  `SPEC.md` §5.5/§6/§8
- **Base commit:** `5dd9a46` (`docs: v0.4.0 Draft PRD, the two OFL fonts, and a k-2 mockup`)
- **Date:** 2026-12-31 · **Author:** `spec-red-team@vocabcard-hacf`
- **Method:** read the PRD, the handoff brief, the deck schema and the mockup; measured the mockup in the
  cached Chromium (build 1223) at print media, and inspected the committed PDF's structure and text.
  No code was written, no mission or slice was edited, no lore verb was run, nothing was committed.
  `spec/archive/` and `tests/candidate_outputs/` were not read. v0.3.0's mission and slices were not touched.

> **Numbering note.** These `R-nn` are v0.4.0 findings in a separate file. The v0.3.0 pass-2 report
> (`spec/active/RedTeam_Report.md`) keeps its own `R-nn` and `P2-nn`; no number here refers to it.

## Summary

| # | Severity | Finding | Block? |
|---|---|---|---|
| R-01 | P1 | The font gate checks two of the four faces the sheet uses, and `document.fonts.check()` returns **true** for a family nothing declares — a missing Bold/Italic file or a family-name mismatch still prints a fallback sheet. | decide |
| R-02 | **P0** | The colophon cannot carry the credits §5.7 mandates. The minimum text naming all three conditional credits is **299.5px** against **245.7px** of slack; the shortfall is taken out of the left side, collapsing deck band, week and card count to 39.3px on Letter and 17px on A4. The mockup draws the only credit set that fits. | **yes** |
| R-03 | P1 | "Nothing is written" (US-006, §5.5, test 6) contradicts "the HTML is written for every run, dark included" (§5.8). One of the two must go; test 6 is unbuildable until it does. | decide |
| R-04 | P1 | The deck title never prints, though `SPEC.md:88` requires it and the schema's own `title` description says "printed as given"; the colophon prints the grade band in its place. | decide |
| R-05 | P1 | The licence line is the one attribution element not derived: per-card `definition_license`/`example_license` are never read, and the artefact prints a scheme-less URL where §5.7 requires the full one. | decide |
| R-06 | P1 | The HTML written to `--out` has no stated way to resolve `templates/styles.css` and the bundled fonts; the mockup documents the fallback hazard in a comment and the PRD never closes it. | decide |
| R-07 | P1 | The schema says `print.grid` is "R rows by C columns"; the renderer builds "2 columns by N rows". The fix is one sentence, and it is deferred to "owed paperwork" while the build depends on the opposite reading. | decide |
| R-08 | P2 | `overflow_px` is first measured while the cell is centred, which reports half the true overflow (measured 100 vs 201). Only the post-adjustment figure is correct, and §8's "201 px" is reachable only that way. | no |
| R-09 | P2 | Two renders of the same page differ in exactly the two timestamp bytes; there is no `/ID`; the producer string is the browser build. The PRD pins nothing about PDF bytes and the fit report records no browser. | no |
| R-10 | P2 | The mockup is 2x2-only in geometry and carries constants the contract does not (`0.13in` gap, `-0.02em` tracking, colophon padding/line-height/ellipsis, a solid `0.5pt` rule duplicating the dashed cut line), so the §8 reproduction is not derivable from the PRD. | no |
| R-11 | P2 | The renderer's deck-level refusals are one case (null approval hash); `cards_per_page` over capacity, an empty deck, an unparsable grid and a card with no example all reach layout undefined. | no |
| R-12 | P2 | The preview's exit code on an overflowing card, whether it writes `fit_report.json`, and whether the PNG is the sheet or the cell are all unstated. | no |
| R-13 | P2 | "Newest `chromium-*` build" is an undefined ordering: by name `chromium-999` outranks `chromium-1223`, and two 1223 builds are cached on this machine. | no |
| R-14 | P2 | Source Serif carries the reserved name "Source"; Chromium's unmodified subset is safe (measured in the mockup PDF), but the PRD never forbids instancing the variable font, which would be a Modified Version. | no |
| R-15 | P2 | Every print-geometry case is browser-backed and skips without a cached Chromium, so "100% pass" is achievable with the product's entire output untested. | no |

**Counts: P0 × 1, P1 × 6, P2 × 8 (15 findings).**
**I would block on R-02.** R-01, R-03, R-04, R-05, R-06 and R-07 are cheap to resolve in this same pass and each
changes the artefact or the contract before code is written.

---

## R-01 — P1 — The font gate cannot see two of the four faces, nor a family nobody declared

**Claim under attack.** §5.9:337–338 — *"the renderer asserts `document.fonts.check()` for both faces and
that both report `loaded`; a miss exits 1 naming the face and the path it tried. A silent fallback to Times
is the failure mode this exists to prevent."* US-008 (PRD:122) makes this P0 behaviour.

**Measured**, in the cached Chromium (build 1223), against the mockup at print media:

| probe | real font path | font path rewritten to a missing directory |
|---|---|---|
| `document.fonts.check('64px "Atkinson Hyperlegible"')` | `true` | `false` |
| `document.fonts.check('20px "Source Serif 4"')` | `true` | `false` |
| `document.fonts.check('20px "No Such Family 12345"')` | **`true`** | **`true`** |
| the four `FontFace` objects' `.status` | all `loaded` | all `error` |
| width of "definition overflow measurement" at 20px | Atkinson **288.61px**, Source Serif **298.03px**, generic serif 264.41px | all three **264.41px** |

So the gate does catch a broken relative path — the failure the PRD names at §2:80 and §7:419 — and that part
is worth keeping. Two holes remain:

1. **It checks two faces; the sheet uses four.** §5.1:139–142 lists Regular and Bold for the fronts and Roman
   and Italic for the backs. `check('64px "Atkinson Hyperlegible"')` resolves the 400/normal face, but every
   front word is set at **700** and every example at **italic** (§5.5:227, mockup:154–160). Delete
   `AtkinsonHyperlegible-Bold.ttf` and the word prints in the regular cut or in Helvetica; delete
   `SourceSerif4Italic-VF.ttf` and every example prints in a system italic. Both pass the gate. `check()` takes
   a font shorthand, so the fix is `'700 64px …'` and `'italic 15px …'` — or, better, require each declared
   `FontFace` to exist by family+weight+style with `status === 'loaded'`, which is the one signal that
   separates the real column from the broken one above.
2. **An undeclared family passes.** `check()` returns `true` for a family no `@font-face` mentions, because the
   fallback font is a loaded font. A typo between the `@font-face` name and the `font-family` token — or a
   generated stylesheet that omits the block — prints Helvetica with a passing gate. A glyph-width probe (the
   288.61 vs 264.41 split above) or the `FontFace` status list is the only thing that distinguishes it.

**Why it matters.** US-008 exists because "a silent font fallback is the failure mode". The mechanism as
written prevents one of the three ways it can happen. And the PRD's own §5.1:147 cites
`document.fonts.check` as evidence the *mockup* rendered both faces — that sentence is not evidence of
anything, though the PDF's embedded font list (`AAAAAA+AtkinsonHyperlegible-Bold`,
`BAAAAA+AtkinsonHyperlegible-Regular`, `CAAAAA+SourceSerif4Roman-Regular`,
`DAAAAA+SourceSerif4Italic-Italic`) does establish it for that artefact.

**What would fix it.** Replace §5.9:337–338 with: collect `document.fonts`, require one entry per
(family, weight, style) the sheet uses — four — each `status === 'loaded'`, and exit 1 naming the missing one
and its `src` URL; add a width probe against the generic fallback so an undeclared family is caught. Extend
test 10 to delete each of the four files in turn.

---

## R-02 — P0 — The colophon cannot carry the credits §5.7 requires, and the mockup never tests the case that breaks it

**Claim under attack.** §5.7:289–307 — one band at the foot of every page carrying the wordmark, the band, the
week(s), the card count, the CC BY-SA URL, the Wiktionary and kaikki.org credits, **and**, conditionally, the
Open English WordNet team, Princeton WordNet and Tatoeba contributors (PRD:299–302). US-005 (PRD:119) is P0.

**Measured** on the mockup (Letter, 816 CSS px sheet, 6pt/8px colophon, `padding: 0.02in 0.18in 0`), with the
mockup's own credit line in place:

| quantity | px | in |
|---|---|---|
| space available between the 0.18in paddings | 781.4 | 8.14 |
| left cell (`VOCABCARD · k-2 · Week 1 · 4 cards`) | 132.6 | 1.38 |
| flex `gap` (0.2in, mockup:167) | 19.2 | 0.20 |
| right cell (CC BY-SA URL + Wiktionary/kaikki.org) | 383.9 | 4.00 |
| **middle slack** | **245.7** | **2.56** |

The *minimum* text that names the two conditional credit sources —
`" · Open English WordNet team and Princeton WordNet, Tatoeba contributors (CC0 1.0)"`, 82 characters at the
same face and size — measures **299.5px**. It does not fit in 245.7px by **54px**, and any wording that also
labels it ("examples:") is longer. On A4 the slack is 223.4px, so the shortfall is ~76px.

**What the layout does with the shortfall** is the damaging part. `.right` is `white-space: nowrap` with no
`min-width: 0` and keeps its full width; `.left` carries `overflow: hidden; text-overflow: ellipsis`
(mockup:175–176), so it absorbs the entire deficit:

| page size | `.left` before | `.left` after the full credit set | visible |
|---|---|---|---|
| Letter | 132.6px | **39.3px**, `scrollWidth 133 > clientWidth` | ~2 characters — the wordmark |
| A4 | 132.6px | **17px**, `scrollWidth 133 > clientWidth` | nothing |

The deck band, the week and the card count — three of the five things §5.7:291–295 puts on the left — are what
gets ellipsized. The credits survive; the identification does not. On both page sizes the right cell then ends
exactly at the padding edge with **0.0px** of slack, so a longer deck band, a wider week range (`Weeks 1–12`)
or a different browser's face pushes the credit line itself past the page edge, where
`.sheet { overflow: hidden }` (mockup:103) clips it.

**Why it blocks.** The whole point of §5.7 is that the attribution travels on the paper rather than in the
repository. The design satisfies it only for the deck that has no fallback examples — and the fallback
examples are the reason the pipeline exists (SPEC:246). The mockup is a faithful drawing of the one case that
fits, and its annotation (mockup:204–207) discusses the *vertical* margin carefully while saying nothing about
the horizontal one. Test case 8 (PRD:370) tests that the credits are *derived*; nothing tests that they
*print*. A P0 obligation with no gate is the v0.2.0 20-word gate again.

**What would fix it.** Three changes, any two of which suffice: (a) give the band a defined overflow policy —
wrap the right cell to a second 6pt line inside the 0.44in band, which the band's height already affords;
(b) split the band into fixed zones (wordmark/band/week left, URL + credits right) with the credits allowed to
wrap and the left side reserved; (c) add a test that prints a deck carrying one `oewn-2026` and one
`tatoeba-cc0` example and asserts every colophon string is present in the extracted PDF text — `pdftotext`
on the mockup already shows the mechanism works for a whole-string check.

---

## R-03 — P1 — A dark print run both writes nothing and writes the HTML

**Claim under attack.** US-006 (PRD:120): *"exits 2 … nothing is written"*. §5.5:218–223: *"and writes
nothing"*. §5.8:321–323: *"The HTML is written for every run, in the deck's own theme (dark included),
because the toolchain and the user both need something to look at."* Test case 6 (PRD:368): *"Exit 2, one
line naming `color` and `mono`, no output file."*

**Measured.** The statements cannot all hold. A dark `--out` run either writes `<deck>.html` — contradicting
US-006, §5.5 and test 6 — or it does not, contradicting §5.8. Test 6 is written against the former reading and
its assertion ("no output file") is a directory listing, so whichever the builder implements, one of the two
sentences is false and one test or one user-visible promise is wrong.

**Why it matters.** The dark refusal is the most carefully written part of the PRD: it has the only exact
stderr string (§5.5:220), the only stated rationale for the user (":"a dark sheet costs a great deal of ink and
mis-registers visibly on a duplex flip"), and an exit code. It is also the one place a builder will discover
the contradiction immediately, and the cheap resolution — "the HTML is written; no PDF, no fit report" — is not
what US-006 says.

**What would fix it.** Choose: either the dark run writes `<deck>.html` and nothing else (then amend US-006,
§5.5 and test 6 to "no PDF and no fit report"), or it writes nothing (then amend §5.8:321–323 and say so).
State which files exist after a refusal in one sentence, and make test 6 a `set(os.listdir(out))` assertion.

---

## R-04 — P1 — The deck title never reaches the paper

**Claim under attack.** §5.7:291–292 — *"Left: `VOCABCARD` wordmark in the accent, **the band**, the week(s), and
the card count."* The mockup prints exactly that (mockup:225, `VOCABCARD · k-2 · Week 1 · 4 cards`).

**Measured.** Two contracts of record require the deck's *title* on the sheet, and neither the PRD nor the
mockup prints it:

- `SPEC.md:88` (US-009, P0): *"Each PDF sheet carries **deck title**, week, the CC-BY-SA 4.0 URL and credits…"*.
- `deck.schema.json:23–25`: `title` — *"Deck title, printed as given."* A field description in the authoritative
  schema, on a **required** deck field, that states a print behaviour the renderer does not implement.

**Why it matters.** "The band" is `grade_band` (k-2), not the title. A teacher with three k-2 decks prints three
sheets that are indistinguishable on paper. It is also the "T" of CC BY-SA's TASL: the adapted material is
identified by its title, and the sheet identifies it by grade level only. This is a one-token fix in the
colophon and it collides with R-02's bandwidth — which is the reason to settle both together rather than
sequentially.

**What would fix it.** Put `deck.title` on the left, in place of or before the band (`<title> · k-2 · Week 1 ·
4 cards`), print the schema's "printed as given" claim truthfully, and add it to the R-02 width budget.

---

## R-05 — P1 — The licence line is boilerplate; every other credit is derived

**Claim under attack.** §5.7:304–305 — *"The full URL `https://creativecommons.org/licenses/by-sa/4.0/` prints
in the band; the deck's `source_policy.license` is printed verbatim when it differs."* §6:409 — *"DO NOT print
attribution as boilerplate. Credit what the deck's provenance actually contains."*

**Measured.**

- The schema makes licences **per card**: `definition_license` (schema:179–183) and `example_license`
  (schema:193–197) are required, non-empty strings on every card. The renderer reads neither. The sheet's
  licence claim is the literal CC BY-SA URL for every deck, whatever the cards say, and
  `source_policy.license` is substituted only when it "differs" — a comparison the PRD does not define
  (differs from what, by which normalisation?).
- The artefact does not print the URL the PRD requires. §5.7:304 asks for
  `https://creativecommons.org/licenses/by-sa/4.0/`; the mockup prints `creativecommons.org/licenses/by-sa/4.0/`
  (mockup:226 and :262), and the committed PDF's extracted text confirms the scheme-less form. A paper reader
  can still resolve it, but the "full URL" contract and the artefact disagree on the one string a licence
  reviewer will look for.
- The credits that *are* derived are derived from `example_source` only (§5.7:296–303), which is correct for
  examples. Definitions are assumed uniform (Wiktionary via kaikki.org) and never checked against
  `definition_source`.

**Why it matters.** The sheet's licence statement is the artefact's legal claim. Deriving the credits and
hard-coding the licence is the inversion of the negative constraint at §6:409, and it is the one attribution
element with no test: case 8 (PRD:370) varies `example_source` only.

**What would fix it.** Either (a) derive the licence line too — print the distinct `definition_license` and
`example_license` values present on the deck, refusing a deck whose licences are not BY-SA-compatible — or
(b) state explicitly that the renderer prints one deck-level licence and that `validate.py` (not the renderer)
owns compatibility, and say where that invariant lives. Print the full `https://` URL either way.

---

## R-06 — P1 — The output HTML has no defined way to reach the stylesheet or the fonts

**Claim under attack.** §5.8:321–323 writes `<deck-stem>.html` into `--out`. §5.9:334–335 —
*"`@font-face` points at the bundled TTFs by a path relative to `styles.css`"*. §5.2:160 keeps the templates
under `plugins/vocabcard/skills/vocab-core/templates/`.

**Measured.** The PRD never says whether the written HTML links `templates/styles.css` by relative path,
inlines it, or writes a copy of the CSS beside itself — and the three give different answers:

- linked by relative path from `--out`: works only while `--out` sits at a depth the author guessed, or not at
  all when `--out` is `build/` or `/tmp/x`;
- inlined: the `@font-face` URLs were written relative to `templates/`, so they resolve relative to
  `--out/<deck>.html` and break — which is R-01's measured `error` state, caught only if the gate runs on the
  *written* file and not on a temp copy;
- copied: two sources of truth for the sheet, the thing §5.8:311–313 forbids for geometry and allows here by
  omission.

The mockup knows the hazard and says so in a comment (mockup:13–16): *"Open this file from inside the
repository; a copy opened elsewhere falls back to system faces."* That is the product HTML's default
behaviour, undocumented.

**Why it matters.** The fit report is measured on a document, and the PDF is printed from a document; if the
renderer measures a temp file in the plugin tree and writes the HTML elsewhere, the report describes a
document the user does not have. The user opens the HTML, sees Times, and the fit report says it fits.

**What would fix it.** State one rule: the renderer writes `<deck>.html` with the stylesheet **inlined** and
the `@font-face` `src` rewritten to absolute `file://` URLs resolved at run time; the fit report and the PDF
are produced from that exact document. Add a test that opens the *written* HTML from a `tmp_path` `--out` and
asserts the four faces are `loaded` there.

---

## R-07 — P1 — The schema says rows-by-columns; the renderer builds columns-by-rows

**Claim under attack.** `deck.schema.json:5` — *"`grid` is the physical capacity of the printed page - an RxC
value means **R rows by C columns** of card slots (2x6 = 12 slots)"* — repeated at schema:43 ("RxC rows by
columns"). §5.3:170–173 builds the opposite: *"`print.grid` is a `2xN` value: **2 columns by N rows**.
Columns-first is the reading this version builds."* §5.12:387–388 defers the schema to "owed paperwork,
carried not fixed here".

**Measured.** Capacity is symmetric (`2x6` = 12 slots either way), so `validate.py`'s
`cards_per_page_within_grid_capacity` invariant is unaffected — that half of the PRD's argument is correct.
Everything else differs: under the schema's reading `2x6` is two rows of six columns (1.42in × 2.64in cells on
Letter); under the renderer's it is six rows of two columns (4.25in × 1.76in). The only place a deck author
learns which number is which is the schema description, which says the opposite of the build. The renderer
parses the string and never checks it against anything.

**Why it matters.** This is a silently wrong deck, not an error: a third-party deck written from the schema
renders twelve narrow columns, passes validate, passes lint, passes the fit gate if the text fits, and prints
wrong. The fix is one clause of prose in a `description` — no field, no enum, no invariant, so it is inside
v0.4.0's own "no schema change" boundary (§3:106) — and deferring it keeps a known-false statement in the
contract of record while the build depends on the opposite reading.

**What would fix it.** Fix the two descriptions in this version (they are prose; the compatibility policy at
schema:4 is untouched), then drop §5.12 step 5. If the intent is genuinely to leave the schema alone, say
which number `grid` means in the *handoff and the deck-writing skill* as well, so no author reads the schema
first — but that is the more expensive option.

---

## R-08 — P2 — The first measurement reports half the overflow

**Claim under attack.** §5.6:249–259 — `overflow_px = ceil(max(0, scrollHeight − clientHeight, scrollWidth −
clientWidth))`, then *"adds the `overlong` class … re-measures, and only then writes the PDF. The reported
number is the post-adjustment measurement."*

**Measured** on the mockup's long card, as the PRD describes the sequence:

| state | `scrollHeight − clientHeight` | formula |
|---|---|---|
| centred (`.back-cell`, `justify-content: center`, mockup:141) | 607 − 507 | **100** |
| top-aligned (`.overlong`, mockup:144) | 708 − 507 | **201** |
| true content overflow, from the last child's rect | — | 200.8 |

The centred flex container overflows symmetrically, and the top half is not part of the scrollable overflow
area — the classic flex-centring clip. The first pass therefore under-reports by half. The *decision* survives
(a positive overflow is still positive), and the *reported* number is correct because it is re-measured after
top-alignment — but the contract's own 201 (§2, §5.1:148, §5.12 step 3, §8:435) is reachable only
post-adjustment, and a builder who reports the first measurement reproduces 100 and concludes the mockup is
wrong.

**Why it matters.** It is a two-pass invariant with a hidden precondition. It also means the width half of the
formula and the height half are measured under different layouts (the `overlong` class changes only the
vertical distribution), so the report's single number mixes two states.

**What would fix it.** Top-align before the first measurement (make `overlong` a measurement-time class applied
to every back cell, or measure an inner wrapper's `scrollHeight`), so both passes see the same geometry; or say
plainly that the first pass is a coarse "does anything overflow" test and only the second number is reported.

---

## R-09 — P2 — The PDF is deterministic except for exactly two bytes, and nothing records how it was made

**Claim under attack.** §5.6:260 — *"`fit_report.json` — deterministic, no timestamp, keys sorted"* — and
§8:435's mockup-reproduction metric. The PRD makes no claim about the PDF's bytes, and says nothing about what
makes them.

**Measured.** Two `page.pdf(prefer_css_page_size=True, print_background=True)` renders of the mockup, 2.2s
apart, in the same browser: both 84,878 bytes; **2 differing bytes**, both the seconds digit inside
`/CreationDate (D:2026…)` and `/ModDate`; content streams, object order, font subsets and page tree are
byte-identical. The committed mockup PDF has the same size and structure, `Producer Skia/PDF m148`, **no
`/ID`**, two `/MediaBox [0 0 612 792]`. Font subset tags are assigned in first-use order
(`AAAAAA+…`, `BAAAAA+…`, `CAAAAA+…`, `DAAAAA+…`), so they are stable for a given document.

So the honest answer to "is the PDF deterministic at all" is: **deterministic modulo the two Skia timestamps,
which `page.pdf()` does not expose an option to fix.** The nondeterminism is small, known and localisable — and
unstated.

**Why it matters.** §8:435 asks a future proof to show the renderer "matches `docs/handoff/v0.4.0/mockup/`".
Read as bytes that is unachievable; read as geometry and measurement it is achievable and I reproduced the
201px. The PRD should say which, or the slice proof will chase a diff of two timestamp bytes.
`fit_report.json` also records no browser path, build or version — an overflow number without the engine that
measured it is not auditable across a cache change.

**What would fix it.** Say that byte-identity is not claimed and that reproduction means page size, page
count, cell geometry and `max_overflow_px`; add `browser`, `browser_version` and the four font digests to
`fit_report.json` (they are already collected for the proof per §5.12 step 4, so this costs nothing); and note
that `--preview` PNGs inherit the same rule.

---

## R-10 — P2 — The mockup is a 2x2 drawing with constants the contract does not contain

**Claim under attack.** §5.12 step 2 (PRD:383) — *"Build `styles.css` from the mockup's token block"* — and
§8:435's reproduction metric.

**Measured**, from the mockup's stylesheet:

- **Geometry is 2x2-only.** `grid-template-columns: 1fr 1fr; grid-template-rows: 1fr 1fr` (mockup:113–114) and a
  single `.cut-h` at `calc((100% - var(--band-h)) / 2)` (mockup:125). Grids 2x3–2x6 need N−1 horizontal cut
  lines; §5.3:182–186 says "between each pair of rows" and never gives the arithmetic. The mockup cannot be
  the source for it.
- **A solid rule duplicates the dashed cut line.** The band's top edge carries both `.cut-band`
  (`1px dashed`) at `bottom: var(--band-h)` (mockup:126) and `.colophon { border-top: 0.5pt solid
  var(--accent) }` (mockup:173) at the same y. §5.3:182–186 specifies one dashed stroke there. The PNG shows
  the solid rule winning.
- **Constants absent from §5.5/§5.3:** the definition↔example gap `0.13in` (mockup:141, which sets the
  content height the fit report measures), the word's `letter-spacing: -0.02em` (mockup:136, which changes the
  word's width), the front cell's `overflow-wrap: anywhere` (mockup:137), the colophon's
  `padding: 0.02in 0.18in 0`, `line-height: 1.15` and `text-overflow: ellipsis` (mockup:167–176), and
  `align-items: flex-start` on the colophon.

**Why it matters.** Anyone re-deriving `styles.css` from the PRD alone gets a *different* measured overflow —
the 0.13in gap alone is 12.5px of a 507px cell. The reproduction metric at §8:435 is therefore not checkable
from the PRD, only from the mockup, while the PRD is the contract. Either the mockup is the spec for the
stylesheet or the PRD is; both cannot be.

**What would fix it.** Put the missing constants in §5.5 as an explicit token table (gap, tracking, front-cell
alignment and wrap, colophon padding/line-height/overflow), give the horizontal cut-line arithmetic for N
rows, and resolve the duplicated band rule to one stroke.

---

## R-11 — P2 — The renderer's deck refusals are one case, and the other four reach layout undefined

**Claim under attack.** §5.8:319–320 — *"Exit codes: 0 printed and `pass` true; 1 a deck, browser, font or fit
failure"* — against §5.8:314–316, which specifies exactly one deck refusal (`approval_hash: null`) and says the
renderer *"does not re-validate the schema"*.

**Measured.** The schema makes four things invalid that the renderer can still be handed, because the renderer
is a CLI a user runs by hand (§5.6:245) and §5.8:316 says it will not re-check them:

| input | schema position | renderer behaviour specified |
|---|---|---|
| `cards_per_page` > grid capacity (e.g. `2x2`, 8) | invariant `cards_per_page_within_grid_capacity`, schema:5 | none — cell loop has 4 slots for 8 cards |
| `cards: []` | `minItems: 1`, schema:98 | none — sheet count 0, `pages` 0 (even, so the pass gate can be satisfied) |
| `grid: "3x3"` or `"2X6"` | enum, schema:45 | none — parse failure inside the CLI |
| a card with an empty `example_sentence` | `minLength: 1`, schema:141 | none — the back renders one element |
| `approval_hash` null | allowed | exit 1 naming the card (§5.8:314) |

**Why it matters.** The exit-code sentence promises a "deck failure" path that has no defined trigger but
`approval_hash`. An empty deck passes the `pages` even test and produces a `pass: true` report on zero cards,
which is precisely the kind of vacuous gate the project has already been burned by. A capacity overflow is
worse: eight cards on four slots is an `IndexError` or a silently dropped card, depending on the loop.

**What would fix it.** List the renderer's preconditions as refusals with exit 1 and one line each: `cards` is
non-empty; `grid` parses as `2xN`; `cards_per_page ≤ 2×N`; every card has a non-empty `example_sentence`. Ten
lines of code, five lines of spec, and the "deck failure" exit code stops being a promise without a subject.

---

## R-12 — P2 — The preview's exit code and artefacts are unstated

**Claim under attack.** §5.10:340–352.

**Measured as absent.** The section says the preview renders one card, writes `preview-card-<n>.png` at device
scale 2, does not write a PDF, may render a null-hash card, and that "its report entry is the same shape as a
print run's". It does not say: whether a preview **writes `fit_report.json` at all** (or only carries the entry
in memory); what its **exit code** is when the measured card overflows, given that `pass: false ⇒ exit 1` at
§5.6:283–285 without qualification; or whether the PNG is the **whole sheet** (816×1056 at scale 2) or a crop
to the card. Test 7 (PRD:369) asserts a PNG is written and that an over-long dark card reports
`overflow_px > 0` — it asserts no exit code, so the test cannot settle it either.

**Why it matters.** The preview exists to be the diagnostic path: a user previews the card that is failing to
see *why*. If it exits 1 on overflow, a scripted preview stops on the diagnostic. If it writes
`fit_report.json` into `--out`, it overwrites a print run's report. Either is defensible; neither is stated,
so a builder guesses and a test written later disagrees.

**What would fix it.** One sentence each: preview exit 0 when the PNG is written (the report entry records the
overflow); preview writes no `fit_report.json`; the PNG is the sheet at the card's print cell.

---

## R-13 — P2 — "Newest `chromium-*`" is an undefined ordering on the one machine that matters

**Claim under attack.** §5.9:327–331 — *"then the newest `chromium_headless_shell-*` or `chromium-*` build under
the Playwright cache (`~/Library/Caches/ms-playwright` on macOS …)"*.

**Measured.** This machine caches four directories: `chromium_headless_shell-1223`, `chromium-1223`,
`ffmpeg-1011`, and nothing newer. "Newest" is undefined three ways:

1. **By name**, the comparison is lexicographic: `chromium-999` sorts *above* `chromium-1223`, so a stale
   build outranks the current one at every digit-count boundary.
2. **Between the two prefixes**, the PRD gives an order (`chromium_headless_shell-*` first) but both 1223
   builds exist here, and they are different binaries (`chrome-headless-shell` vs `chrome-headless`).
3. **By mtime**, a cache touch reorders the pick without changing a build — and the pick silently changes the
   engine that measures the fit report.

**Why it matters.** §5.9:332–333 already says the explicit path is *required here, not merely tidy*. A
resolution rule that can pick a different engine between two runs undoes that, and the fit report — the gate —
is measured on whichever engine won. §5.9:333 also promises the proof records the path and `--version`;
that belongs in `fit_report.json` (see R-09).

**What would fix it.** Parse the build number as an integer, prefer `chromium_headless_shell-*` on a tie, and
pin the chosen build in `fit_report.json` so a mismatch between a report and a re-run is visible.

---

## R-14 — P2 — The reserved font name and the variable font: the safe path is the one the PRD happens to take, and it never says so

**Claim under attack.** §5.1:140–142 (the two families and their axes) and §5.5:238–240 (`font-optical-sizing:
auto`).

**Measured.** `DATA_ATTRIBUTION.md:95–96` records Source Serif 4's OFL as *"with Reserved Font Name
'Source'"* (the OFL text's own header at `fonts/source-serif-4/OFL.txt` carries no RFN clause; the declaration
lives in the name table, which is where OFL 1.1 permits it). The mockup PDF embeds
`CAAAAA+SourceSerif4Roman-Regular` and `DAAAAA+SourceSerif4Italic-Italic` — original names, unmodified
subsets — so the artefact as it stands creates **no** Modified Version and breaches nothing. The Atkinson
licence carries no RFN.

**Why it matters.** Embedding a subset in a document is not distribution of Font Software and owes no licence
text on the sheet, so §5.7 owes the fonts nothing — but the PRD's intent line ("a colophon carrying … the
licences it owes") invites a builder to print one, and §5.5's `font-optical-sizing: auto` is one refactor away
from pinning `opsz`/`wght` and shipping a **static instance**. That is a Modified Version under OFL §1/§2, and
with the reserved name "Source" it may not be distributed under that name. Nothing in the PRD forbids it.

**What would fix it.** One negative constraint: *do not instance, subset for redistribution, or rename the
bundled faces; embed only the renderer's unmodified subsets* — and one sentence saying the OFL owes no text on
the sheet, so the decision is recorded rather than left to the builder.

---

## R-15 — P2 — "100% pass" is achievable with the print gate skipped

**Claim under attack.** §5.11:358–359 — *"Chromium-backed cases are marked and skipped only when no cached
browser exists; the parity and geometry cases run without a browser"* — and §8:430 — *"Renderer contract suite
| 100% pass, inline decks only"*.

**Measured.** Of the fourteen cases, 3, 4, 5, 7, 10 and 13 are browser-backed (page size and count, both fit
cases, the dark preview, the font gate, the DOM parity assertion), and 14 needs a browser for the A4 cell. On
a runner with no Playwright cache — the CI runner v1.0.0 will add — those skip, and the suite reports 100%
pass with the PDF, the fit gate and the font gate all unexercised. The only non-browser evidence left is the
pure `back_cell()` function and the report shape.

**Why it matters.** The gate that matters is the one that needs the browser. "Skipped, not failed" is the same
shape as the v0.2.0 20-word gate: green while the product is unproven. CI is v1.0.0's work, but the skip
decision is v0.4.0's.

**What would fix it.** Make the browser-backed cases **fail** (not skip) unless an env var opts out, and have
the skip report name what was skipped. On this machine nothing skips; the risk is the run everyone else gets.

---

## Positive verifications (not findings)

1. **The mirroring rule survives every grid, both page sizes, and odd card counts.** The index map at
   §5.4:194–198 is a pure function of `(r, c, columns)` and mirrors only the cell, and a long-edge flip is a
   left-right reflection on Letter and A4 alike (both are portrait; the long edge is the vertical one). Odd
   counts work because fill is row-major and the back cell of any occupied front cell is occupied by its own
   card: 5 cards at `cards_per_page 4` on 2x2 leaves card 5 at front `(0,0)` and puts it at back `(0,1)`; 5 on
   2x3 leaves it at front `(2,0)` and back `(2,1)`. A short last sheet and a partially-filled row both map
   correctly. I found no grid or count on which the rule breaks.
2. **The mockup demonstrates the rule rather than asserting it.** The committed PDF's extracted text on page
   2 reads `river` (left) then `plant` (right) in the top row and the long `friend` definition (left) then
   `garden` (right) in the bottom row — the mirror of the front page's `plant, river / garden, friend`. The PNG
   agrees. Text is upright, not glyph-mirrored, and the colophon and cut lines are identical on both pages.
3. **The 201px overflow reproduces exactly** — 201 by the PRD's formula on the top-aligned cell, 200.8 by the
   last child's rect, in build 1223 at print media, with the same clip point in the PDF (the text stops
   mid-word at `…or the ordi-` and the example sentence is absent entirely). The mockup's own numbers
   (`816x1056` sheets, `4.25x5.28in` cells) all verify.
4. **The fit gate can fail and can pass.** The long card fails at 201px; the mockup's other three cards have
   150.1 and 163.6px of headroom in a 472px content box, so a normal k-2 definition at `extra-large` has ~30%
   left. The gate is achievable and falsifiable at the largest type scale, which was the question worth
   answering.
5. **Page geometry is exact.** Two pages, `/MediaBox [0 0 612 792]` on each, no scaling, `margin: 0`,
   `prefer_css_page_size`. The A4 arithmetic in case 14 checks out: (297 − 11.176) / 2 = 142.91mm.
6. **The colophon clears a printer's bottom margin.** The 6pt line's lower edge sits 0.32in above the page edge
   with the band rule at 0.44in — the §5.3:174–178 claim is right, and it is the one colophon dimension the
   mockup got demonstrably correct.
7. **The measured claims in §5.1 hold.** `hyper_ledger.py show` reports 11 nodes and `impact` on the four new
   files returns `nodes: []`, `blast_radius: []`, all four `unmapped` — the PRD's measurement is honest.
   `DATA_ATTRIBUTION.md` carries both families, their digests, URLs, fetch date and the Source RFN.
8. **The explicit Chromium path is real and necessary.** The cached build is 1223 and two binaries exist; a
   default `launch()` is the failure §2:77–79 describes.
9. **The dark refusal is the one refusal with an exact, testable string** (§5.5:220). It is the model the other
   refusals should follow.

---

## What I would block on

**Block: R-02.** The colophon is the release's P0 obligation, and as designed it cannot print the credit set
the PRD itself mandates for any deck that uses the OEWN or Tatoeba fallback — the left side is what breaks, and
no test covers it. The mockup is not misleading about this; it simply draws the only case that fits.

**Resolve in the same pass, not after:** R-03 (one sentence, but it decides whether a refusal writes a file),
R-04 and R-05 (both change the colophon's content and share R-02's width budget — settling them separately
would mean measuring it twice), R-06 (it decides how the HTML is written and therefore where the fit gate
runs), R-07 (one clause of schema prose; deferring it leaves the contract of record wrong), and R-01 (two
face-qualified checks and a width probe; US-008 is P0 and the current mechanism is half a gate).

**Do not block on:** R-08–R-15. They are real but each is a sentence or a test in the slice SPEC.

---

## Reproduction

All measurements ran in the project venv against the cached browser; nothing was written outside `/tmp`.

```text
EXE=~/Library/Caches/ms-playwright/chromium_headless_shell-1223/chrome-headless-shell-mac-arm64/chrome-headless-shell

# cell overflow, both measurement passes, and the colophon under the full credit set
.venv/bin/python /tmp/vc-rt/measure2.py

# font gate: real path vs broken path vs undeclared family; glyph-width probe
.venv/bin/python /tmp/vc-rt/fontgate.py

# two renders, byte diff, timestamps only
.venv/bin/python /tmp/vc-rt/det.py

# colophon slack vs the minimum credit string, Letter and A4
.venv/bin/python /tmp/vc-rt/slack.py
.venv/bin/python /tmp/vc-rt/a4.py

# PDF structure and text
pdfinfo docs/handoff/v0.4.0/mockup/sheet-k2-letter-2x2.pdf
pdftotext -layout docs/handoff/v0.4.0/mockup/sheet-k2-letter-2x2.pdf -

# ledger claims in §5.1
python3 .agents/scripts/hyper_ledger.py show
python3 .agents/scripts/hyper_ledger.py impact --files \
  plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py,\
plugins/vocabcard/skills/vocab-core/templates/card_sheet.html,\
plugins/vocabcard/skills/vocab-core/templates/styles.css,tests/test_render_duplex.py
```

## Limits of this pass

- **No product code exists**, so this is the contract and the mockup, not the renderer. Every renderer finding
  is a prediction about a document, not a failure observed in product code.
- **The colophon measurement uses my wording** for the conditional credits, not the PRD's (the PRD names the
  credit sources at §5.7:299–302 but not the string). I measured the *shortest* text that names all three, 82
  characters, and it exceeds the slack by 54px; a longer wording is worse.
- **All browser measurements are build 1223 on macOS arm64.** Chromium's layout for `hyphens: auto` and
  `font-optical-sizing: auto` is part of the measurement: hyphenation is visibly active in the mockup PDF
  (`compa-ny`, `inter-ests`, `ordi-`) and a platform without hyphenation dictionaries would measure different
  overflow. That is R-09's point, and it is also the limit of every number in this report.
- **The physical print is not mine to run.** Nothing here speaks to scissor tolerance, printer skew or edge
  clipping; that is TJ's k-2 Letter 2x2 sheet at 100%, as the PRD says.
- **I did not measure `reuse lint`.** §5.1:144–145's 371/371 claim was taken as stated; the licence files and
  `REUSE.toml` annotations it depends on are present and annotated `OFL-1.1`.
- The 201px figure, the mockup's cell sizes, the PDF page count and size, and the ledger numbers are all
  verified. The colophon defect is measured in a mockup whose credit string I supplied, and I have said so.
