<!--
README standard. `python3 .agents/scripts/hyper_readme.py check` reads this file.
v0.1.0 and v0.2.0 are dated in CHANGELOG.md (`## [0.1.0] - 2026-12-31`, `## [0.2.0] -
2026-12-31`) and both are tagged. v0.3.0 is built and every slice is audited PASS, but its
CHANGELOG section is deliberately undated and no tag exists yet, so the check reports the v0.3.0
Built entry as not a released version until the release commit dates the section.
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
- A deterministic sense ranker that proposes one sense per word and records its margin and any tie, a deck linter, and a ten-field approval seal (v0.3.0).
<!-- /hacf:pitch -->

<p align="center">
    <a href="https://github.com/Mustard-Works/vocabcard/commits/main"><img src="https://img.shields.io/badge/built-v0.3.0-blue" alt="Built"/></a>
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

Printing is still ahead: the renderer that turns a deck into a duplex PDF — word-only fronts, backs mirrored
on the long edge, dashed scissor lines and a fit report per page — is v0.4.0.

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

## 📚 Core Architecture

A deck is a YAML file validated against `deck.schema.json`. Two layers sit beside that contract: the
lexical index and the lookup that reads it.

The index is one SQLite file (`PRAGMA user_version = 1`) with a `sources` row per input, a `words` set for
sentence association, one `senses` row per gloss-bearing sense, and an `examples` table built from the
optional supplements. Each `sources` row records the input's path, sha256, byte length, licence, attribution
and the resolved build parameters, so a mislabelled archive is auditable after the fact.

`fetch_word.py` opens that file `mode=ro` and returns candidates in deterministic document order — never a
ranking. `disambiguate.py` reads that document and proposes one sense, recording its score, margin, tie flag
and every exclusion; it applies no grade signal and the document says so. `approval_hash.py` seals the ten
card fields a printed card is built from, and `lint.py` checks the seal, the provenance, the licences and
each week's page arithmetic. Rendering and the plugin skills chain are later versions.

Grade bands set the grid and the weekly word count: k-2 2x2 and 4 words, 3-5 2x3 and 6, 6-8 and 9-12 2x4
and 8, college 2x5 and 10, gre 2x6 and 12. US Letter is the default paper size; A4 is available.

## 📂 Directory Structure

- `plugins/vocabcard/` - the plugin: its manifest, `skills/vocab-core/` (the deck schema, the six scripts, the content list under `data/`, and the bundled fonts) and its licence annotations.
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
uv run ruff check .
uv run ruff format --check .
```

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

### Planned
- v0.4.0: Duplex PDF Renderer & Fit Reporting
- v0.5.0: Claude Code Plugin Skills Chain
- v0.6.0: Starter Grade-Band Example Decks
- v1.0.0: Production Release & CI Integration

v0.2.0 was released on 2026-12-31 and is tagged `v0.2.0`. v0.3.0's work is built and audited, but its
CHANGELOG section is not yet dated and no tag exists; the release commit dates it.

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
