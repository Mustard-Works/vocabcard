# Changelog

All notable changes to this project are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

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
