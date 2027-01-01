<!--
README standard. `python3 .agents/scripts/hyper_readme.py check` reads this file.
The per-version detail lives in CHANGELOG.md. The four lists below — the pitch, Features, and both
Built lists — name the same six released versions, oldest first, one line each. All six are tagged;
v0.6.0 was released on 2027-01-01 with the v0.5.0 librarian report in its tag.
-->

<div align="center">
    <img src="media/icon-256.webp" width="128" height="128" alt="VocabCard icon" style="border-radius: 28px; box-shadow: 0 8px 24px rgba(0,0,0,0.25);" />
    <h1>VocabCard</h1>
    <p><strong>Printable two-sided vocabulary flashcards, one duplex sheet per week.</strong></p>
    <p><em>A Claude Code plugin that takes a grade band and a word list, sources every definition and example from a real dictionary sense, and renders a sheet you print double-sided and cut.</em></p>
    <p>
        <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License"/></a>
        <a href="https://github.com/Mustard-Works/vocabcard/commits/main"><img src="https://img.shields.io/badge/built-v0.6.0-orange.svg" alt="Built"/></a>
        <img src="https://img.shields.io/badge/skills-7-informational.svg" alt="Skills"/>
        <img src="https://img.shields.io/badge/examples-6%20%C2%B7%20196%20cards-indigo.svg" alt="Examples"/>
        <img src="https://img.shields.io/badge/output-duplex%20PDF%20%2B%20HTML-amber.svg" alt="Output"/>
    </p>
</div>

<!-- hacf:pitch -->
<p align="center">
    <strong>A week of vocabulary study is a small, fixed thing: a handful of words, one sheet, two sides. VocabCard keeps that unit as a YAML deck you can review before anything is printed, and re-render the same way next week. What it has built, version by version:</strong>
</p>

- A repository that loads as a Claude Code plugin, with the REUSE licensing layer and a validated deck format (v0.1.0);
- A local lexical index built once from a kaikki.org Wiktextract dump, and a read-only lookup that returns each sense with its definition and example provenance (v0.2.0);
- A deterministic sense ranker that proposes one sense per word and records its margin and any tie, a deck linter, and a ten-field approval seal (v0.3.0);
- A duplex renderer that turns a sealed deck into a printable two-page-per-sheet PDF, with a fit report that refuses a card that would be clipped before any ink (v0.4.0);
- Seven skills that walk one deck from intake to printed sheet, with the human gate at the three places judgment is needed and nowhere else (v0.5.0);
- A text-budget rule in the linter that refuses a card whose text cannot print, and six starter decks — 196 cards, every one sealed — that pass it (v0.6.0).
<!-- /hacf:pitch -->

---

## 📖 Table of Contents

- [🤔 What this is](#-what-this-is)
- [📌 Status](#-status)
- [📦 Install](#-install)
- [🔁 Making a deck](#-making-a-deck)
- [🎴 What a card is](#-what-a-card-is)
- [🃏 The examples](#-the-examples)
- [🎨 Looks](#-looks)
- [📚 The knowledge behind the cards](#-the-knowledge-behind-the-cards)
- [🧱 Repository layout](#-repository-layout)
- [🔧 Developer setup](#-developer-setup)
- [✨ Features](#-features)
- [🗺️ Roadmap](#️-roadmap)
- [❗ Disclaimers](#-disclaimers)
- [📄 License](#-license)

---

## 🤔 What this is

You tell Claude the band and the words: twenty concrete nouns for a first grader, thirty-two science
and social-studies words for a sixth grader, forty-eight harder words for a GRE candidate. VocabCard
runs an intake, sources one sense per word from a local dictionary index, drafts the cards, takes the
sign-off a week at a time, and renders a duplex sheet — word-only fronts, definitions on the backs,
mirrored cell for cell so a long-edge flip puts each definition behind its own word.

Two things make it more than a card printer.

**The text is quoted, never written.** Every definition is the first gloss of a real Wiktionary sense,
carried into the card with its dump date, its URL and its licence. Every example is a sentence that
already existed — attached to that sense in the dump, or drawn from Tatoeba or Open English WordNet —
or the card is marked `needs_agent_draft` rather than given one. All 196 shipped cards carry
`modified: false`. A card records the sense it came from, so a reader can go and check it.

**The person is in the loop by construction.** Drafting happens in weekly approval rounds, and a
ten-field seal binds the exact wording and provenance a reviewer signed off. A card edited afterwards
no longer hashes to its seal and is flagged rather than silently printed. The seal records **what a
person approved, not who wrote it** — and the README below says plainly where that discipline is prose
rather than something the seal can enforce.

## 📌 Status

VocabCard is at version 0.6.0, released and tagged. What is true today:

- Six starter decks ship, 196 cards in total, every one sealed and every one rendering `pass: true`
  with no overflow and no empty cell.
- The clone-and-render path is walked: all six decks were rendered to PDF from a clean checkout and
  each `fit_report.json` reads `pass: true`.
- **The `claude plugin install` path is expected but unproven.** Both manifests parse, but nobody has
  walked an install end to end, so treat marketplace installation as untested.
- **Both manifests now read `0.6.0`**, matching the version that shipped, and every release from here bumps
  them to the version it releases. Two facts about history are recorded rather than rewritten: the `v0.6.0`
  tag itself was cut before the bump, so its tree still reads `0.1.0`; and the `v0.3.0`–`v0.5.0` tags also
  carry `0.1.0` in their trees. Published tags are immutable — the manifest is a claim about the release, and
  the tag is the release.
- The text-budget rule and the six decks are v0.6.0. After v0.6.0, **nothing ships until TJ says so**;
  the versions between 0.6.0 and 1.0.0 are TJ's to define, and v1.0.0 is not assumed to be next.
- The extending guides and the hand-edit guide are in [`docs/`](docs/README.md).

## 📦 Install

Two different jobs need two different amounts of setup. Rendering one of the six included decks needs
Python and a browser. Authoring a new deck also needs the dictionary dump and a few minutes of index
building.

### To render an included deck

Requires Python 3.10 or newer and [uv](https://docs.astral.sh/uv/). No dictionary, no index, no network
after the browser is in place.

```sh
git clone https://github.com/Mustard-Works/vocabcard.git
cd vocabcard
uv sync
uv run playwright install chromium
```

Then render any of the six decks:

```sh
uv run python plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py \
    plugins/vocabcard/skills/vocab-core/examples/k-2/deck.yaml --out build/
```

The renderer starts the browser itself and never downloads one, so `playwright install chromium` is
the step that puts it there. If your Chromium lives somewhere else, `--chromium <path>` names it, or
`$PLAYWRIGHT_CHROMIUM` does.

### To author a new deck

Authoring adds the index build, which is what turns a word into a sourced sense. Add the archives and
the index:

```sh
uv run python plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py --download kaikki
uv run python plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py --download tatoeba
uv run python plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py --download oewn

uv run python plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py \
    --input .cache/downloads/simple-extract.jsonl.gz --edition simple \
    --dump-date 2026-12-31 --out .cache/index.sqlite \
    --tatoeba .cache/downloads/sentences_CC0.tar.bz2 --tatoeba-version cc0-2026-12-31 \
    --oewn .cache/downloads/english-wordnet-2026-json.zip --oewn-version 2026
```

Each `--download` prints one JSON line naming its source, path, byte count and sha256, and the index
build streams the dump into SQLite once; every later lookup reads that file and never the network. The
two supplements are independent — supplying either requires its version label, so no basename or file
mtime can enter the index. `.cache/` is gitignored, and the index must stay out of version control.

Then look a word up to see what came through:

```sh
uv run python plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py \
    --word plant --db .cache/index.sqlite
```

### As a Claude Code plugin

```sh
claude plugin marketplace add Mustard-Works/vocabcard
claude plugin install vocabcard@vocabcard
```

Expected, not walked. See Status.

## 🔁 Making a deck

The skills are a chain, each naming the next. There is no orchestrator, and no skill edits a script.

| Skill | What it does |
|---|---|
| [`vocab-new`](plugins/vocabcard/skills/vocab-new/SKILL.md) | Runs the intake — eight questions — and writes a `deck.yaml` header with all twelve required values plus a `words.txt`, quoting back every default it supplied. |
| [`vocab-fetch`](plugins/vocabcard/skills/vocab-fetch/SKILL.md) | Turns each word into one card: `fetch_word.py`, then `disambiguate.py`, then the nine-row mapping that copies the definition and its provenance. A word that cannot become a card is named with its refusal class. |
| [`vocab-draft`](plugins/vocabcard/skills/vocab-draft/SKILL.md) | The human gate. One week per round, each card shown with its provenance and the ranker's tie, edits to the definition and the example only, and a seal permitted only by a `validate.py` run that ran and exited 0. |
| [`vocab-review`](plugins/vocabcard/skills/vocab-review/SKILL.md) | `validate.py`, then `lint.py --strict`. A report and a route, never a repair: it writes nothing and edits no card. |
| [`vocab-render`](plugins/vocabcard/skills/vocab-render/SKILL.md) | Prints the sheet, reports the page size and the print instructions, and classifies any exit 1 by two facts only — whether `fit_report.json` exists and what the stderr line says. |
| [`vocab-restyle`](plugins/vocabcard/skills/vocab-restyle/SKILL.md) | Changes only the deck's five `print` keys, previews the worst-looking card first, and re-enters review and render because a new grid changes the fit. |
| [`vocab-core`](plugins/vocabcard/skills/vocab-core/SKILL.md) | The shared reference the others cite: the six scripts and their exact exit codes, the paths, the index build, the nine-row mapping and what the product refuses. Not a step; nothing invokes it. |

A card can exist in a deck that is deliberately not printable yet. Between `vocab-fetch` and the end of
`vocab-draft`'s last round a card holds `example_sentence: ""` with `example_source: agent_draft` and no
seal. That is a normal state of the chain: `validate.py` refuses it, `lint.py` exits 1 plainly and 0 only
under `--allow-draft`, and the renderer refuses it at `require_cards`.

## 🎴 What a card is

A card is a record, not a picture. It carries the word, the definition, one example sentence, the part
of speech, and where each of those came from.

```yaml
n: 1
word: apple
part_of_speech: noun
definition: An apple is a sweet, red, yellow or green fruit.
example_sentence: I gave my teacher an apple.
week: 1
provenance:
  definition_source: kaikki.org Wiktextract (simple-enwiktionary)
  definition_dump_date: '2026-12-31'
  definition_url: https://en.wiktionary.org/wiki/apple
  definition_license: CC-BY-SA-4.0
  example_source: wiktionary
  example_id: null
  example_license: CC-BY-SA-4.0
  modified: false
  modifications: ''
approval_hash: 8bb8a9da91b6d45146b561b0755c22ac658650439deacf96953db97923bc7b20
```

`modified` and `modifications` are the honesty switch. A card whose text was touched by hand sets
`modified: true` and says what changed, and `lint.py` refuses a `true` that carries no description.
Every one of the 196 shipped cards reads `false`.

The deck around the cards carries the print block — page size, grid, cards per page, type scale and
theme — so the sheet is a property of the deck, not a flag on the command.

## 🃏 The examples

Six decks under `plugins/vocabcard/skills/vocab-core/examples/`, one per grade band, 196 cards. They
exist so the repository has something real to lint, render and argue about, and they are the rule's own
examples: every deck is sealed, `validate.py` exits 0, `lint.py --strict` prints nothing, and every
`fit_report.json` reads `pass: true`.

| Example | Words | Grid | Budget | Deck file | Notes | Sample sheet |
|---|---|---|---|---|---|---|
| `k-2` | 20 concrete nouns, 5 weeks | 2x2 | 369 | [`deck.yaml`](plugins/vocabcard/skills/vocab-core/examples/k-2/deck.yaml) | [`README.md`](plugins/vocabcard/skills/vocab-core/examples/k-2/README.md) | [PDF](media/examples/k-2-print.pdf) |
| `3-5` | 24 everyday words, 4 weeks | 2x3 | 281 | [`deck.yaml`](plugins/vocabcard/skills/vocab-core/examples/3-5/deck.yaml) | [`README.md`](plugins/vocabcard/skills/vocab-core/examples/3-5/README.md) | [PDF](media/examples/3-5-print.pdf) |
| `6-8` | 32 science and social-studies words | 2x4 | 309 | [`deck.yaml`](plugins/vocabcard/skills/vocab-core/examples/6-8/deck.yaml) | [`README.md`](plugins/vocabcard/skills/vocab-core/examples/6-8/README.md) | [PDF](media/examples/6-8-print.pdf) |
| `9-12` | 32 analysis and argument words | 2x4 | 309 | [`deck.yaml`](plugins/vocabcard/skills/vocab-core/examples/9-12/deck.yaml) | [`README.md`](plugins/vocabcard/skills/vocab-core/examples/9-12/README.md) | [PDF](media/examples/9-12-print.pdf) |
| `college` | 40 academic words | 2x5 | 293 | [`deck.yaml`](plugins/vocabcard/skills/vocab-core/examples/college/deck.yaml) | [`README.md`](plugins/vocabcard/skills/vocab-core/examples/college/README.md) | [PDF](media/examples/college-print.pdf) |
| `gre` | 48 harder words | 2x6 | 278 | [`deck.yaml`](plugins/vocabcard/skills/vocab-core/examples/gre/deck.yaml) | [`README.md`](plugins/vocabcard/skills/vocab-core/examples/gre/README.md) | [PDF](media/examples/gre-print.pdf) |

The words are the project's own list. Every reference the handoff named — Dolch, NGSL, NAWL and the
Octanove profile — was read at its licence statement first, and none is usable as a source of text:
three are share-alike and Dolch has no licence or public-domain statement readable anywhere. So no
third-party list text is committed, and `wordlists/vocabcard-example-decks.yaml` carries the 196 words
the project selected itself.

Each deck has a `README.md` that names the fixes applied during review and the defects that were
shipped rather than hidden. It is worth reading one before trusting the batch: the 9-12 deck, for
instance, records five cards fixed by choosing a better sense and four — `paradox`, `inherit`,
`prevalent`, `scarce` — shipped with their source defects named, because the alternative was losing the
words. The GRE deck records seventeen cards the dictionary could not fix and TJ swapped instead.

The sample PDFs under `media/examples/` are the renderer's own output, not a downsampled export. A
sheet is vector text with four embedded faces and no images at all, so it is 176–247 KB per deck —
1.24 MB for all six — and prints at full quality. Render a deck yourself to get your own copy.

## 🎨 Looks

A deck picks one of each, and nothing else about the geometry is overridable:

- **Page size:** `letter` or `a4`. Letter is the default and the only page the text budget is measured
  against; A4 renders but the budget warns rather than guarantees.
- **Grid:** `2x2`, `2x3`, `2x4`, `2x5` or `2x6` — two columns by N rows, as the schema's own description
  says in numbers. `cards_per_page` may not exceed the grid's capacity.
- **Cards per page:** the weekly word count. One sheet per week, so a 2x4 deck studies eight words a week.
- **Type scale:** `extra-large`, `large`, `standard`, `compact-medium` or `compact`.
- **Theme:** `color` or `mono` for print. `dark` is a screen theme and a print run asking for it exits 2
  and leaves only the HTML.

Outputs are a duplex PDF, a self-contained HTML you can open without the network, and a `fit_report.json`
recording the overflow of every card and the colophon's clearance against its floor. Fronts carry the
word alone in Atkinson Hyperlegible; backs carry the definition and the example in Source Serif 4. The
sheet is type, rules and whitespace — no image, logo or decorative asset — and a face that fails to load
fails the run rather than falling back to a system font.

`--preview <n>` renders one card as a PNG at its print cell, which is how `vocab-restyle` checks the
worst-looking card before committing to a full render.

## 📚 The knowledge behind the cards

There is no prose in a deck. Every string is quoted from a source that already existed, and the chain
that carries it is short enough to check by hand.

**The dump.** One [kaikki.org](https://kaikki.org) Wiktextract extract, built from Wiktionary. The index
builder streams it into a SQLite file and records, per input, its path, sha256, byte length, licence,
attribution and the resolved build parameters — so a mislabelled archive is auditable after the fact.
The index itself is never committed.

**The sense.** One word usually has several senses and a card can hold one. The ranker routes by the
edition the band expects, drops grammatical-form redirections, stubs and proper names, applies a content
floor at the school bands, and picks the sense whose example is card-ready. It is a proposal engine and
says so: `scoring.grade_signal` is `"none"`, the term measures whether a sense has a clean sentence that
contains the headword, and on the project's index it separates 21.3% of rankable words and ties the other
78.7%, where input order decides. A tie is recorded on the card, not smoothed away.

**The example.** In order: a sentence attached to that sense in the dump, then Tatoeba's CC0 export, then
Open English WordNet 2026. If none of the three has one, the card is marked `needs_agent_draft` and the
gap is visible. Sentences are matched to a word by exact casefolded token, with no stemming.

**The seal.** A canonical SHA-256 over the ten fields that decide what a printed card says and credits.
Sealing requires a `validate.py` run that ran and exited 0 — fail-closed, so a crash or a timeout refuses
it just as an invalid deck does.

**The licence.** Wiktionary text is CC BY-SA 4.0 by provenance, so the decks and the sheets derived from
it are too, and every sheet's colophon carries the full licence URL and exactly the credits its own
provenance calls for — a deck with no OEWN example credits no OEWN. [DATA_ATTRIBUTION.md](DATA_ATTRIBUTION.md)
names every source with the check behind each statement about it.

### What this does not claim

Named here rather than left to be found:

- **The budget says "this fits the cell", not "this is k-2 language".** A 200-character k-2 gloss in two
  sentences passes. The rule is a printing guarantee.
- **The seal does not enforce the budget.** Measured: `approval_hash.py --write` seals two-word
  definitions and exits 0. The order — lint, then seal — is a discipline of the chain, not a property of
  the seal.
- **The guarantee is soundness, not completeness.** The minimum paired total is attained at an empty
  example, so the fit gate remains the only absolute physical gate.
- **Twenty of the twenty-five legal grid and type-scale pairs have no measured budget** and are refused
  with `budget_unmeasured` rather than left ungated. The guarantee is Letter-only.
- **Two reporting gaps.** The sentence counter misses a terminator that a closing quote follows, and
  `split.floors` does not disclose the definition minimum.
- **The content floor is a floor, not a content clearance.** It flags a candidate whose first gloss
  carries one of 63 project-authored words at the school bands. It is not a review, and it changes
  nothing about the seal.
- **The words that ship with visible defects ship on purpose.** Each deck's README names them.

## 🧱 Repository layout

```
.claude-plugin/          marketplace manifest
plugins/vocabcard/
  .claude-plugin/        plugin manifest and icon
  skills/
    vocab-core/          the shared engine: deck schema, scripts, templates, fonts,
                         content floor, capacity curve, word lists, six starter decks
    vocab-new/           intake
    vocab-fetch/         words to cards
    vocab-draft/         weekly approval rounds and the seal
    vocab-review/        validate, then lint
    vocab-render/        the duplex sheet
    vocab-restyle/       the print block
tests/                   unit tests and the contract cases
docs/                    extending guides, the hand-edit guide, per-version handoffs
media/                   icons, banners and the six sample sheets
missions/                mission and slice records
spec/                    the compiled specification
lore/                    decision and fact records
CHANGELOG.md             what changed, version by version, with evidence
DATA_ATTRIBUTION.md      every source, and the check behind each claim about it
```

`docs/`, `missions/`, `spec/`, `lore/`, `tests/` and `.agents/` never ship inside the plugin.

## 🔧 Developer setup

```sh
uv sync
uv run pytest tests
uv run ruff check .
uv run ruff format --check .
```

The suite is 233 passing and 1 skipped on a machine with a cached Chromium. The skipped case is the
real-index test, which skips unless an index is configured; to make a missing index a failure instead:

```sh
VOCABCARD_PROOF=1 VOCABCARD_INDEX=.cache/index.sqlite uv run pytest tests/test_fetch_word.py
```

The renderer suite needs a locally cached Chromium and the bundled faces, and fails rather than skips
where the browser is missing. Its measured numbers are pinned to the browser build and font digests
recorded in the fit report, so a different engine measures different values.

Useful single commands:

```sh
uv run python plugins/vocabcard/skills/vocab-core/scripts/validate.py deck.yaml
uv run python plugins/vocabcard/skills/vocab-core/scripts/lint.py deck.yaml
uv run python plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py deck.yaml --write
uv run python plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py --word plant --db .cache/index.sqlite
```

Every licence obligation is tracked with [REUSE](https://reuse.software/) against `REUSE.toml` and
`LICENSES/`.

## ✨ Features

### The plugin scaffold, REUSE licensing and the deck schema (v0.1.0)

A marketplace and plugin manifest, an SPDX licence and copyright line on every tracked file, a
`deck.schema.json`, and `validate.py`, which exits 1 with one `<json-path>: <message>` line per failure.

### The offline lexical index and the lookup that reads it (v0.2.0)

`index_kaikki.py` streams one dump into SQLite, optionally folding in Tatoeba CC0 and OEWN 2026
sentences; `fetch_word.py` opens that index read-only and prints one document per word, with
`needs_agent_draft: true` rather than an invented example.

### Sense selection, the linter and the seal (v0.3.0)

`disambiguate.py` proposes one sense and records its margin, its tie and every exclusion; `lint.py` asks
the questions the schema cannot; `approval_hash.py` seals the ten fields a printed card is built from.

### The duplex renderer and the fit gate (v0.4.0)

`render_duplex.py` writes the PDF, a self-contained HTML and `fit_report.json`, measures every card, and
fails a run whose card would be clipped or whose colophon ink sits under the clearance floor — proved by
making it fail.

### Seven skills, one path (v0.5.0)

`vocab-core` is a reference, and the other six are steps: each reads one artefact, calls named scripts,
refuses what the product refuses and names exactly one successor.

### The text budget and the six starter decks (v0.6.0)

Four tests in `lint.py` plus one shared per-band maximum in characters, gating **before** the seal; and
six decks, 196 cards, every one a source text with `modified: false` and every one sealed.

## 🗺️ Roadmap

### Built

- v0.1.0: Repo Scaffold, REUSE Licensing & Deck Schema
- v0.2.0: Kaikki.org Indexer & Fallback Ingestion
- v0.3.0: Grade-Level Disambiguation, Linter & Approval Hash
- v0.4.0: Duplex PDF Renderer & Fit Reporting
- v0.5.0: Claude Code Plugin Skills Chain
- v0.6.0: Starter Grade-Band Example Decks

### Planned

- v1.0.0: Production Release & CI Integration

Every version through v0.6.0 is released and tagged. v0.6.0 was tagged with the v0.5.0 librarian report
committed inside it. **After v0.6.0 nothing ships until TJ says so**: the versions between 0.6.0 and
1.0.0 are TJ's to define, and v1.0.0 is not assumed to be next. The detail behind each line is in
[CHANGELOG.md](CHANGELOG.md), and the file itself in [docs/ROADMAP.md](docs/ROADMAP.md).

## ❗ Disclaimers

1. These are vocabulary cards, not a curriculum, a reading programme or a test-preparation product. No
   deck is claimed to improve any outcome.
2. Definitions and examples are quoted from Wiktionary by way of kaikki.org. A quoted sense can be
   awkward, dated, or plainly wrong — that is the source, not a transcription error, and each deck's
   README says which cards carry a defect it could not fix.
3. The text budget guarantees that a card fits its cell. It says nothing about whether the words suit
   the reader.
4. Check the sheet against your own printer before running a class set. The fit report is evidence, not a
   promise about your hardware.
5. This project isn't affiliated with or endorsed by Anthropic.

## 📄 License

MIT for code, skills, schemas, templates and documentation. Data carries the licence of its source, and
[DATA_ATTRIBUTION.md](DATA_ATTRIBUTION.md) names each one with the check behind the statement:

- **Wiktionary text, and the kaikki.org Wiktextract extract derived from it**: CC BY-SA 4.0, by
  provenance with attribution. Decks and the sheets rendered from them carry CC BY-SA 4.0, which is why
  `media/examples/` is annotated separately from the rest of `media/`.
- **Open English WordNet 2026**: CC BY 4.0, attributed to both the Open English WordNet team and
  Princeton WordNet.
- **Tatoeba sentences (CC0 export)**: CC0 1.0, with courtesy credit.
- **Norm tables**: none are shipped or read. Two candidate tables were dropped because their licence
  could not be established.
- **Bundled fonts**: SIL OFL 1.1, each family with its `OFL.txt` beside the binaries.

Every licence used is recorded in `LICENSES/`, with obligations tracked by [REUSE](https://reuse.software/).
