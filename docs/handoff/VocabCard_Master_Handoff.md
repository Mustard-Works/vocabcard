# VocabCard Master Handoff Specification

## Executive Summary & Mission

VocabCard is an MIT-licensed Claude Code plugin repository modeled directly on Eta-Partners/tuckcard. It enables users to clone the repository, install the plugin in Claude Code, and generate printable, two-sided vocabulary flashcards for K-2, 3-5, 6-8, 9-12, College, and GRE grade bands, as well as custom user-supplied word lists.

Core deliverables:
- YAML-first deck model (deck.yaml) validated via jsonschema and ruamel.yaml.
- Offline-first lexical sourcing from pre-parsed kaikki.org Wiktextract JSONL dumps, with Tatoeba CC0 and Open English WordNet 2026 (CC-BY 4.0) fallbacks, plus explicit agent-drafted synthetic age-appropriate examples flagged as example_source: agent_draft.
- Python 3.9+ rendering pipeline using Playwright and Pillow (matching Tuckcard) to output duplex-ready PDFs with word-only fronts, horizontally mirrored definition + example backs for flip-on-long-edge printing, dashed single-stroke scissor cut lines, fit reports, and CC-BY-SA 4.0 attribution footers or credit cards.
- One double-sided sheet equals one week of vocabulary study, with grade-scaled default grids (2x2 for K-2, 2x3 for 3-5, 2x4 for 6-8 and 9-12, 2x5 for College, 2x6 for GRE) and configurable US Letter (default) or A4 paper sizes.

## Hard Engineering, Licensing & Clean-Room Constraints

1. Code License Separation: All Python scripts, skills, templates, schemas, tests, and documentation are licensed under the MIT License.
2. Data License Hygiene: Enforce FSFE REUSE 3.2/3.3 using REUSE.toml and a root LICENSES/ directory containing MIT.txt, CC-BY-SA-4.0.txt, CC-BY-4.0.txt, and CC0-1.0.txt. Keep Wiktionary-derived decks and PDFs cleanly segregated under CC-BY-SA 4.0.
3. Prohibited Dependencies: Do not bundle GPL, AGPL, or LGPL libraries or datasets (specifically exclude GCIDE v0.54). Do not bundle proprietary prep lists (Barron's, Magoosh, Manhattan Prep, Princeton Review, PrepScholar, Oxford 5k). Never reference newgeneralservicelist.org; use newgeneralservicelist.com only.
4. No Live Bulk Scraping: Never call en.wiktionary.org live APIs for batch deck builds due to March-April 2026 global Wikimedia rate limits (10 req/min unidentified, HTTP 403 on default User-Agents). Reserve live REST calls strictly for ad-hoc single-word verification.
5. Runtime Floor: Python 3.9+ for core validation (jsonschema, ruamel.yaml, pytest). Rendering requires Pillow and Playwright (pinned in requirements-dev.txt).
6. Bundled Fonts: Every bundled font family must ship its font file and SIL Open Font License 1.1 text file.
7. Tuckcard Parity: Use YAML decks (no JSON deck form), approval hashes on human-signed cards, fit reports per render, and a parity check across layouts, presets, and themes.

## Repository Directory Tree

    VocabCard/
    |-- .claude-plugin/
    |   `-- marketplace.json
    |-- .github/
    |   `-- workflows/
    |       `-- ci.yml
    |-- LICENSES/
    |   |-- CC-BY-4.0.txt
    |   |-- CC-BY-SA-4.0.txt
    |   |-- CC0-1.0.txt
    |   `-- MIT.txt
    |-- LICENSE
    |-- REUSE.toml
    |-- DATA_ATTRIBUTION.md
    |-- THIRD_PARTY.md
    |-- SPEC.md
    |-- DECISIONS.md
    |-- CHANGELOG.md
    |-- requirements.txt
    |-- requirements-dev.txt
    |-- plugins/
    |   `-- vocabcard/
    |       |-- .claude-plugin/
    |       |   |-- plugin.json
    |       |   `-- icon.png
    |       `-- skills/
    |           |-- vocab-core/
    |           |   |-- SKILL.md
    |           |   |-- schemas/
    |           |   |   `-- deck.schema.json
    |           |   |-- scripts/
    |           |   |   |-- index_kaikki.py
    |           |   |   |-- fetch_word.py
    |           |   |   |-- disambiguate.py
    |           |   |   |-- validate.py
    |           |   |   |-- lint.py
    |           |   |   |-- approval_hash.py
    |           |   |   `-- render_duplex.py
    |           |   |-- templates/
    |           |   |   |-- card_sheet.html
    |           |   |   `-- styles.css
    |           |   |-- fonts/
    |           |   |-- wordlists/
    |           |   |   |-- vocabcard-example-decks.yaml
    |           |   |   `-- vocabcard-example-seed-lists.json
    |           |   `-- examples/
    |           |       |-- k-2/deck.yaml
    |           |       |-- 3-5/deck.yaml
    |           |       |-- 6-8/deck.yaml
    |           |       |-- 9-12/deck.yaml
    |           |       |-- college/deck.yaml
    |           |       `-- gre/deck.yaml
    |           |-- vocab-new/SKILL.md
    |           |-- vocab-fetch/SKILL.md
    |           |-- vocab-draft/SKILL.md
    |           |-- vocab-review/SKILL.md
    |           |-- vocab-render/SKILL.md
    |           `-- vocab-restyle/SKILL.md
    |-- docs/
    |   `-- handoff/
    `-- tests/
        |-- test_schema.py
        |-- test_disambiguate.py
        |-- test_lint.py
        |-- test_approval_hash.py
        `-- test_render_duplex.py

## Version Roadmap

| Version | Focus | Primary Deliverable | Gate |
| :--- | :--- | :--- | :--- |
| v0.1.0 | Repo Scaffold, REUSE Licensing & Schema | Manifests, REUSE.toml, LICENSES/, deck.schema.json, validate.py | reuse lint + pytest pass |
| v0.2.0 | Kaikki.org Indexer & Fallback Ingestion | index_kaikki.py, fetch_word.py (Simple/Full Wiktionary, Tatoeba CC0, OEWN 2026) | 20-word query test passes |
| v0.3.0 | Grade-Level Disambiguation & Linter | disambiguate.py, lint.py, approval_hash.py | Zero false-pass on bad provenance |
| v0.4.0 | Duplex PDF Renderer & Fit Reporting | render_duplex.py (Letter/A4, 2x2 to 2x6, mirrored backs, CC-BY-SA footer) | Parity check + PDF fit report |
| v0.5.0 | Claude Code Plugin Skills Chain | 7 SKILL.md files (vocab-core through vocab-restyle) | Plugin manifest parses cleanly |
| v0.6.0 | Starter Grade-Band Example Decks | k-2, 3-5, 6-8, 9-12, college, gre lint-clean deck.yaml files | All 6 decks lint-clean |
| v1.0.0 | Production Release & CI Integration | Full CI workflow, THIRD_PARTY.md, README.md, release tag | Full test suite + print test pass |

## Living Master Plan Template

Refer to VocabCard_Living_Master_Plan.md included in this archive for the active source of truth across sessions.
