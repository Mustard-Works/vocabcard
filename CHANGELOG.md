# Changelog

All notable changes to this project are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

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
