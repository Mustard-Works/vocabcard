# Roadmap

VocabCard is built in versioned milestones. `## Built` records what a version actually ships;
`## Planned` records what a version is meant to ship. A version moves from Planned to Built when
its work is merged, not when its draft is written.

## Built

- v0.1.0: Repo Scaffold, REUSE Licensing & Deck Schema
- v0.2.0: Kaikki.org Indexer & Fallback Ingestion
  What shipped: `index_kaikki.py` streams one kaikki.org Wiktextract dump into a local SQLite
  index of gloss-bearing senses, with optional Tatoeba CC0 and OEWN 2026 supplement readers, an
  operator denylist and an explicit `--download <kaikki|tatoeba|oewn>` mode; `fetch_word.py` opens
  that index read-only and prints one JSON document per word with definition and example
  provenance or `needs_agent_draft: true`; `tests/test_fetch_word.py` carries the contract cases
  and the fail-closed real-index gate. All seven slices are audited PASS. Code-complete but not
  dated or tagged: the release date is the owner's call.

## Planned

- v0.3.0: Grade-Level Disambiguation, Linter & Approval Hash
- v0.4.0: Duplex PDF Renderer & Fit Reporting
- v0.5.0: Claude Code Plugin Skills Chain
- v0.6.0: Starter Grade-Band Example Decks
- v1.0.0: Production Release & CI Integration
