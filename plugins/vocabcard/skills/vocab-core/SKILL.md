---
name: vocab-core
description: The shared reference the VocabCard chain cites — the six scripts and their exact exit codes, the paths, how the index is built, the nine-row card mapping and what the product refuses. It is not a step; nothing invokes it and it names no successor.
---

# vocab-core — the one lookup table the chain cites

**This is not a step in the chain, and it names no successor.** No skill runs this file and no human
invokes it to advance a deck. The six step skills — `vocab-new`, `vocab-fetch`, `vocab-draft`,
`vocab-review`, `vocab-render`, `vocab-restyle` — each point here for the scripts, the exit codes, the
paths, the mapping and the refusals, and cite it rather than restating it. A fact that is wrong here is
wrong in six places, which is why the values below are transcribed from the scripts and re-checked
against their `--help` at audit.

All paths below are relative to the plugin root, `plugins/vocabcard/skills/vocab-core/`, unless a
project-relative path is given. Every script runs under `python3` with the project's `uv` environment
(`uv run python …`); nothing here installs a package.

---

## 1. The scripts

Six scripts, six invocation shapes, and the exit codes each one actually returns. A skill that cites a
script cites the row below; a flag not in the row is not part of the chain's call.

| Script | Invocation | Exit codes |
|---|---|---|
| `scripts/fetch_word.py` | `--word W --db PATH [--edition simple\|full\|any] [--limit N]` | **0** read, including `found: false`; **1** four failure classes (a fetch refusal, an `sqlite3` error, an `OSError`, a bad index) with one stderr line; **2** usage |
| `scripts/disambiguate.py` | `--fetch PATH\|- --grade-band B [--strict-edition] [--allow-flagged I]…` | **0** ranked; **1** a refusal (validity or content) or an input failure; **2** misuse (`--allow-flagged` out of range or not content-flagged) |
| `scripts/validate.py` | `DECK [--schema PATH]` | **0** valid; **1** schema or invariant errors; **2** usage |
| `scripts/lint.py` | `DECK [--allow-draft] [--strict]` | **0** clean, or warnings without `--strict`; **1** errors; **3** warnings only under `--strict`; **2** usage |
| `scripts/approval_hash.py` | `DECK [--write] [--re-approve]` | **0** sealed or matched; **1** a mismatch without `--re-approve`, or a malformed card; **2** usage, including `--re-approve` without `--write` |
| `scripts/render_duplex.py` | `DECK --out DIR [--preview N] [--chromium PATH]` | **0** printed and `pass`; **1** five causes (§4); **2** usage, including the `dark` print refusal |

Two flags exist on `fetch_word.py` and are deliberately not in the chain's call: `--index-digest` (adds
`index.sha256` to the document; used by the real-data proof) and, on `index_kaikki.py`, everything in
§3. A skill that needs a flag not listed here is describing a run outside the chain and says so.

The three facts a skill may rely on that are not exit codes:

- `fetch_word.py` opens the index read-only (`mode=ro`), so a mistyped `--db` fails with exit 1 and
  creates no file.
- `disambiguate.py --allow-flagged` is **repeatable** — one flag per candidate index, never a list.
- `validate.py` takes the sibling `schemas/deck.schema.json` by default; `--schema` overrides it and is
  the only way to validate against another file.

## 2. The paths

| Path | What it is |
|---|---|
| `schemas/deck.schema.json` | The frozen deck schema, `$id: urn:vocabcard:deck-schema:0.1.0`. The only shape a deck may take; `validate.py`'s default schema |
| `fonts/atkinson-hyperlegible/` | Face one, four faces: `AtkinsonHyperlegible-{Regular,Bold,Italic,BoldItalic}.ttf`, with `OFL.txt` |
| `fonts/source-serif-4/` | Face two, two faces: `SourceSerif4-VF.ttf` (roman) and `SourceSerif4-Italic-VF.ttf`, with `OFL.txt` |
| `data/content_flags.txt` | The content floor, list id `vocabcard.content-flags/v1`; `disambiguate.py` reads it to mark a candidate `content_flagged` |
| `data/capacity.json` | Per band: `grid`, `type_scale`, `definition_pt`, `example_pt`, the four face digests and the browser build the measurements were taken in. Read by `vocab-new` for its defaults; **not** read by the renderer, which takes layout from the deck |
| `templates/card_sheet.html` | The sheet document `render_duplex.py` fills |
| `templates/styles.css` | The sheet stylesheet, with the type-scale and theme classes |
| `.cache/index.sqlite` | The built lexical index at the project root. Read-only to every skill; see §3 |

`capacity.json` carries `definition_capacity_chars` and `example_capacity_chars` per band. They are a
secondary measurement — each field rendered alone with the other absent — and its own `isolated_maxima`
key says they are **not a budget** and are never added. Do not read them as one. Each row also carries
`pairs` measured at every integer definition length from 1 to the band's isolated definition maximum,
and `exact_min_paired_total` — the exact minimum of `definition_chars + example_chars` over that whole
curve. That minimum is the evidence the shared budget in `lint.py` was chosen above (369 / 281 / 309 /
309 / 293 / 278, §7); the row is evidence and the constants are a stated choice, so a re-measurement
that changes a row changes what we can say, never the gate, and `lint.py` never reads this file at run
time.

## 3. The index

`scripts/index_kaikki.py` builds the index and is the only thing that may. Nothing in the chain runs it:
not `vocab-new`, not `vocab-fetch`, not any skill. `vocab-fetch` refuses to start without an index,
names the path it looked for, and points at this section.

- `--download {kaikki,oewn,tatoeba}` fetches one recorded source archive into `--download-to`
  (default `.cache/downloads`) and builds nothing; `--force` replaces an existing destination.
- `--input` takes a Wiktextract JSONL dump, with compression sniffed; `--edition simple|full` and
  `--dump-date YYYY-MM-DD` label it. `--out` names the database to publish — the chain's path is
  `.cache/index.sqlite` at the project root.
- `--words` keeps only senses whose key is listed; `--tatoeba` and `--oewn` add supplement examples and
  each requires its own version label (`--tatoeba-version`, `--oewn-version`); `--exclude-words` drops a
  supplement sentence carrying a denylisted token.

The index build bounds supplement examples to 4–15 words from its own metadata (`--min-example-words` /
`--max-example-words`; the staged index records `max_example_words: 15`), while Wiktionary dump examples
are unbounded (maximum 113 tokens in the staged index), so any future length budget must name which
source it governs.

The ranker's example window is a separate, settled thing and is not a filter: `disambiguate.py` scores
with `EXAMPLE_TOKENS = (4, 18)` (`scripts/disambiguate.py:51`), so an example inside that window that
contains the headword earns its only score component, and a card whose example falls outside it still
ranks and still prints if it fits.

## 4. The five `render_duplex.py` exit-1 causes

`main` turns every `Refusal` into one stderr line — `render_duplex.py: {message}` — and returns the
refusal's exit code (`scripts/render_duplex.py:1141–1143`). Four of the five causes raise a `Refusal`;
the fifth is a fit failure returned straight from `run_print`.

| # | Cause | Raised at | The line on stderr |
|---|---|---|---|
| 1 | A card whose `approval_hash` is null | `require_approved`, `scripts/render_duplex.py:258–261` | `render_duplex.py: card N is not approved (approval_hash is null); use --preview N to render it` |
| 2 | The print block cannot be laid out | `read_layout`, `scripts/render_duplex.py:280–283` | `render_duplex.py: print.cards_per_page N exceeds the CxR grid capacity of CAP` |
| 3 | No Chromium | `resolve_browser`, `scripts/render_duplex.py:613–616` | `render_duplex.py: no Chromium build under CACHE; pass --chromium <path> or set $PLAYWRIGHT_CHROMIUM (this renderer never downloads one)` |
| 4 | A face did not load | `check_fonts`, `scripts/render_duplex.py:720–722` | `render_duplex.py: font face "FAMILY" WEIGHT STYLE did not load (status: STATE); src SRC` |
| 5 | `pass: false` | `run_print`, `scripts/render_duplex.py:1011` | **no stderr line of its own.** `fit_report.json` exists and carries `pass: false`; the summary is on stdout |

Two things the classification must not get wrong:

- `read_layout` can refuse in six places — no `print` block (`:268`), a `page_size` that is not
  `letter`/`a4` (`:271`), a non-integer `cards_per_page` (`:275`), a `cards_per_page` below 1 (`:277`),
  the grid-capacity line above (`:280`), and a grid that is not 2×N (`:197`, `:200`). Row 2 quotes the
  grid/`cards_per_page` disagreement because that is the one a restyle produces; a line matching none of
  the six is reported verbatim.
- `check_fonts` has a second refusal, for a declared family measuring exactly like its fallback
  (`:726–729`), and `require_cards` refuses an empty `example_sentence` (`:250`) before `read_layout`
  runs. All of them surface through the same `main`.

A fit failure is classified by the artefact, not the line: read `fit_report.json` **only when the file
exists**, and take `n` and `overflow_px` from it. The one stderr line the renderer can print beside it
is the colophon clearance floor (`scripts/render_duplex.py:1006–1010`); an overflow failure prints
nothing to stderr at all.

`--preview N` exits 0 on an overflow by design and never gates. It is also the only way to see a `dark`
card, because a `dark` print refuses at exit **2** — not 1 — after `<deck>.html` has already been
written (`scripts/render_duplex.py:1105–1106`, `:1109`).

## 5. The nine-row card mapping

What `vocab-fetch` copies, field for field, from the fetch document's candidate. This table is the only
copy rule in the chain: a second wording is a second fact.

| Deck field | Fetch candidate field |
|---|---|
| `definition` | `definition.text` |
| `part_of_speech` | `pos` |
| `example_sentence` | `example.text`, or `""` for the placeholder |
| `provenance.definition_source` | `definition.source` |
| `provenance.definition_dump_date` | `definition.dump_date` |
| `provenance.definition_url` | `definition.url` |
| `provenance.definition_license` | `definition.license` |
| `provenance.example_source` | `example.source`, or `agent_draft` for the placeholder |
| `provenance.example_id` | `example.id`, or `null` for the placeholder |
| `provenance.example_license` | `example.license`, or the deck's `source_policy.license` for the placeholder |
| `provenance.modified` / `.modifications` | pinned to `false` / `""` |

The three fields no candidate supplies:

- `n` and `week` are positional — `n` is 1…N in `words.txt` order and `week` is
  `floor((i-1) / cards_per_page) + 1`, so one week is one sheet. Because both are positional, removing a
  word later renumbers the deck without touching the seal.
- `approval_hash` is written by `approval_hash.py` and never by a skill.

The placeholder's three substituted values are the ones spelled `or …` above: `example_source:
agent_draft`, `example_id: null`, and `example_license` = the deck's `source_policy.license`. A
placeholder is legal only when `source_policy.allow_agent_draft_examples` is `true`; otherwise the word
is dropped at the fetch gate.

## 6. What the product refuses

Each is a refusal with a named next step, not an error to route around. The next step is in the step
skill that owns the artefact.

- **It will not shorten a definition by shrinking type.** The renderer measures and reports
  `overflow_px`; it does not restyle the text to fit. Next step: `vocab-draft`, with the fit report.
- **It will not print a `dark` deck.** The theme is screen-only and the renderer refuses at exit 2.
  Next step: `vocab-restyle` to change the theme, or `--preview N` to see the card on screen;
  `<deck>.html` exists either way.
- **It will not invent a sense the ranker refused.** A validity refusal has no override and the word is
  dropped. Next step: drop it and say so at the fetch gate.
- **It will not write a definition from scratch.** One agent-authored **example** per card is the
  version's single exception, marked `agent_draft` and signed off by the human; definitions, senses,
  licences and layout values are never authored.
- **It will not seal a deck `validate.py` refuses.** A seal is permitted only by a validate run that
  **ran and exited 0**. Next step: `vocab-draft` fixes the card and re-runs the validator.
- **It will not re-seal without a human sign-off on the new text.** `--write --re-approve` runs only
  after the human has seen the changed card. Next step: show the card, then re-seal.
- **It will not bypass `lint.py`.** Next step: `vocab-review`; a warning is a decision for the human,
  and exit 3 is a normal end state rather than a pass.
- **It will not build the index for the user.** Next step: the operator builds or points at
  `.cache/index.sqlite` (§3).

## 7. The text-budget rule, and the one remaining seam

**The text budget is `lint.py`'s, and it gates before the seal.** `lint.py` carries five per-card
rules, each one error that names it: at most two sentences in the definition (`definition_sentences`);
at least one character that is not whitespace (`definition_floor`); at least four whitespace words in
the definition (`definition_min_words`, the owner's minimum, chosen 2027-01-01); at least four
whitespace words in the example (`example_floor`); and `len(definition) + len(example_sentence)` within
the band's `B` (`shared_budget`). Two deck-level checks sit beside them: **`budget_unmeasured`** is an
**error** on a `(print.grid, print.type_scale)` pair the capacity table never measured — the deck is
ungated, not cheap — and **`budget_page_unmeasured`** is a **warning** on any page other than the
measured Letter. The constants are `BUDGET_CHARS` in that script, keyed by the physical pair and never
by `grade_band`; `data/capacity.json` is their evidence, not their source at run time.

A failing card is **refused, not adjusted**: the routes, in cost order, are a different word, another
gloss of the same sense, or the human's own edit — never smaller type and never truncation. The order
that makes the rule a gate rather than a post-mortem is fixed: `vocab-draft` runs
`lint.py --allow-draft` **before** each sign-off, the seal follows the validator's exit 0, and
`vocab-review` runs `lint.py --strict` at G4, where a rule line on a sealed deck is a defect. Exit
codes are 0 clean, 1 any error, 2 usage and 3 warnings under `--strict`.

**The seal does not validate the deck.** `approval_hash.py` stamps a card without checking the schema,
and it will stamp an empty `example_sentence` and exit 0. What stands between a placeholder and paper is
the chain's gate — `validate.py` must have run and exited 0 — and that gate is prose. `validate.py`
refuses a placeholder at exit 1 and the renderer refuses an unsealed deck at exit 1, but the seal itself
does not. The structural fix, `approval_hash.py` calling the validator, is owed and not done: the script
is owned by a closed, audited version and the change needs its own slice, its own audit and a
compatibility note, because today the seal accepts what the validator rejects. Never describe the seal
as enforcing the schema.
