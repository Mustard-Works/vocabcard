---
name: vocab-render
description: The print step — run `render_duplex.py` once, report the sheet count, the page size and the print instructions for the duplex PDF, and classify any exit 1 by two facts only, whether `fit_report.json` exists and the stderr line it printed, routing a fit failure to `vocab-draft`, a print block to `vocab-restyle`, and a missing browser or font to the operator. Carries the `dark` refusal at exit 2 with the HTML it leaves, and the `--preview N` path that informs and never gates.
---

# vocab-render — one invocation, two facts, five next steps

This is step 5 of the chain and the only step whose product leaves the machine. It runs
`render_duplex.py` once, reports what the renderer says, and hands the deck either to the person's
printer or to the skill that owns the refusal. It writes nothing itself.

The scripts, their exact exit codes, the paths and the nine-row card mapping are in
`../vocab-core/SKILL.md` §1, §3 and §5. That reference carries the five `render_duplex.py` exit-1
lines **verbatim**, read from the script's source at build time (`../vocab-core/SKILL.md` §4), so the
classification below is transcription rather than guesswork. This file cites it and does not restate
its tables. Every command runs under `python3` with the project's environment — on this host
`.venv/bin/python`, which is where Playwright lives.

**Success is not a successor skill.** A clean run hands the PDF to the person to print. A refusal is
not a successor either: it is a return to `vocab-draft`, `vocab-restyle` or the operator, and §8 says
which artefact travels with it.

---

## 1. One invocation, and what it leaves behind

```text
render_duplex.py <deck> --out build/
```

- **`--out` is required; the deck is positional.** Those two plus the optional `--preview N` and
  `--chromium PATH` are the whole CLI (`plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py:1060–1078`).
  There is no geometry flag, no type-size flag and no theme flag: the deck's `print` block is the
  single source of truth for page size, grid, type scale and theme (the module's own docstring,
  `:7–11`). **Never invent a flag** to get past a refusal.
- **`--chromium` is the operator's path only.** Pass it only when the operator gave the exact
  executable. The renderer otherwise resolves Playwright's cache itself (highest build wins,
  `:580–620`) and never downloads a browser.
- **`--preview N` is a diagnostic run, not a print run** (§5). Use it where §5 or `vocab-restyle`
  says to; it is not a way to make a failed print succeed.

**What each outcome writes**, measured on this host (transcripts in §7):

| The run | `<deck>.html` | `<deck>.pdf` | `fit_report.json` |
|---|---|---|---|
| exit 0 — printed | written (`:1106`) | written by the print | written before the verdict (`:997`) |
| exit 1 — `pass: false` (fit) | written | written | **written**, carrying `pass: false` |
| exit 1 — a `Refusal` before the print (`require_cards`, `read_layout`, `require_approved`, the loader) | — | — | — |
| exit 1 — no Chromium, or a face did not load | written | — | — |
| exit 2 — the `dark` refusal | written | — | — |

The HTML is written immediately before the print work (`:1103–1106`), so it survives every refusal
that comes after it and is viewable; the PDF and the report exist only once the print has run. On a
fit failure the report is written **before** the exit code is chosen, so the failing sheet can be
looked at (`:25–26`). Nothing the renderer writes is the deck: it never edits, renames or re-seals
one.

**A refusal writes nothing at all when it comes first.** `require_cards`, `read_layout` and
`require_approved` all run before the output directory is created (`:1084–1103`; `mkdir` is `:1104`),
so a print-block error leaves not even an output directory — measured: the `--out` path did not
exist after the run (§7.3).

## 2. Exit 0 — the sheets, the page size, the print instructions

A clean run prints one summary line to stdout and exits 0. Report every field it carries, then read
the report for the rest:

```text
$ render_duplex.py walk/walk.yaml --out build/
render_duplex.py: wrote walk.pdf, walk.html, fit_report.json; pass=true max_overflow_px=0 colophon_overflow_px=0 colophon_clearance_in=0.3255
                                                                                                    rc=0
```

From `fit_report.json` on the same run:

```text
pass true · sheets 1 · pages 2 · page_size letter · grid 2x2 · cards_per_page 4
type_scale extra-large · theme color · max_overflow_px 0 · colophon_overflow_px 0
cards: n=1 overflow_px=0 · n=2 overflow_px=0 · n=3 overflow_px=0
browser chromium_headless_shell-1223 · build 1223 · Google Chrome for Testing 148.0.7778.96
fonts atkinson-bold, atkinson-regular, source-serif-italic, source-serif-roman (sha256 each)
PDF: 2 pages, MediaBox 0 0 612 792 (letter)
```

**What the run wrote, named plainly:** `<deck>.pdf`, `<deck>.html` and `fit_report.json`, all in the
output directory. The PDF is the product; the HTML is the self-contained sheet the print was measured
from; the report is the gate's record and carries no timestamp, so two runs of the same deck produce
the same report (`:880`).

**The numbers to say out loud:**

- **Sheet count and pages.** A sheet is exactly two pages — fronts on one, backs mirrored
  cell-for-cell on the other (`:204–206`), so `pages = sheets × 2` and is even by construction. Name
  both; "one sheet, two pages" is what the person loads into the printer. The walk's three cards at
  `cards_per_page: 4` are 1 sheet, 2 pages.
- **Page size** — `print.page_size` from the deck: `letter` or `a4`. Give it as the deck gives it.
- **Print instructions**, in this order, because the sheet assumes all four:
  1. **Double-sided.** The backs are a separate page in the PDF, so a single-sided print yields
     blank backs.
  2. **Flip on the long edge.** The backs are mirrored for a long-edge turn; the short edge prints
     them upside down.
  3. **100% / actual size.** Never "fit to page", "shrink to fit" or "scale to margins" — the page is
     already the deck's exact geometry, and scaling changes where the cut lines fall.
  4. **Cut on the dashed lines.** The dashed strokes are the cut lines
     (`plugins/vocabcard/skills/vocab-core/templates/styles.css:164–166`); the colophon band at the foot
     of the sheet is page furniture and is **not** cut (`styles.css:16`).
- **`pass`, the overflow and the clearance.** On exit 0 say `pass: true`, `max_overflow_px: 0` and the
  clearance against its floor (`colophon_clearance_in` ≥ `colophon_clearance_floor_in`, 0.3255 vs
  0.2 on the walk). The exit code is the verdict; these numbers are why it is one.

**Report, don't inspect.** The renderer measured the sheet; the skill does not re-measure, does not
"look right" the PDF, and does not promise anything the report does not say. A run that exits 0 is
printable as it stands, including a week with empty slots — the page fill is a `lint.py` warning
review presents at G4 (`../vocab-review/SKILL.md` §6), not a render failure.

## 3. Exit 1 — classify by two facts, and only those two

On exit 1, do exactly this, in this order:

1. **Does `fit_report.json` exist in the output directory?**
   - **Yes** → row 5 of the table. Read the report (it exists, so reading it is allowed) and take
     `pass`, `max_overflow_px`, and every card with `overflow_px > 0`.
   - **No** → go to step 2. **Do not** read a report that is not there, and do not report one as
     empty or as clean.
2. **Quote the stderr line verbatim** and match it against rows 1–4 and the earlier refusals in §3.2.
   The artefact on this path is the line, exactly as printed; the renderer writes one line per
   refusal, prefixed with its program name (`:1136–1143`).

These two facts are all the classifier has, and they are enough: the report's existence separates
"the sheet does not fit" from "the run never got to measure it", and the line names which of the
earlier refusals it was.

### 3.1 The five rows

Routes are mission §5.7's, unchanged.

| # | Cause | Raised at | The line on stderr, as `vocab-core` §4 quotes it | Artefact that decides | Re-enters |
|---|---|---|---|---|---|
| 1 | A card whose `approval_hash` is null | `require_approved`, `scripts/render_duplex.py:258–261` | `render_duplex.py: card N is not approved (approval_hash is null); use --preview N to render it` | no report; the line names `card N` | **`vocab-draft`** — the seal is draft's, and the line names the card |
| 2 | The print block cannot be laid out | `read_layout`, `scripts/render_duplex.py:280–283` | `render_duplex.py: print.cards_per_page N exceeds the CxR grid capacity of CAP` | no report; the line names both numbers | **`vocab-restyle`** — the print block is restyle's to write |
| 3 | No Chromium | `resolve_browser`, `scripts/render_duplex.py:613–616` | `render_duplex.py: no Chromium build under CACHE; pass --chromium <path> or set $PLAYWRIGHT_CHROMIUM (this renderer never downloads one)` | no report; `<deck>.html` exists | **the operator** — the machine's browser cache, not the deck |
| 4 | A face did not load | `check_fonts`, `scripts/render_duplex.py:720–722` | `render_duplex.py: font face "FAMILY" WEIGHT STYLE did not load (status: STATE); src SRC` | no report; `<deck>.html` exists | **the operator** — the bundled fonts, named by `SRC` |
| 5 | `pass: false` | `run_print`, `scripts/render_duplex.py:1011` | **no stderr line of its own.** The summary on stdout is `pass=false max_overflow_px=…` | **`fit_report.json` exists** and carries `pass: false` | **`vocab-draft`**, with the report's `n` and `overflow_px` per failing card |

**Row 5 is classified by the artefact, not the line** — measured, an overflow failure prints
**nothing** to stderr (§7.2). The one stderr line the renderer can print beside a report is the
colophon clearance floor (`scripts/render_duplex.py:1006–1010`), and it is context for a run that
already failed, never the classifier: read the report either way. A colophon that overflows
(`colophon_overflow_px > 0`) or clears by less than the floor fails the same way, with a report and
possibly no line at all — so name which of the three the report actually shows (`max_overflow_px`,
`colophon_overflow_px`, `colophon_clearance_in`) instead of calling every `pass: false` an overflow.

**What travels to `vocab-draft` on row 5.** The report exists and is the artefact: give the failing
cards as `card N — overflow_px P`, plus `max_overflow_px`, `cards_per_page`, `grid` and `type_scale`.
Draft's remedy is to shorten the card's own text in a G3 round — **never** a smaller type scale, a
trimmed deck or a different grid (§6).

**Row 2 is one shape of a print-block refusal, not all of them.** `read_layout` refuses in six
places — no `print` block (`:268`), a `page_size` that is not `letter`/`a4` (`:271`), a non-integer
`cards_per_page` (`:275`), a `cards_per_page` below 1 (`:277`), the grid-capacity line above
(`:280–283`), and a grid that is not 2×N (`:197`, `:200`) — and every one of them is the print
block's, so every one routes to `vocab-restyle`. Quote whichever was printed; do not reshape it into
the grid-capacity line.

**Row 4 is one shape of a font refusal.** `check_fonts` also refuses a declared family that measures
exactly like its fallback (`:726–729`), which means the family was never declared by the bundle. Same
route: the operator, with the line verbatim.

### 3.2 The refusals that come before the five

`require_cards` runs first of all (`:1085`), before `read_layout` and long before `require_approved`
(`:1086–1089`). Its two lines are:

| Cause | Raised at | The line on stderr | Re-enters |
|---|---|---|---|
| The deck has no cards | `require_cards`, `scripts/render_duplex.py:245` | `render_duplex.py: deck has no cards` | **`vocab-fetch`** — the `cards` array is fetch's to fill |
| A card's `example_sentence` is empty | `require_cards`, `scripts/render_duplex.py:250` | `render_duplex.py: card N has an empty example_sentence` | **`vocab-draft`** — an empty example is the placeholder draft fills |

**This is the measured reason an unsealed placeholder deck never reaches row 1.** The mission's
`verified` line and R-15 record it, and this build re-measured it on the walk's placeholder deck
(§7.5): `render_duplex.py` exits 1 at `require_cards` with `card 3 has an empty example_sentence`, one
check before `require_approved`. Row 1's approval line belongs to a deck **whose text is complete but
unsealed** — both lines are true, each of its own deck, and neither generalises. A report that says
"unsealed decks hit the approval line" is wrong about the placeholders, and this is why the order is
stated here rather than left to the reader.

The loader is the other refusal before all of them: a deck that cannot be read exits 1 through
`load_deck` with the validator's own line, e.g. `render_duplex.py: cannot read deck
/nonexistent/deck.yaml: No such file or directory` (`:231–238`, measured §7.7). It matches none of
the five; it goes to the operator as §3.3 says.

### 3.3 A line that matches nothing

**Report it verbatim and send it to the operator.** Do not guess a skill from the words of a line
this skill did not transcribe, and do not re-word it into a shape it does not have. The quote is the
artefact; the operator decides whether the cause is the machine, the installation or a deck no skill
can read.

## 4. Exit 2 — the `dark` refusal, and the usage error that is not one

Exit 2 has two causes, and only one of them is the deck's theme.

**The `dark` deck.** One line, the whole refusal, and `<deck>.html` written before it
(`:1108–1109`):

```text
$ render_duplex.py walk/dark.yaml --out build-dark/
render_duplex.py: deck theme "dark" is screen-only; print themes are color and mono; use --preview <n> for a dark card   rc=2
```

Repeat that line as printed. Then state the two facts it leaves: **`<deck>.html` was written before
the refusal and is viewable** — measured, `build-dark/` holds `dark.html` and nothing else — and
**`--preview N` is the one path that renders a dark card** (§5). A `dark` deck **does not print**:
never substitute `color` or `mono` for it and never re-run to see whether it works. Which print theme
a deck should carry is a restyle decision, and it belongs to `vocab-restyle` with the person, not to
this run.

**An exit-2 usage error is not a dark refusal.** Without the renderer's own theme line, exit 2 is
argparse refusing the invocation — a missing argument, a malformed flag:

```text
$ render_duplex.py
usage: render_duplex.py [-h] --out OUT [--preview N] [--chromium PATH] deck
render_duplex.py: error: the following arguments are required: deck, --out   rc=2
```

Quote it and treat it as an invocation fault: check the command against §1, and re-run only with the
documented shape. Never retry with a guessed flag, and never report a usage error as a dark deck —
the negative space says so, and the two lines are visibly different.

**The order matters on this path too.** `require_cards`, `read_layout` and `require_approved` all run
before the theme is checked (`:1084–1109`), so an unsealed `dark` deck exits **1** at row 1, not 2;
exit 2 belongs only to a deck that got that far. Classify by the line, never by `theme: dark` in the
deck.

## 5. `--preview N` informs and never gates

`--preview N` renders one card at its print cell into `preview-card-<n>.png`, prints that card's
report entry to stdout, and **exits 0 even when the card overflows** — by design (`:1014–1058`).
Measured on the over-long card (§7.4):

```text
$ render_duplex.py walk/fit.yaml --out build-preview/ --preview 2
{"back_col": 0, "back_row": 0, "col": 1, "definition_chars": 451, "example_chars": 28, "n": 2, "overflow_px": 130, "row": 0, "sheet": 1, "split_violations": []}
render_duplex.py: wrote preview-card-2.png; overflow_px=130 (a preview is the diagnostic path, not the gate)   rc=0
```

- **It is the only way to see a `dark` card** — measured, `--preview 1` on the dark deck exits 0 and
  leaves `dark.html` and `preview-card-1.png` (§7.4b).
- **It does not gate, and its exit 0 is not a pass.** The gate is the print run's `pass` in
  `fit_report.json` (§3). A preview that fits says one card fits its cell; it says nothing about the
  sheet, and a preview that overflows tells you what to fix, not that the deck is printable.
- **It writes a PNG, not a PDF, and no `fit_report.json`.** Never present a preview as the deck's
  proof of print.
- **It still refuses what it cannot do**: `require_cards` and `read_layout` run as usual, the
  browser and fonts are still required, and a number outside the deck's range is refused —
  `render_duplex.py: --preview N is outside the deck's card numbers MIN–MAX` (`:1091–1097`).
  `require_approved` is the one check it skips (the card has no seal yet, by definition — `:1088`).

Use it where `vocab-restyle` says to (its preview-first rule) or to show a person why a card is
over-long. Never run it in place of the print, and never count it as the gate.

## 6. What a refusal is not: never resize, never edit, never re-theme

Every one of these is a real temptation and a refusal:

- **Never suggest shrinking the type**, lowering `type_scale`, or "trying compact" to make a sheet
  fit. The renderer will not resize text — there is no such flag (`:7–11`) — and a smaller face on a
  teaching card is exactly what the owner ruled out. A fit failure is a card that is too long for its
  cell, and the route is `vocab-draft` (row 5).
- **Never edit the deck here**, and never edit the `print` block to make a print succeed. This skill
  writes nothing (§1); a print change is `vocab-restyle`'s, and it re-enters review and render
  because a new grid changes the fit and the per-week page arithmetic.
- **Never change a `dark` deck's theme to print it.** The refusal is the theme's; the decision is the
  person's, with `vocab-restyle`, and `--preview` is the only way to see the card meanwhile.
- **Never point `--chromium` at a path you found yourself.** The cache line names the cache it
  searched; the remedy is the operator's (`--chromium <a path they give>` or `$PLAYWRIGHT_CHROMIUM`),
  and the renderer never downloads one.
- **Never re-run a refusal with an edited invocation to see what happens.** A line matching none of
  the tables is §3.3's, not an invitation to improvise.

**The text-budget rule gates before this skill, and the fit gate is still the physical gate.** A card
over its band's budget never arrives here: `vocab-draft` ran `lint.py --allow-draft` before the
sign-off and `vocab-review` runs `lint.py --strict` at G4, so a deck that reaches the renderer has
already passed the five text rules at its measured layout (`../vocab-core/SKILL.md` §7). What this
skill measures is the other question — whether the pair physically fits the cell — and the cell
decides there, not a number in prose: the renderer refuses a layout the capacity table never measured
(`budget_unmeasured` is an error to the linter too) and reports the rule and its budget in the fit
report's `split` block beside the overflow numbers.

## 7. The walk, pasted

Every line below was printed by the command above it, on this host, against
`plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py` at `9c2356c`. The deck is the chain's
own three-card `k-2` walk deck (`apple`, `river`, `beaver` — mission §5.10 check 6). Transcripts are
also kept under the slice's proof data.

### 7.1 A clean print — exit 0

```text
$ render_duplex.py walk/walk.yaml --out build/
render_duplex.py: wrote walk.pdf, walk.html, fit_report.json; pass=true max_overflow_px=0 colophon_overflow_px=0 colophon_clearance_in=0.3255   rc=0

fit_report.json: pass true · sheets 1 · pages 2 · page_size letter · grid 2x2 · cards_per_page 4
                 type_scale extra-large · theme color · max_overflow_px 0
                 cards n=1,2,3 all overflow_px 0 · colophon_clearance_in 0.3255 (floor 0.2)
                 browser build 1223 (chromium_headless_shell-1223) · four font digests recorded
PDF: 2 pages, MediaBox 0 0 612 792
→ 1 sheet, 2 pages, letter. Double-sided, flip on long edge, 100% / actual size,
  cut on the dashed lines. Hand the PDF to the person to print.
```

### 7.2 A fit failure — exit 1, report present, stderr empty

Card 2's definition lengthened from `A channel of water.` (19 chars) to 451 chars; nothing else
changed.

```text
$ render_duplex.py walk/fit.yaml --out build-fit/
render_duplex.py: wrote fit.pdf, fit.html, fit_report.json; pass=false max_overflow_px=130 colophon_overflow_px=0 colophon_clearance_in=0.3255   rc=1
stderr: (empty — 0 bytes)

fit_report.json: pass false · max_overflow_px 130 · sheets 1
                 card 2 overflow_px 130 (definition_chars 451)
                 card 1 overflow_px 0 · card 3 overflow_px 0
→ two facts: the report exists, and there is no line. Row 5: card 2 — overflow_px 130,
  routed to vocab-draft with the report. Not "try smaller type": the card is too long
  for its cell.
```

### 7.3 A print-block error — exit 1, no report, nothing written

The same deck restyled to `grid: 2x2` with `cards_per_page: 8` — the shape a restyle produces.

```text
$ render_duplex.py walk/printblock.yaml --out build-printblock/
render_duplex.py: print.cards_per_page 8 exceeds the 2x2 grid capacity of 4   rc=1
stderr only; stdout empty. The --out directory does not exist after the run.
→ two facts: no report, and the grid-capacity line. Row 2, routed to vocab-restyle.
```

### 7.4 The preview — exit 0 on an overflow, by design

The over-long deck of §7.2, previewing card 2, then the same at a length that fits:

```text
$ render_duplex.py walk/fit.yaml --out build-preview/ --preview 2
{"back_col": 0, "back_row": 0, "col": 1, "definition_chars": 451, "example_chars": 28, "n": 2, "overflow_px": 130, "row": 0, "sheet": 1, "split_violations": []}
render_duplex.py: wrote preview-card-2.png; overflow_px=130 (a preview is the diagnostic path, not the gate)   rc=0
→ the overflow is reported and the exit is 0: the preview informs, it does not gate.
  A 294-character definition on the same card measured overflow_px 0.
```

### 7.5 An unsealed placeholder deck — exit 1 at `require_cards`

```text
$ render_duplex.py walk/placeholder.yaml --out build-placeholder/
render_duplex.py: card 3 has an empty example_sentence   rc=1
→ refused at require_cards, before read_layout and one check before require_approved.
  Routed to vocab-draft, which fills the placeholder in a G3 round. The --out
  directory does not exist.
```

The same deck with its text complete but its seal absent reaches the other line:

```text
$ render_duplex.py walk/unapproved.yaml --out build-unapproved/
render_duplex.py: card 1 is not approved (approval_hash is null); use --preview 1 to render it   rc=1
→ row 1, and require_approved is where a complete-but-unsealed deck stops. Both lines
  are true, each of its own deck.
```

### 7.6 No Chromium — exit 1, HTML written

The caches pointed at an empty directory, so the resolver finds no build; no `--chromium` was passed.

```text
$ PLAYWRIGHT_BROWSERS_PATH=<empty dir> render_duplex.py walk/walk.yaml --out build-nobrowser/
render_duplex.py: no Chromium build under <empty dir>; pass --chromium <path> or set $PLAYWRIGHT_CHROMIUM (this renderer never downloads one)   rc=1
→ row 3, the operator. build-nobrowser/ holds walk.html: the sheet was written before
  the browser was resolved (":1106", ":1111").
```

### 7.7 The dark deck, and the usage error

```text
$ render_duplex.py walk/dark.yaml --out build-dark/
render_duplex.py: deck theme "dark" is screen-only; print themes are color and mono; use --preview <n> for a dark card   rc=2
→ exit 2, the theme's own line. build-dark/ holds dark.html and nothing else: no PDF, no
  report. Offer --preview N; the theme is vocab-restyle's decision.

$ render_duplex.py walk/dark.yaml --out build-darkpreview/ --preview 1
{"back_col": 1, "back_row": 0, "col": 0, "definition_chars": 48, "example_chars": 27, "n": 1, "overflow_px": 0, "row": 0, "sheet": 1, "split_violations": []}
render_duplex.py: wrote preview-card-1.png; overflow_px=0 (a preview is the diagnostic path, not the gate)   rc=0
→ the only path that renders a dark card: exit 0, dark.html + preview-card-1.png.

$ render_duplex.py
usage: render_duplex.py [-h] --out OUT [--preview N] [--chromium PATH] deck
render_duplex.py: error: the following arguments are required: deck, --out   rc=2
→ exit 2 with no theme line: an invocation fault, not a dark refusal.

$ render_duplex.py /nonexistent/deck.yaml --out build-missing/
render_duplex.py: cannot read deck /nonexistent/deck.yaml: No such file or directory   rc=1
→ no report and a line matching none of the tables: §3.3, verbatim to the operator.
```

## 8. Handoff

Report, in every case: the deck path; the output directory; the exact command and its exit code; and
the lines or the report the verdict came from.

- **A clean print (exit 0)** — the sheets, the pages, the page size, `pass: true` and
  `max_overflow_px: 0`, the four print instructions, and that the PDF is theirs to print (§2). The
  chain ends here: the person prints.
- **A fit failure (row 5)** — `vocab-draft`, with `fit_report.json` and the failing cards as
  `n` / `overflow_px`, plus the grid and type scale they were measured at.
- **A print block (row 2, and every other `read_layout` line)** — `vocab-restyle`, with the line as
  printed; it previews first and re-enters review and render.
- **An approval line (row 1)** or **an empty example (the `require_cards` pair)** —
  `vocab-draft`, with the line, which names the card.
- **No cards** — `vocab-fetch`, with the line.
- **No Chromium, a font, or a line matching nothing** — the operator, with the line, the cache or
  `SRC` path it names, and the HTML if one was written.
- **A `dark` deck** — the person and `vocab-restyle`, with the one-line refusal and the written
  `<deck>.html`; `--preview N` is offered, not assumed.

A refusal stops the chain where it is. The deck does not go on to the printer, and this skill does
not repair it.

## 9. What this skill never does

- **Never runs a second script** — no `validate.py`, `lint.py` or `approval_hash.py` "to check first".
  Review ran the first two; render is the print (`../vocab-review/SKILL.md` §9).
- **Never reads `fit_report.json` without checking that it exists**, and never reports a report it
  did not read.
- **Never treats an exit-2 usage error as the `dark` refusal**, and never treats `theme: dark` in the
  deck as one: only the renderer's own line is the refusal.
- **Never presents `--preview` as a gate**, and never calls its exit 0 a pass.
- **Never suggests shrinking type, trimming the deck or switching theme** to make a sheet fit, and
  never edits the deck or the print block.
- **Never passes `--chromium` with a path the operator did not give**, and never downloads a browser.
- **Never re-implements the renderer's checks** — no schema read, no geometry arithmetic, no
  re-measure of the sheet. The script is the verdict; this skill is the reporter and the router.
- **Never routes a refusal to "the user is told."** Every refusal names a skill or the operator, and
  the artefact that travels with it.
