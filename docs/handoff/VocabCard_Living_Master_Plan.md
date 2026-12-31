# VocabCard_Living_Master_Plan.md

## Project Objectives
- Build an open-source, MIT-licensed Claude Code plugin repository (VocabCard, modeled on Eta-Partners/tuckcard) that generates printable two-sided vocabulary flashcards.
- Support curated vocabulary decks across grade bands (k-2, 3-5, 6-8, 9-12, college, gre), plus an intake workflow for custom word lists.
- Retrieve spelling, part of speech, definitions, and example sentences using pre-parsed kaikki.org Wiktextract JSONL dumps as primary source, with Open English WordNet 2026 (CC-BY 4.0) and Tatoeba CC0 (sentences_CC0.tar.bz2) as fallbacks, and agent-drafted synthetic age-appropriate examples flagged as example_source: agent_draft.
- Output duplex-ready printable PDFs with word-only fronts and horizontally mirrored definition + example backs for flip-on-long-edge printing and scissor cutting.
- Default to one double-sided sheet per week, with grade-scaled grids: k-2 (2x2, 4/wk), 3-5 (2x3, 6/wk), 6-8 and 9-12 (2x4, 8/wk), college (2x5, 10/wk), gre (2x6, 12/wk). Support US Letter (default) and A4.

## Current Hypotheses & Architecture
- Plugin layout mirrors Tuckcard: .claude-plugin/ marketplace manifest, plugins/vocabcard/.claude-plugin/ plugin manifest, and 7 chained skills (vocab-core, vocab-new, vocab-fetch, vocab-draft, vocab-review, vocab-render, vocab-restyle).
- Data model: YAML (deck.yaml) validated by jsonschema and ruamel.yaml with per-card approval hashes and nested provenance metadata.
- Rendering engine: Python 3.9+ with Pillow and Playwright (HTML/CSS to PDF/PNG with fit reports and parity checks).
- Licensing split: MIT for code/skills/docs/schemas/renderers; SIL OFL 1.1 for bundled fonts; CC-BY-SA 4.0 for Wiktionary-derived decks and PDFs; enforced by REUSE.toml (FSFE REUSE 3.2/3.3).

## Actionable Steps
1. v0.1.0: Create repo scaffold, plugin manifests, REUSE.toml, LICENSES/, DATA_ATTRIBUTION.md, deck.schema.json, and validate.py.
2. v0.2.0: Build index_kaikki.py and fetch_word.py supporting Simple English Wiktionary (k-5), full English Wiktionary, Tatoeba CC0, and OEWN 2026.
3. v0.3.0: Implement grade-level sense disambiguation, lint.py, and approval_hash.py.
4. v0.4.0: Build render_duplex.py with US Letter/A4, 2x2 through 2x6 grids, mirrored backs, dashed cut lines, fit reports, and CC-BY-SA footer.
5. v0.5.0: Author all 7 SKILL.md files matching Tuckcard conventions.
6. v0.6.0: Populate and lint all 6 starter grade-band decks (196 total words across k-2 to gre).
7. v1.0.0: Finalize CI workflow, THIRD_PARTY.md, README.md, and verify physical duplex print alignment.

## Known Constraints & Open Questions
- Constraint: Codebase is MIT; Wiktionary-derived data is CC-BY-SA 4.0; no GPL/AGPL/LGPL dependencies (no GCIDE v0.54).
- Constraint: Never bundle proprietary prep lists (Barron's, Magoosh, Manhattan Prep, Princeton Review, PrepScholar, Oxford 5k) or use newgeneralservicelist.org.
- Constraint: Python 3.9 floor, ruamel.yaml + jsonschema core, Pillow + Playwright rendering.
- Resolved: Synthetic age-appropriate example sentences allowed when flagged example_source: agent_draft.
- Resolved: Example decks organized by grade band (k-2, 3-5, 6-8, 9-12, college, gre).
- Open item: Optionally deduplicate minor cross-band overlaps (empirical, cogent, corroborate) in v0.6.0.

## The Graveyard
- Typst PDF rendering engine: Proposed 2026-12-30, discarded 2026-12-30. Replaced by Playwright + Pillow to match Tuckcard.
- JSON deck format (decks/*.json): Proposed 2026-12-30, discarded 2026-12-30. Replaced by YAML (deck.yaml) to match Tuckcard.
- Live Wikimedia REST/Action API for bulk builds: Proposed 2026-12-30, discarded 2026-12-30. Global 2026 rate limits (10 req/min unidentified, HTTP 403 default UA) make bulk dumps required.
- GCIDE v0.54 fallback dictionary: Proposed 2026-12-30, discarded 2026-12-30. GPL-3.0-or-later copyleft and archaic definitions add friction vs OEWN 2026 (CC-BY 4.0) and Tatoeba CC0.

## Custom Commands
- None registered yet.

## Change Log
- 2026-12-30: Initialized VocabCard plan, aligned to Tuckcard stack, integrated Deep Research findings, generated 196-word starter seed YAML/JSON files, and packaged v0.1.0-v1.0.0 HACF handoff suite.
