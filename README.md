<!--
README standard. `python3 .agents/scripts/hyper_readme.py check` reads this file.
v0.1.0 through v0.5.0 are dated in CHANGELOG.md and tagged. v0.6.0 is built and every slice is audited
PASS, but its CHANGELOG section is deliberately undated and it has no tag — the lead dates the section
and cuts the tag — so the check reports the v0.6.0 Built entry as not a released version until that
release commit lands.
-->

<div align="center">
    <img src="media/icon-256.webp" alt="VocabCard icon" width="128"/>
    <h1>VocabCard</h1>
    <h3><em>Printable two-sided vocabulary flashcards, one duplex sheet per week</em></h3>
</div>

<p align="center">
    <img src="media/banner-1280.webp" alt="VocabCard banner" width="640"/>
</p>

<!-- hacf:pitch -->
<p align="center">
    <strong>VocabCard is a Claude Code plugin that turns a word list into print-ready, duplex flashcards. It keeps every deck as a YAML record you can review and re-render, and covers the path from a sourced word list to a cut-and-fold sheet:</strong>
</p>

<!-- one bullet per released version, oldest first -->
- A repository that loads as a Claude Code plugin, with the REUSE licensing layer and a validated deck format (v0.1.0);
- A local lexical index built once from a kaikki.org Wiktextract dump, and a read-only lookup that returns each sense with its definition and example provenance (v0.2.0);
- A deterministic sense ranker that proposes one sense per word and records its margin and any tie, a deck linter, and a ten-field approval seal (v0.3.0);
- A duplex renderer that turns a sealed deck into a printable two-page-per-sheet PDF, with a fit report that refuses a card that would be clipped before any ink (v0.4.0);
- Seven Claude Code skills that walk one deck from intake to printed sheet, with the human gates at the three places judgment is needed and nowhere else (v0.5.0);
- A text-budget rule in the linter that refuses a card whose definition or example cannot print, and six starter decks — 196 cards, every one sealed — that pass it (v0.6.0).
<!-- /hacf:pitch -->

<p align="center">
    <a href="https://github.com/Mustard-Works/vocabcard/commits/main"><img src="https://img.shields.io/badge/built-v0.6.0-blue" alt="Built"/></a>
    <a href="https://github.com/Mustard-Works/vocabcard/stargazers"><img src="https://img.shields.io/github/stars/Mustard-Works/vocabcard?style=social" alt="GitHub stars"/></a>
    <a href="https://github.com/Mustard-Works/vocabcard/blob/main/LICENSE"><img src="https://img.shields.io/github/license/Mustard-Works/vocabcard" alt="License"/></a>
</p>

---

## Table of Contents

- [🤔 What is VocabCard?](#-what-is-vocabcard)
- [✨ Features](#-features)
- [⚡ Get Started](#-get-started)
- [📚 Core Architecture](#-core-architecture)
- [📂 Directory Structure](#-directory-structure)
- [🛠️ Development](#️-development)
- [🗺️ Roadmap](#️-roadmap)
- [📚 References](#-references)
- [📄 License](#-license)

## 🤔 What is VocabCard?

A week of vocabulary study is a small, fixed thing: a handful of words, one sheet, two sides. VocabCard keeps
that unit as a YAML deck — each card carrying its definition, an example sentence, and where both came from —
so a deck can be reviewed and corrected before anything is printed, and re-rendered the same way next week.

The definitions and examples come from a local index the project builds itself. One
[kaikki.org](https://kaikki.org) Wiktextract dump is streamed into a SQLite file once; every later lookup
reads that file, never the network. Tatoeba CC0 sentences and the Open English WordNet 2026 export are the
optional fallbacks, and a sense with no example from any of the three is marked `needs_agent_draft` rather
than given one.

A word usually has more senses than a card can hold, so a ranker proposes one of them and writes down why:
its score, how far ahead it was, whether it was a tie, and which candidates it refused. It is a proposal
engine rather than a judge — it applies no reading-level signal, and on most words the record says the order
of the candidates decided. A linter then asks the questions the schema cannot, and an approval seal binds
the exact wording a reviewer signed off to the credits a printed card will carry.

Printing is no longer ahead. The renderer turns a sealed deck into a duplex sheet: word-only fronts,
backs mirrored cell for cell so a long-edge flip puts each definition behind its own word, dashed
scissor lines, and a colophon carrying the credits the sheet owes. It measures every card before it
prints and refuses a run whose card would be clipped at the cut line — the fit gate, not a guess. A
measured paired capacity table sits beside it as evidence; the text-budget rule it would feed is not
built, because its shape is the owner's still-open decision.

## ✨ Features

### Repo Scaffold, REUSE Licensing & Deck Schema (v0.1.0)
- **Claude Code plugin layout**: marketplace and plugin manifests, so the repository installs like any other plugin.
- **REUSE 3.2/3.3 licensing**: `REUSE.toml` plus `LICENSES/`, with an SPDX licence and a copyright line on every tracked file.
- **`deck.schema.json`**: the deck format — cards, grade bands, per-card approval hashes and nested provenance metadata.
- **`validate.py`**: validates a deck against the schema and exits 1 with one `<json-path>: <message>` line per failure.
- **`DATA_ATTRIBUTION.md`**: every lexical source named with the check behind each statement about it.

### Offline Lexical Index & Provenance Lookup (v0.2.0)
- **`index_kaikki.py` build mode**: streams one JSONL dump (plain, gzip or bzip2 — the compression is sniffed, never taken from the suffix) into one SQLite index of gloss-bearing senses, keyed by `(word, edition, pos, etymology, sense_index)`. It publishes atomically, holds an exclusive lock, batches its commits, preflights free space and prints one summary line with its counts, peaks and index digest.
- **Optional supplement readers**: Tatoeba's CC0 export (its fourth `date-added` column discarded, only `eng` lines kept) and the OEWN 2026 export (a `.zip` whose documents are classified by content — synset maps read, lemma entry maps and the frame table counted and reported). A sentence is associated with a word by exact casefolded token only, with no stemming.
- **`--download <kaikki|tatoeba|oewn>`**: fetches one source's archive from a recorded URL table and prints one JSON line with its path, bytes and sha256. It is the only code path that opens a socket; a source whose table entry carries no licence is refused.
- **`fetch_word.py`**: opens the index read-only and prints one `vocabcard.fetch/v1` JSON document per word — every candidate sense with definition provenance, and an example from the dump, Tatoeba CC0 or OEWN 2026 in that order, or `needs_agent_draft: true`.
- **Fail-closed proof gate**: the real-index test case fails rather than skips under `VOCABCARD_PROOF=1`, and a rebuild from the same archives reproduces the index byte for byte. The gate is a floor, not proof of origin: it stops a fixture, a stub, a checked-in index with no file behind it, and a doctored or stale source row, but not a fabricator who copies a real index's `sources` rows and pads past its floors.
- **Derived data stays out of git**: `.cache/` and the `*.sqlite*` patterns are ignored, and `DATA_ATTRIBUTION.md` records the kaikki.org source and the never-committed index.

### Sense Selection, Deck Linter & Approval Seal (v0.3.0)
- **`disambiguate.py`**: reads one `vocabcard.fetch/v1` document and proposes one candidate per word for the chosen grade band. It routes by the edition the band expects, drops senses whose first gloss is a grammatical-form redirection, a stub, or whose part of speech is `name`, refuses a word none of whose candidates survives that filter rather than filling it, applies a project-authored content floor at the school bands, and scores the rest on one term — whether a clean 4–18-token example contains the headword, exactly or as a regular inflection. It prints one `vocabcard.rank/v1` record naming the pick, its margin, whether it was a tie, every exclusion with its reason, and the example's token count and match kind.
- **A proposal engine, not a grade signal**: `scoring.grade_signal` is `"none"`. The term measures card-readiness — a sense has a real sentence that fits a card — and never whether an example illustrates the selected sense or suits a reading level. Measured on the project's index, the score separates 1,886 of 8,868 rankable words (21.3%) and ties the other 6,982 (78.7%), where the documented input order decides and the pick is the alphabetically-first eligible part of speech.
- **Content floor for the school bands**: a 63-entry, project-authored list in `skills/vocab-core/data/` flags a candidate whose first gloss carries a listed word. A flagged candidate is ineligible for `k-2`, `3-5`, `6-8` and `9-12` and stays eligible for `college`, `gre` and `custom`; the list's sha256, every match and any operator override are recorded in the rank document; a word whose surviving candidates are all flagged is refused rather than given a fallback. The list is a floor, not a content clearance, and it changes nothing about the seal.
- **`approval_hash.py`**: a canonical SHA-256 over the ten card fields that decide what a printed card says and credits — the definition with its dump date, URL and licence, the example sentence with its source, id and licence, the part of speech and the word. It prints one line per card, stamps unapproved cards atomically with `--write`, and requires `--re-approve` to re-stamp a mismatch. Normalisation is Unicode NFC and nothing else, so any edit that survives NFC breaks the seal and an NFC-equivalent respelling does not.
- **`lint.py`**: runs after `validate.py` and asks what the schema cannot — that every provenance string is filled, that each licence and each example id matches its source, that every approved card still hashes to its approval, that `n` is unique, and that each week's card count fills its sheets. Exit 1 means not publishable, exit 3 under `--strict` means publishable but untidy, and a clean deck prints nothing.
- **Attribution for what was not adopted**: `DATA_ATTRIBUTION.md` records that two candidate norm tables were dropped because their licence could not be established, and that one age-of-acquisition table is the only remaining opt-in signal — unbuilt, and not read by this version.

### Duplex PDF Renderer & Fit Reporting (v0.4.0)
- **`render_duplex.py`**: loads one approved `deck.yaml` and writes `<deck>.pdf` — two pages per sheet, the fronts in row-major order and the backs mirrored cell for cell, so printing double-sided and flipping on the long edge puts each definition behind its own word — a self-contained `<deck>.html`, and `fit_report.json`. The deck decides the page size, the grid, the type scale and the theme; there is no geometry override flag. The fronts carry the word alone in Atkinson Hyperlegible, the backs the definition and example in Source Serif 4, and dashed cut lines separate the cells. The sheet is type, rules and whitespace — no image, logo or decorative asset.
- **The fit gate, proved by making it fail**: every card is measured against its cell, `fit_report.json` records `overflow_px` per card, and `pass` is true only when every card is 0. A failing run still writes the PDF, the HTML and the report, then exits 1. An over-long card is top-aligned so the loss falls on its tail, clipped at the cut line in the PDF, and named in the report; the sheet is never silently shrunk or rewritten. Measured both ways: the mockup's over-long card — a 513-character / 95-word definition in a 4.25 x 5.28in cell — reports 201px of overflow, and an eight-card deck with exactly one over-long card exits 1 with a single non-zero entry naming card 6 at 455px.
- **What it refuses, one stderr line each**: a deck with no cards, a grid that is not `2xN`, a `cards_per_page` above the grid's capacity, an empty example, and a card with no `approval_hash`. A `theme: dark` print run exits 2 naming `color` and `mono` and writes only the HTML, because dark is a screen theme; `--preview` still renders a dark card at page geometry. A missing browser, or any of the four faces not loading, fails the run and names the face and its `src` rather than falling back to a system face.
- **A colophon that wraps rather than ellipsizes**: the band prints the deck title, the week, the full CC BY-SA 4.0 URL and exactly the credits the deck's own provenance calls for — a deck with no OEWN example credits no OEWN. Its clearance is measured to the **lowest painted ink**, not to an element box, and gated at a stated 0.20in floor: the worst case reads 0.2422in on Letter and 0.2526in on A4, while a three-line credit set reads 0.1615in with the band still fitting — so the sheet can fail on clearance alone. Both the reading and the floor are in the report.
- **Measured capacity, and the rule it declines to choose**: `data/capacity.json` records the six band/layout rows as a **paired** curve — the longest example that fits beside each definition length, the two fields rendered together at the band's sizes — with `k-2` in full and the other five sampled and monotone. On `k-2` the isolated maxima are 398 definition and 728 example characters, **1,126** summed, but the pair carries at most **643** example characters and **677** characters in total: summing the two maxima overstates the paired maximum by 75%. The file labels the isolated maxima *not a budget*. The split rule that would sit beside the curve is **not built** — its shape is the owner's open decision — so the schema, the linter and the renderer carry no floor, no budget and no per-field cap. The renderer enforces the fit gate; it does not enforce a text budget.
- **The grid stated in numbers**: both `deck.schema.json` grid descriptions read "a `2xN` value means 2 columns by N rows" and name the capacity `N x 2`, and one test in each suite pins the direction. The renderer was measured on all ten layouts to build 2 columns by N rows, row-major, before that wording was accepted.

### Seven-Skill Chain from Intake to Duplex PDF (v0.5.0)
- **One path, seven skills, no new code**: `vocab-core` is a reference nothing invokes and the other six are steps, each a thin contract that reads one artefact, calls named scripts, refuses what the product refuses, and hands to exactly one next skill. The scripts still decide everything; the skills choose the order, ask the human, and transcribe.
- **`vocab-new`** asks eight questions — band, title, words, page size, grid, theme, type scale, and whether this deck may carry agent-drafted examples — writes a `deck.yaml` header carrying all twelve required values plus a `words.txt`, and quotes back every default it supplied: seven on the default path, five on a `custom` deck, which asks for `grid` and `type_scale` because the capacity table has no `custom` row.
- **`vocab-fetch`** turns each word into one card: `fetch_word.py` then `disambiguate.py`, then the nine-row mapping copies the definition, the part of speech, the example and the nine provenance values. A resolved word the fallback left exampleless becomes a bounded placeholder, legal only when the deck permits agent drafts. A word that cannot become a card is named with its refusal class and the script's own line.
- **`vocab-draft`** is the human gate: one week per round, each card shown with its provenance and the ranker's tie, edits to the definition and the example only, and one agent-drafted sentence over every placeholder. The seal is permitted only by a `validate.py` run that **ran and exited 0** — fail-closed, so a crash, a timeout or a missing script refuses it just as an invalid deck does.
- **A card can exist in a deck that is deliberately not printable yet.** Between `vocab-fetch` and the end of `vocab-draft`'s last round the deck holds `example_sentence: ""` with `example_source: agent_draft` and no seal. That is a normal state of this chain, not a defect: `validate.py` refuses it, `lint.py` exits 1 plainly and 0 only under `--allow-draft`, the renderer refuses it at `require_cards`, and draft may not seal it. The gate is prose — `approval_hash.py` does not validate, measured — so the seal's own acceptance of the placeholder is shown in the proof as the owed gap rather than claimed shut.
- **`vocab-review`** runs `validate.py` then `lint.py --strict`, writes nothing, edits no card, and routes every diagnostic by field class to the skill that owns it. It exits 3 on a half-filled last week — the ordinary end state — and presents that as a decision for the human, not a pass. It **cannot tell a transcription from an edit and says so**: the deck carries no such record, so it names the field's owner and never guesses the author.
- **`vocab-render`** prints the sheet and reports the page size and the print instructions. Each of the renderer's five exit-1 causes is classified by two facts only — whether `fit_report.json` exists and what the stderr line says — and routed to the skill or operator that owns it. The five refusals are the renderer's: no cards, a grid that is not `2xN`, a `cards_per_page` above the grid's capacity, an empty example, and a card with no approval. A `dark` deck exits 2 as a screen-only theme and leaves its HTML behind.
- **`vocab-restyle`** changes only the `print` block, previews one card first, and then re-enters review and render. It never needs a re-approval, because the seal covers ten text and provenance fields it does not touch — and it cannot rescue an over-long card, because shrinking the type is not a thing the renderer does.
- **Proved by a walk, not a unit test**: three `k-2` words — one of them the placeholder — ran `new → fetch → draft → review → render` on a real index and printed with `pass: true`, zero overflow and the colophon clearing 0.3255in; the refusals and the re-seal were walked too.

### Text-Budget Rule & Six Starter Decks (v0.6.0)
- **One rule, four tests, in `lint.py`**: a definition carries at most **two sentences**, is non-empty after `strip()`, and carries at least **four words**; an example carries at least **four words**; and the two fields together carry at most the band's **shared maximum** in characters, spaces included. Every failure is one `<json-path>: <message>` line naming the card, the field and the rule, exiting 1.
- **The maximum is measured, not chosen**: `B` = **369 / 281 / 309 / 309 / 293 / 278** characters for `k-2` / `3-5` / `6-8` / `9-12` / `college` / `gre`, keyed by the deck's `(grid, type_scale)` — the physical pair the capacity curve measured — rather than by the grade band. The whole rule refuses **4.64–4.99%** of the 18,792 senses that can carry a card, and the four-word definition minimum is the owner's decision that delivers shape A's promise by construction.
- **An unmeasured layout is refused, not quietly ungated.** Twenty of the twenty-five legal grid/type-scale pairs have no measured number, so a deck on one of them fails `budget_unmeasured` and names the five that are measured. A4 is a warning, because the number does apply there; the guarantee itself is Letter-only.
- **The rule gates before the seal.** `vocab-draft` runs `lint.py --allow-draft` before each sign-off, so the human approves text that already complies; the seal follows `validate.py`, and `vocab-review`'s `lint.py --strict` at G4 must be **silent** on a sealed deck. A rule line arriving at G4 is a defect, not the expected path.
- **The renderer's split term can fail**: `render_duplex.py` fills `split_violations` from the same function object `lint.py` exports, asserted by identity, so one implementation decides both and a violating deck makes `pass` false.
- **A failure shortens text, never type.** The routes are a shorter gloss of the same sense, a human edit, or a different word; no code path truncates a string, empties a field or moves `type_scale`.
- **Six starter decks, 196 cards**: 20 / 24 / 32 / 32 / 40 / 48 across the six bands, on the handoff's grids and weeks. Each deck is sealed once, `validate.py` exits 0, G4 is silent, and each `fit_report.json` reads `pass: true` with `max_overflow_px: 0` and no empty cell. Every card is source text — `provenance.modified` is `false` on all 196, and a variant that would have added punctuation to two gre definitions was declined.
- **A word list the project owns**: 196 project-authored words in `wordlists/`, with every reference the handoff named — Dolch, NGSL, NAWL and the Octanove profile — read at its licence statement first. None is usable as a source of text: three are share-alike and Dolch has no licence or public-domain statement readable anywhere, so no third-party list text is committed.
- **A batch is presented by a script, not composed by a seat**: cards as text, per-card previews and reachable provenance before the sign-off, the sheet after the seal, and the presentation is the stdout of `present_deck.py` with a `sha256` the auditor re-runs.

## ⚡ Get Started

### 1. Prerequisites

- Python 3.10 or newer, and [uv](https://docs.astral.sh/uv/).

### 2. Install

```sh
git clone https://github.com/Mustard-Works/vocabcard.git
cd vocabcard
uv sync
```

Dependencies are declared in `pyproject.toml` and pinned by the committed `uv.lock`; there are no
`requirements*.txt` files.

### 3. Get the archives

Fetch the dump the index is built from, and optionally the two supplements, into the gitignored cache:

```sh
uv run python plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py --download kaikki
uv run python plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py --download tatoeba
uv run python plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py --download oewn
```

Each run writes one archive under `.cache/downloads/` (override with `--download-to`) and prints one JSON
line naming its source, path, byte count and sha256.

### 4. Build the index

```sh
uv run python plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py \
    --input .cache/downloads/simple-extract.jsonl.gz --edition simple \
    --dump-date 2026-12-31 --out .cache/index.sqlite \
    --tatoeba .cache/downloads/sentences_CC0.tar.bz2 --tatoeba-version cc0-2026-12-31 \
    --oewn .cache/downloads/english-wordnet-2026-json.zip --oewn-version 2026
```

The two supplements are optional and independent; supplying either requires its `--*-version` label, so no
basename or modification time can enter the index. The index is written to the path `--out` names, replaced
atomically, and must stay out of version control.

### 5. Look up a word

```sh
uv run python plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py \
    --word plant --db .cache/index.sqlite
```

It prints one JSON document with each candidate sense's definition provenance and either a sourced example
or `needs_agent_draft: true`. A missing or foreign database exits 1; a word with no senses exits 0 with
`found: false`.

### 6. Propose one sense

```sh
uv run python plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py \
    --word plant --db .cache/index.sqlite > plant.json
uv run python plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py \
    --fetch plant.json --grade-band k-2
```

The ranker prints one `vocabcard.rank/v1` document: the candidate it proposes, its score and margin,
whether the top score tied, which candidates it refused and why, and the example's token count and match
kind. A word whose candidates are all non-definitions, or all below the school bands' content floor, exits 1
with one line naming the word and the reasons rather than filling a card.

### 7. Validate a deck

```sh
uv run python plugins/vocabcard/skills/vocab-core/scripts/validate.py deck.yaml
```

It exits 0 on a valid deck, and 1 printing one line per failure.

### 8. Seal and lint an approved deck

```sh
uv run python plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py deck.yaml --write
uv run python plugins/vocabcard/skills/vocab-core/scripts/lint.py deck.yaml
```

`--write` stamps every unapproved card with the digest of its ten sealed fields and leaves approved cards
alone; `--re-approve` is needed to re-stamp one whose text changed. `lint.py` then exits 1 for a deck that is
not publishable, 3 for one that is publishable but untidy under `--strict`, and prints nothing for a clean
one. `--allow-draft` lints a deck before sign-off.

### 9. Render the sheet

```sh
uv run python plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py deck.yaml --out build/
```

It writes `build/deck.pdf`, `build/deck.html` and `build/fit_report.json`, and exits 0 only when every
card fits its cell and the colophon clears its clearance floor; a failing run still writes all three so
the sheet can be looked at. Print double-sided, flip on the long edge, at 100% scale, and cut along the
dashed lines. `--preview <n>` renders one card as a PNG at its print cell, and `--chromium <path>` names
the browser — the renderer never downloads one.

## 📚 Core Architecture

A deck is a YAML file validated against `deck.schema.json`. Three layers sit beside that contract: the
lexical index and the lookup that reads it, and the renderer that prints it.

The index is one SQLite file (`PRAGMA user_version = 1`) with a `sources` row per input, a `words` set for
sentence association, one `senses` row per gloss-bearing sense, and an `examples` table built from the
optional supplements. Each `sources` row records the input's path, sha256, byte length, licence, attribution
and the resolved build parameters, so a mislabelled archive is auditable after the fact.

`fetch_word.py` opens that file `mode=ro` and returns candidates in deterministic document order — never a
ranking. `disambiguate.py` reads that document and proposes one sense, recording its score, margin, tie flag
and every exclusion; it applies no grade signal and the document says so. `approval_hash.py` seals the ten
card fields a printed card is built from, and `lint.py` checks the seal, the provenance, the licences and
each week's page arithmetic.

`render_duplex.py` then turns a sealed deck into a sheet. It fills one fixed-height cell per card from the
deck's grid, page size, type scale and theme, measures every card and the colophon's painted ink in a
headless browser, and gates the run on both: a card that overflows its cell, or a colophon whose lowest ink
sits under the 0.20in clearance floor, fails the run after the PDF and the report are written. The report
records the overflow per card and the clearance beside the floor, so a reader can compare the sheet with
their own printer. The browser is the only process the renderer starts and it is never downloaded; the four
bundled faces are the only ones the sheet uses, and a face that fails to load fails the run.

Seven Claude Code skills sit over those layers as the path a person actually walks: `vocab-new` writes the
header, `vocab-fetch` builds the cards, `vocab-draft` takes the sign-offs and the seal, `vocab-review` runs
the two verifiers, `vocab-render` prints, and `vocab-restyle` changes the paper or the type. Each one cites
the scripts rather than repeating them, which is why a fact learned in `vocab-core` is learned once.

Grade bands set the grid and the weekly word count: k-2 2x2 and 4 words, 3-5 2x3 and 6, 6-8 and 9-12 2x4
and 8, college 2x5 and 10, gre 2x6 and 12. A grid is stated in numbers — a `2xN` value means 2 columns by
N rows — and US Letter is the default paper size; A4 is available.

One text-budget rule sits above the layout and below the seal: `lint.py` measures a card's definition and
example against a per-layout maximum in characters, a two-sentence limit, a four-word example floor and a
four-word definition minimum, and refuses a card that fails any of them before any human signs it. The
maximum is the exact minimum of that layout's measured capacity curve; a layout with no measured number is
refused rather than left ungated. The six starter decks under `examples/` are the rule's own examples: 196
cards, every one of them untouched source text.

## 📂 Directory Structure

- `plugins/vocabcard/` - the plugin: its manifest, the seven skills under `skills/` (`vocab-core` holds
  the deck schema, the scripts — index builder, lookup, ranker, sealer, linter, validator and duplex
  renderer — the sheet templates, the content list, the measured capacity, the six-band word list and the
  six starter decks under `examples/`, and the bundled fonts; the other six are the chain's steps) and its
  licence annotations.
- `missions/` - the mission and slice records for the versions in the roadmap.
- `spec/` - the compiled specification the missions are built from.
- `lore/` and `lore_hypergraph.yml` - the project's decision and fact records.
- `docs/handoff/` - the per-version briefs and shipped records, and the living master plan.
- `tests/` - unit tests, run through the locked environment.
- `.cache/` - downloaded archives and the built index; gitignored, created by the commands above.

## 🛠️ Development

This project is built with the Hypergraph Agentic Coding Framework (HACF) as its toolchain.

Run the gates through the locked environment:

```sh
uv run pytest tests/test_schema.py tests/test_fetch_word.py
uv run pytest tests/test_disambiguate.py tests/test_approval_hash.py tests/test_lint.py
uv run pytest tests/test_render_duplex.py
uv run ruff check .
uv run ruff format --check .
```

The renderer suite needs a locally cached Chromium and bundled fonts; where the browser is missing it fails
rather than skips, and `--chromium <path>` names one elsewhere. Its measured numbers are pinned to the browser
build and font digests the fit report records, so a different engine measures different values.

The real-data case is skipped unless an index is configured. To run it against a real build, and to make a
missing index a failure instead of a skip:

```sh
VOCABCARD_PROOF=1 VOCABCARD_INDEX=.cache/index.sqlite uv run pytest tests/test_fetch_word.py
```

## 🗺️ Roadmap

The plan is kept in [docs/ROADMAP.md](docs/ROADMAP.md).

### Built
- v0.1.0: Repo Scaffold, REUSE Licensing & Deck Schema
- v0.2.0: Kaikki.org Indexer & Fallback Ingestion
- v0.3.0: Grade-Level Disambiguation, Linter & Approval Hash
- v0.4.0: Duplex PDF Renderer & Fit Reporting
- v0.5.0: Claude Code Plugin Skills Chain
- v0.6.0: Starter Grade-Band Example Decks

### Planned
- v1.0.0: Production Release & CI Integration

v0.4.0 and v0.5.0 were released on 2026-12-31 and are tagged. v0.6.0 is built and every slice is
audited, but its CHANGELOG section is undated and no tag exists: dating the section and cutting the tag
are the lead's. After v0.6.0 nothing ships until TJ says so — the roadmap below the release is TJ's to
define, and v1.0.0 is not assumed to be next.

## 📚 References

None are cited.

## 📄 License

Code, schemas, templates and documentation are licensed under the terms of the MIT open source license; refer
to [LICENSE](./LICENSE) for the full terms. The Hypergraph Agentic Coding Framework toolchain under
`.agents/` is MIT; the OpenRig schema templates in `.agents/schemas/openrig/` are Apache-2.0.

Data carries the licence of its source, and [DATA_ATTRIBUTION.md](DATA_ATTRIBUTION.md) names each one with
the check behind the statement:

- **Wiktionary text, and the kaikki.org Wiktextract extract derived from it**: CC-BY-SA 4.0, by provenance
  with attribution — the kaikki.org extract is a recorded owner decision, not a licence statement read on
  the site. Decks and PDFs derived from them carry CC-BY-SA 4.0.
- **Open English WordNet 2026**: CC-BY-4.0, attributed to both the Open English WordNet team and Princeton
  WordNet.
- **Tatoeba sentences (CC0 export)**: CC0-1.0, with courtesy credit.
- **Norm tables**: none are shipped or read. Two candidate tables were dropped because their licence could
  not be established, and one age-of-acquisition table remains the only opt-in signal, unbuilt.
- **Bundled fonts**: SIL OFL 1.1, each family with its `OFL.txt` beside the binaries and the canonical text
  in `LICENSES/OFL-1.1.txt`.

Every licence used is recorded in `LICENSES/`, with obligations tracked by [REUSE](https://reuse.software/).
