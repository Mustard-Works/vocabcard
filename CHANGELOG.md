# Changelog

All notable changes to this project are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.6.0] - 2027-01-01

The six starter grade-band decks, and the text-budget rule that keeps their card text printable. The
rule is four tests in `lint.py` — at most two sentences, a non-empty definition, a four-word example
floor, a four-word definition minimum — plus one shared per-band maximum in characters on the
definition and the example together. It gates **before** the seal, so a human approves text that
already complies. The six decks are 196 cards, every one a source text with `modified: false`, every
one sealed, silent at G4, and rendering `pass: true` with no overflow and no empty cell. All nine
slices are audited PASS; the section is dated, and the tag is still gated on v0.5.0's outstanding
librarian report.

The rule's own limits are stated rather than left to be found. It **refuses; it never shortens** — a
failing card routes to another gloss of the same sense, a human edit or a different word, and no code
path truncates a string, empties a field or moves `type_scale`. The maximum expresses "this text fits
the cell", **not** "this is k-2 language": a 200-character k-2 gloss in two sentences passes, and the
deck READMEs say so. The guarantee is **soundness, not completeness** — the minimum paired total is
attained at an empty example, so the fit gate stays the only absolute physical gate. Twenty of the
twenty-five legal grid/type-scale pairs have no measured number and are **refused**
(`budget_unmeasured`), not silently ungated. The sentence counter misses a terminator that a closing
quote follows, and a report reader is not told the definition minimum: `split.floors` is still
`{"definition_chars": 1, "example_words": 4}`. And the seal does not enforce the rule — measured,
`approval_hash.py --write` seals two-word definitions and exits 0 — so the order is a discipline of
the chain, not a property of the seal.

### Added

- **The text-budget rule** in `lint.py`: `definition_sentences` (≤ 2), `definition_floor` (non-empty
  after `strip()`), `example_floor` (≥ 4 whitespace words, the window's own count), `shared_budget`
  (`len(definition) + len(example_sentence)` ≤ `B`) and the owner's `definition_min_words` (≥ 4). `B`
  is keyed by `(print.grid, print.type_scale)` — the pair the table measured, not the grade band — at
  **369 / 281 / 309 / 309 / 293 / 278** for k-2 / 3-5 / 6-8 / 9-12 / college / gre. Every failure is
  one `<json-path>: <message>` line naming the card, the field and the rule, exiting 1.
- **`budget_unmeasured`**, an error rather than a warning: a deck on one of the twenty unmeasured
  pairs fails and names the five that are measured. A4 is a warning (`budget_page_unmeasured`)
  because the number does apply there; the guarantee itself is Letter-only.
- **Six starter decks**, `plugins/vocabcard/skills/vocab-core/examples/<band>/deck.yaml`: 196 cards —
  20 / 24 / 32 / 32 / 40 / 48 — on the handoff's grids and weeks (k-2 2x2 `extra-large` over five
  weeks, `3-5` 2x3 `large`, `6-8` and `9-12` 2x4 `standard`, `college` 2x5 `compact-medium`, `gre`
  2x6 `compact`, four weeks each). Each deck is sealed once, `validate.py` exits 0, `lint.py
  --strict` is silent at G4, and each one's `fit_report.json` reads `pass: true`, `max_overflow_px: 0`
  and no empty cell. Every card is a complete source text: `provenance.modified` is `false` on all
  196, and a variant that would have kept two gre words by adding punctuation to their source
  definitions was declined.
- **A project-authored word list**, `wordlists/vocabcard-example-decks.yaml`, with
  `wordlists/README.md` recording the selection method and the licence read behind every reference
  the handoff named — **Dolch, NGSL, NAWL and the Octanove profile**. None is usable as a source of
  text: NGSL, NAWL and Octanove are CC BY-SA 4.0 (share-alike, or unstated for NAWL) and Dolch has no
  licence or public-domain statement readable anywhere, so no third-party list text is committed and
  the 196 words are the project's own. `REUSE.toml` annotates `wordlists/**` `CC-BY-SA-4.0` beside
  `examples/**`.
- **A generated batch presentation**: a starter deck is presented as the stdout of
  `~/.hacf/vocabcard-hacf/bin/present_deck.py <deck.yaml>` under the project venv, never text
  composed by a seat, with the `sha256` it prints over `"\n".join(lines)`; the auditor re-runs it over
  the committed deck, so a presentation that cannot be regenerated is a defect.
- **Ledger node `starter_decks`**, covering the word list and the six examples directories, with each
  deck's division, owner decisions and seal in its description.

### Changed

- **The rule gates before the seal** (R-02), in three places: mission §5.5/§5.7, `vocab-draft`'s
  starter-deck batch paragraph — text, per-card previews and **reachable** provenance before the
  sign-off; `validate.py` and `approval_hash.py --write` after it; the sheet and its
  `fit_report.json` only after the seal — and the `skill_chain` ledger description. `vocab-draft` now
  runs `lint.py --allow-draft` before each sign-off, which its own negative constraint used to forbid.
- **`render_duplex.py`'s split term can fail**: `split_violations` is filled from the same function
  object `lint.py` exports (`render.split_rule is lint.split_rule`, asserted by identity),
  `split.applied` is `true` on every rendered deck, and the pass gate goes false on a violating deck.
- **Seven `SKILL.md` files** no longer tell a human that no length rule exists — ten edits in all,
  including the five error classes routed by `vocab-review` (`budget_unmeasured` to `vocab-restyle`,
  because its remedy is a measured pair rather than text) and the restyle note that a move onto an
  unmeasured pair now refuses.
- **The measured curves are densified.** `data/capacity.json` records every integer definition length
  for the five sampled bands and carries each row's exact minimum paired total as evidence; the
  constants stay a stated choice in `lint.py`, cited beside the curve and never derived from it.
- **Compatibility, stated**: five new error classes and no schema change — the deck schema stays
  `0.1.0`. A deck on an unmeasured pair now fails; the test fixture moved from `2x2 / large` to the
  measured `2x2 / extra-large`; and a sealed deck re-gated by a future constant change is a defect at
  G4 whose remedy is a named re-approval, not a silent edit.

## [0.5.0] - 2026-12-31

The seven-skill chain: one guided path from a word list to a printed duplex sheet. Each skill is a thin
contract over the scripts the earlier versions shipped — it reads one artefact, calls named scripts,
refuses what the product refuses, and hands to exactly one next skill. **This version adds no product
code**: every script, the deck schema, the templates, the fonts and the mockup are untouched, and the
version's proof is a walk of the whole chain on the real index rather than a unit test. All eight
slices are audited PASS; the section is dated and the version is tagged `v0.5.0`.

Three limits are stated in the skills rather than left to be discovered. **`vocab-review` cannot tell a
transcription from an edit, and says so** — the deck carries no such record, `provenance.modified` stays
`false` on every card fetch writes, and the seal records what a person approved rather than who wrote
it, so review reports which skill *owns* a field and never guesses which skill produced a string. **The
chain cannot rescue an over-long definition by shrinking type**: a fit failure returns to `vocab-draft`
with `fit_report.json`, and changing paper, grid or type scale does not help either. **A `dark` deck is
screen-only**: its print run exits 2 and writes only the HTML, and `--preview N` is the one path that
renders a dark card. Two more facts belong beside them: the placeholder gate is **prose, not code**
(`approval_hash.py` does not validate — measured, it stamps an empty `example_sentence` and exits 0, so
making the seal validate is owed on its own queue row, not done here), and the text budget stays
**unassigned** — this version carries no budget, floor or per-field cap, and no code that would enforce
one.

### Added

- **`vocab-core`**, the reference every step skill cites and nothing invokes: which script does what,
  their exact exit codes, where the schema, the fonts, the templates, the content list and the capacity
  table live, how the index is built, the nine-row card mapping and the things the product refuses. It
  says plainly that it is not a step and names no successor.
- **`vocab-new`**, the intake: one question at a time — grade band, title, words, page size, grid,
  theme, type scale, and a permission question about agent-drafted examples — writes a `deck.yaml`
  header carrying all twelve required values plus a `words.txt`, and quotes back every default the
  product supplied: seven on the default path and five on a `custom` deck, which asks for `grid` and
  `type_scale` because `data/capacity.json` has no `custom` row. For a `dark` deck it says at intake
  that the deck will preview on screen and cannot be printed.
- **`vocab-fetch`**, words into cards: per word, `fetch_word.py` then `disambiguate.py`, one card per
  resolved word transcribed by the nine-row mapping, with the fetch document's provenance carried onto
  the card. A resolved word the fallback left exampleless becomes a **bounded placeholder** —
  `example_sentence: ""`, `example_source: agent_draft`, `example_id: null` — legal only when the deck
  permits agent drafts, and the deck is deliberately schema-invalid in that window. Every refusal is
  reported with the script's own line and the fetch document's candidate list with indices; a validity
  refusal has no override, and a content refusal takes one named `--allow-flagged` index.
- **`vocab-draft`**, the human gate: one week per round, each card presented with its nine provenance
  fields and the ranker's tie, edits to the definition and the example only, one agent-drafted sentence
  written over a placeholder, and a seal **permitted only by a `validate.py` run that ran and exited
  0**. The gate is fail-closed: a non-zero or usage exit, a crash or signal, a timeout, a missing or
  unimportable script and a deck that will not load each refuse the seal, and the skill quotes what the
  run produced — or that it produced nothing — with its exit code. `--write` is the first seal and
  `--write --re-approve` a seal after an edit; the two flags never travel apart.
- **`vocab-review`**, the two-script gate: `validate.py`, then `lint.py --strict`, nothing written and
  no card ever edited. Every diagnostic is routed by **field class** — `provenance.*` to `vocab-fetch`,
  card text to `vocab-draft`, anything unclassifiable to `vocab-draft` — and exit 3 is presented as a
  decision for the human rather than a pass. On a deck whose card count does not fill its sheets, exit
  3 is the ordinary end state, and the skill says so.
- **`vocab-render`**, the print step: run `render_duplex.py` once and report the sheet count, the page
  size and the print instructions — double-sided, flip on the long edge, 100% / actual size, cut on the
  dashed lines. Its five exit-1 causes are classified by two facts only, whether `fit_report.json`
  exists and the stderr line, and each routes to the skill or the operator that owns it. A `dark`
  deck's exit 2 repeats the renderer's one line, says `<deck>.html` was written before the refusal, and
  offers `--preview`.
- **`vocab-restyle`**, the print-only step: change one or more of the five `print` keys and nothing
  else, preview the worst-looking card with `--preview N` (which informs and never gates), then
  re-enter review and render, because a new grid changes the fit and the per-week page arithmetic. A
  restyle needs no re-approval, because the seal covers ten text and provenance fields none of which it
  touches.
- **A stated chain, and a walk of it.** The mission's §5 fixes the order, gives each skill its scripts,
  its exit codes and its one successor, and names the six human gates (G1–G6). The walk ran three `k-2`
  words — `apple`, `river` and `beaver`, whose fallback left no example — through
  `new → fetch → draft → review → render` on the staged index: the PDF prints with `pass: true`,
  `max_overflow_px` 0 and the colophon clearing 0.3255in, and review's exit 3 on the short last week
  (`week 1: 3 cards leave 1 empty slot(s) at cards_per_page=4`) was accepted at G4 and re-run without
  `--strict`. The refusals were walked too: a dark deck, an over-long card at 60px of overflow, a
  print-block error, and a placeholder the seal's gate will not run against.

### Changed

- **The plugin is seven skill directories.** `plugins/vocabcard/skills/` now holds `vocab-core`,
  `vocab-new`, `vocab-fetch`, `vocab-draft`, `vocab-review`, `vocab-render` and `vocab-restyle`, each a
  `SKILL.md` with YAML frontmatter whose `name` matches its directory. The plugin manifest is
  unchanged: Claude Code discovers a skill from the directory, so no skills array was added.
- **The ledger gains one node.** `skill_chain` covers the seven files and depends on `deck_schema`,
  `deck_validator`, `sense_ranker`, `deck_linter`, `approval_hash` and `duplex_renderer`.

## [0.4.0] - 2026-12-31

The duplex renderer: one approved deck becomes a print-ready sheet, a self-contained HTML and a fit
report that decides whether the run is printable. Every slice is audited PASS; the section is dated and
the version is tagged `v0.4.0`. **One half of one slice is deliberately unbuilt** — the text-budget
rule was gated on the owner's open purpose question and did not exist in the product at this version;
v0.6.0 builds it. The renderer enforces the **fit gate**, not a text budget.

### Added

- **Duplex sheet**: `render_duplex.py` loads one approved `deck.yaml`, lays the cards out on the
  deck's own page size, grid, type scale and theme, and writes `<deck>.pdf` (two pages per sheet,
  fronts row-major), a self-contained `<deck>.html` and `fit_report.json`. Fronts carry the word
  alone in Atkinson Hyperlegible; backs carry the definition and example in Source Serif 4, mirrored
  cell for cell so a long-edge flip puts each definition behind its own word; dashed cut lines
  separate the cells. There is no geometry override flag.
- **Sheet templates**: `templates/card_sheet.html` and `templates/styles.css` hold the geometry, the
  two typefaces, the cut lines, the colophon and the colour and mono print themes. The sheet has no
  image, logo or decorative asset: it is type, rules and whitespace.
- **Fit gate**: every card is measured against its cell; `fit_report.json` records `overflow_px` per
  card and `pass` is true only when every card is 0. A failing run still writes the PDF, the HTML and
  the report, then exits 1. An over-long card is top-aligned so the loss falls on its tail, clipped
  at the cut line in the PDF, and named in the report; the sheet is never silently shrunk or
  rewritten. The gate was proved by making it fail: the mockup's over-long card measures 201px of
  overflow, and an eight-card deck with one over-long card exits 1 with a single non-zero entry
  naming card 6 at 455px.
- **Refusals, one stderr line each**: a deck with no cards, a grid that is not `2xN`, a
  `cards_per_page` above the grid's capacity, an empty example, and a card with no `approval_hash`.
  A `theme: dark` print run exits 2 naming `color` and `mono` and writes only the HTML; `--preview`
  renders a dark card at page geometry. A missing browser, or any of the four faces not loading,
  fails the run and names the face and its `src` rather than falling back to a system face.
- **Colophon that wraps rather than ellipsizes**: the band prints the deck title, the week, the full
  CC BY-SA 4.0 URL and exactly the credits the deck's own provenance calls for — a deck with no OEWN
  example credits no OEWN. Its clearance is measured to the lowest painted ink, not to a box, and
  gated at a stated 0.20in floor: the worst case reads 0.2422in on Letter and 0.2526in on A4, while a
  three-line credit set reads 0.1615in and fails on clearance alone with the band still fitting.
  Both readings are in the report beside the floor the code reads.
- **Measured capacity**: `data/capacity.json` records the six band/layout rows as a **paired** curve
  — the longest example that fits beside each definition length, the two fields rendered together —
  with `k-2` in full and the other five sampled. On `k-2` the isolated maxima are 398 definition and
  728 example characters, **1,126** summed, but the pair carries at most **643** example characters
  and **677** characters in total: summing the two maxima overstates the paired maximum by 75%. The
  file labels the isolated maxima *not a budget*. The split rule that would sit beside this curve is
  **not built**: its shape waits on the owner's open decision, so the schema, the linter and the
  renderer carry no floor, no budget and no per-field cap.
- **Tests**: `tests/test_render_duplex.py` proves the parity rule over all five grids, the page
  counts and sizes, the fit gate and its failing direction, the dark refusal, the colophon's credit
  derivation and print fit, the four-face font gate, the self-contained HTML and the paired capacity
  file. At the closing audit the full suite passed 214 tests with 1 skipped.

### Changed

- **Grid prose in numbers**: both `deck.schema.json` grid description strings now read "a `2xN`
  value means 2 columns by N rows", naming the capacity `N x 2`. One test in each suite pins the
  direction, so editing the prose alone or the parser alone fails. No field, enum value, `required`
  entry, invariant or compatibility policy moved.

## [0.3.0] - 2026-12-31

The sense ranker, the deck linter and the approval seal, with the data attribution for the norm
tables this version does not read. The version is built, every slice is audited PASS, and the release is
dated and tagged by the lead.

### Added

- **Sense ranker**: `plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py` reads one
  `vocabcard.fetch/v1` document and proposes one candidate per word for a grade band. It routes
  by the edition the band expects, excludes a candidate whose first gloss is a grammatical-form
  redirection or a stub or whose part of speech is `name`, refuses a document none of whose
  candidates is outside those classes, and applies the content floor below at the school bands.
  The survivors are scored on one term — whether a clean 4–18-token example contains the headword,
  exactly or as a regular inflection — and the one `vocabcard.rank/v1` document records the pick,
  its margin, whether the top score tied, every exclusion with its reason, the edition that was
  read, and the example's token count and match kind. The ranker carries **no grade signal**:
  `scoring.grade_signal` is `"none"`, and on most multi-sense words the top score ties and the
  documented input order decides, so the document calls the pick a proposal.
- **Content floor**: `plugins/vocabcard/skills/vocab-core/data/content_flags.txt` is a project-authored
  list of 63 single-token entries in two annotated categories. A whole-token, casefolded match on a
  candidate's first gloss makes it ineligible for `k-2`, `3-5`, `6-8` and `9-12`, and leaves
  `college`, `gre` and `custom` untouched. The exclusion is recorded with its category, the list's
  sha256 is recorded in every rank document, a word whose surviving candidates are all flagged is
  refused rather than given a fallback, and `--allow-flagged <candidate_index>` allows one named
  candidate through while recording the override. The list is a floor, not a content clearance, and
  it changes nothing about the approval seal.
- **Approval seal**: `plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py` computes the
  canonical SHA-256 over the ten card fields that decide what a printed card says and credits — the
  definition, its dump date, URL and licence, the example sentence, its source, id and licence, the
  part of speech and the word. It prints one line per card, `--write` stamps unapproved cards
  atomically, and `--re-approve` is required to re-stamp a mismatch. Normalisation is Unicode NFC
  and nothing else.
- **Deck linter**: `plugins/vocabcard/skills/vocab-core/scripts/lint.py` runs after `validate.py` and
  checks that every provenance string is filled, that each licence and example id agrees with its
  source, that each approved card still hashes to its approval, that `n` is unique, and that each
  week's card count fills its sheets. Exit 1 is not publishable, exit 3 under `--strict` is
  publishable but untidy, and a clean deck prints nothing.
- **Tests**: `tests/test_disambiguate.py`, `tests/test_approval_hash.py` and `tests/test_lint.py`,
  built from inline data, including the one-character edit that breaks the seal and the
  cross-module assertion that the linter and the sealer share one hash implementation.
- **Data attribution**: `DATA_ATTRIBUTION.md` records that two candidate norm tables were dropped
  because their licence could not be established, and that one age-of-acquisition table is the only
  remaining opt-in signal — unbuilt, unreachable from this version's command line, and not read.

## [0.2.0] - 2026-12-31

The offline lexical index and the read-only lookup, with the kaikki.org dump and both
supplement readers — Tatoeba CC0 and Open English WordNet 2026 — in this release.

### Added

- **Index builder**: `plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py`
  streams one kaikki.org Wiktextract dump (plain, gzip or bzip2, sniffed from its
  bytes) into one SQLite index of gloss-bearing senses, keyed by word, edition, part of
  speech, etymology number and a builder-assigned sense index. It publishes the index
  atomically over a `flock`ed single writer, batches its commits, preflights free disk
  space, counts and skips gloss-less senses, and prints one summary line with its
  counts, elapsed time, peak RSS and index sha256.
- **Supplement readers**: Tatoeba's CC0 export (its fourth `date-added` column
  discarded, only `eng` lines kept) and the Open English WordNet 2026 export (a `.zip`
  whose documents are classified by content: synset maps are read, lemma entry maps and
  the frame table are counted and reported as `oewn_documents[synset|entries|frames]`).
  A sentence is associated with a word by exact casefolded token only, with no
  stemming. Supplying a supplement requires its version label; `--exclude-words` drops
  a sentence carrying a denylisted token.
- **Explicit download mode**: `index_kaikki.py --download <kaikki|tatoeba|oewn>`
  streams one source's archive from the module's recorded URL table into
  `.cache/downloads/` (override with `--download-to`) and prints one JSON line with the
  source, URL, path, byte count and sha256. It is the only code path that opens a
  socket, and a source whose table entry carries no licence is refused.
- **Read-only lookup**: `plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py`
  opens the index with `mode=ro` and prints one `vocabcard.fetch/v1` JSON document per
  word: every candidate sense with its definition's source, dump date, URL, licence and
  attribution, and an example from the dump, Tatoeba CC0 or OEWN 2026 in that order, or
  `needs_agent_draft: true` when the chain is empty.
- **Contract tests**: `tests/test_fetch_word.py` covers the index contract, the
  fallback chain, the download mode and the structural no-network rule, all from data
  written inline; its real-index case is skipped unless `VOCABCARD_INDEX` is set and
  fails rather than skips when `VOCABCARD_PROOF=1` is set without one.
- **Derived data stays out of git**: `.gitignore` covers `.cache/` and the `*.sqlite*`
  patterns, and `DATA_ATTRIBUTION.md` gains the kaikki.org source row (CC-BY-SA 4.0 by
  provenance, the owner's recorded decision) and the never-committed derived index.

### Changed

- **`pyproject.toml`**: pytest collection is scoped to `tests/`.

## [0.1.0] - 2026-12-31

### Added

- **Plugin manifests**: `.claude-plugin/marketplace.json` and
  `plugins/vocabcard/.claude-plugin/plugin.json` declare the `vocabcard` plugin
  (version `0.1.0`) so Claude Code can load the repository.
- **REUSE licensing layer**: `LICENSE`, the five texts in `LICENSES/`, `REUSE.toml`
  and `DATA_ATTRIBUTION.md`; every linted file carries an SPDX licence and a
  copyright line, and the data attribution for Wiktionary, Open English WordNet and
  Tatoeba records the check behind each statement.
- **Deck contract**: `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json`,
  a JSON Schema 2020-12 document covering the deck, print, source-policy and card
  fields, including provenance and approval hashes.
- **Deck validator**: `plugins/vocabcard/skills/vocab-core/scripts/validate.py`,
  which exits 0 on a valid deck and exits 1 with one `<json-path>: <message>` line per
  failure, including semantic checks the schema cannot express.
- **Validator tests**: `tests/test_schema.py`, covering accepted decks, every enum
  member, and the rejected cases (missing provenance, invalid enums, duplicate card
  numbers, unknown properties and malformed input).
- **Locked environment**: `pyproject.toml` (Python 3.10+, runtime `jsonschema` and
  `ruamel.yaml`, ruff configuration) and the committed `uv.lock`.
