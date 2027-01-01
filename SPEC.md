---
intent: "VocabCard is an MIT-licensed Claude Code plugin that generates printable two-sided vocabulary flashcards for K-2 through GRE grade bands and custom word lists from an offline, licence-clean lexical pipeline."
hacf_schema: 1
hacf_type: SystemOfRecord
hacf_updated: "2026-12-31"
---

# Project - VocabCard

## Intent

VocabCard is an MIT-licensed Claude Code plugin repository, modeled on Eta-Partners/tuckcard, that generates printable two-sided vocabulary flashcards for the K-2, 3-5, 6-8, 9-12, College and GRE grade bands and for custom user-supplied word lists, from an offline, licence-clean lexical pipeline.

## 1. Introduction & Goals

**Baseline status, 2026-12-30.** This repository contains **no application code**. What exists is the Hypergraph Agentic Coding Framework install (v0.6.20), the OpenRig project and workspace manifests, an empty lore graph and an empty ledger, the installer's SPEC.md template (now replaced by this document), and the handoff suite in `docs/handoff/` (9 Markdown documents, 397 lines). Everything the product is meant to do is **planned**, and is marked "planned" wherever it appears below.

**Problem (as stated in the handoff).** Learners and teachers need printed, two-sided vocabulary flashcards by grade band. Producing them by hand means retyping definitions and example sentences, judging age-appropriateness by feel, and fighting duplex printers whose back pages appear mirrored. Existing sources carry mixed licences and some are copyleft or proprietary.

**Solution overview (planned).** A Claude Code plugin repository whose skills walk a user from intake to a printable PDF: a YAML deck (`deck.yaml`) validated against a JSON Schema, lexical data pulled offline from pre-parsed kaikki.org Wiktextract JSONL dumps with Tatoeba CC0 and Open English WordNet 2026 fallbacks, deterministic grade-level sense ranking, a human sign-off pass that writes SHA-256 approval hashes, and a Playwright + Pillow renderer that emits duplex-ready PDFs with horizontally mirrored backs, dashed cut lines, a fit report and a CC-BY-SA attribution footer. One double-sided sheet equals one week of study, with grade-scaled grids.

**Audience.** English-language teachers and tutors, parents of K-12 students, self-study learners preparing for College and GRE vocabulary, and Claude Code users who want the workflow inside their editor.

**Delivered value today.** None of the pipeline is implemented. The repository's current value is the written plan: mission, constraints, directory tree, data model, per-version deliverables and acceptance gates.

## 2. Confidence Mandate

**Confidence in the documented requirements: 8 of 10.** The scope, licence split, data model and rendering rules are stated precisely enough to plan against. The gaps are listed below and are open, not guessed at.

Settled (from the handoff and the living master plan):

- Code, skills, templates, schemas, tests and docs are MIT. Wiktionary-derived data is CC-BY-SA 4.0. Bundled fonts are SIL OFL 1.1 with their licence text.
- Deck format is YAML (`deck.yaml`), validated with `jsonschema` and `ruamel.yaml`. There is no JSON deck format.
- Renderer is Python with Playwright (Chromium, HTML/CSS to PDF) and Pillow. There is no Typst renderer.
- Grade bands and default grids are fixed: k-2 2x2, 3-5 2x3, 6-8 2x4, 9-12 2x4, college 2x5, gre 2x6; US Letter default, A4 supported.
- Lexical sourcing is offline-first from kaikki.org dumps; live Wikimedia APIs are reserved for ad-hoc single-word checks.
- Synthetic examples are allowed when flagged `example_source: agent_draft`.

Still open:

- The Python runtime floor is stated as 3.9+ in the handoff but 3.10+ in `.agents/rules/python.md` (see section 3, "Open conflicts").
- The dependency manager is stated as `requirements.txt`/`requirements-dev.txt` in the handoff but `uv` with `pyproject.toml`/`uv.lock` in `.agents/rules/package-management.md`.
- Which fonts ship, and therefore which OFL texts are bundled, is not decided.
- Whether the optional psycholinguistic norm tables ship, and on what licence terms for SUBTLEX-US, is not decided.
- Cross-band duplicate words (empirical, cogent, corroborate) may be deduplicated in v0.6.0 or left in place.
- The upstream tuckcard repository's licence has not been recorded in this project, so "Tuckcard parity" is currently defined only by this handoff.

## 3. Scope

**In scope (planned, v0.1.0 through v1.0.0):**

- v0.1.0: plugin manifests, dual-licence scaffold (REUSE.toml, LICENSES/), `deck.schema.json`, `validate.py`, `tests/test_schema.py`.
- v0.2.0: `index_kaikki.py` (JSONL to SQLite index) and `fetch_word.py` (provenance-carrying lookup with Tatoeba and OEWN fallbacks).
- v0.3.0: `disambiguate.py` (grade-aware sense ranking), `lint.py`, `approval_hash.py`.
- v0.4.0: `render_duplex.py`, `card_sheet.html`, `styles.css`, fit report, CC-BY-SA footer.
- v0.5.0: the 7-skill chain (`vocab-core`, `vocab-new`, `vocab-fetch`, `vocab-draft`, `vocab-review`, `vocab-render`, `vocab-restyle`).
- v0.6.0: six starter grade-band example decks, 196 words total, lint-clean.
- v1.0.0: CI workflow, `THIRD_PARTY.md`, `README.md`, `CHANGELOG.md`, release tag, physical duplex print verification.

**Out of scope:**

- GPL, AGPL or LGPL libraries or datasets, including GCIDE v0.54.
- Proprietary prep lists: Barron's, Magoosh, Manhattan Prep, Princeton Review, PrepScholar, Oxford 5k.
- Any reference to `newgeneralservicelist.org` (the `.com` spelling is the only permitted one).
- Live bulk Wikimedia scraping for batch builds; Wikimedia rate limits and default-User-Agent blocks make dumps mandatory.
- A JSON deck format; a Typst renderer; vendoring wiktextract as a dependency.
- Any `missions/` content, mission or slice in the baseline run: mission creation belongs to resolve.

**Open conflicts recorded, not resolved here:**

- Python floor: handoff says 3.9+; `.agents/rules/python.md` says 3.10+.
- Dependency management: handoff says `requirements.txt` + `requirements-dev.txt`; `package-management.md` mandates `uv`/`pyproject.toml`.

## 4. User Stories (Atomic)

All stories are **planned**. None is implemented.

| ID | User Story | Acceptance Criteria | Priority |
|---|---|---|---|
| US-001 | As a repository maintainer, I want the plugin manifests and REUSE licence scaffold to exist so the repository is legally and structurally publishable. | Both manifests parse as JSON; `reuse lint` reports zero unlicensed or ambiguous files; LICENSES/ holds MIT, CC-BY-SA-4.0, CC-BY-4.0 and CC0-1.0 texts. | P0 |
| US-002 | As a deck author, I want an invalid `deck.yaml` rejected with a structured error so I learn what to fix. | `validate.py <deck>` exits 0 on a valid deck and 1 with a path/message on each negative case (missing provenance, invalid grid, invalid `example_source`). | P0 |
| US-003 | As a deck author, I want an offline dictionary index so deck builds do not depend on live Wiktionary access. | `index_kaikki.py` builds a SQLite index from a JSONL dump with word, edition, pos, glosses, tags, examples and dump date; a 20-word query spanning k-2 to gre returns records carrying source, dump date, URL and licence. | P0 |
| US-004 | As a deck author, I want a fallback chain when a word has no usable example. | Lookup order is dump example, Tatoeba CC0, OEWN 2026, then `needs_agent_draft: true`; each returned example carries its source and licence. | P0 |
| US-005 | As a teacher, I want senses ranked for the grade band so a K-2 "plant" means the living organism, not the factory. | A polysemous test case ("plant") selects the organism sense for k-2; k-8 prefers depth-1 glosses; k-12 excludes obsolete, archaic, rare, vulgar, slang and dialectal tags. | P1 |
| US-006 | As a reviewer, I want an approved card's text to be tamper-evident. | `approval_hash.py` computes a canonical SHA-256 over word, part of speech, definition, example sentence and example source; a one-character edit makes `lint.py` exit non-zero. | P0 |
| US-007 | As a teacher, I want a duplex-ready PDF whose backs align when printed flip-on-long-edge. | Front row `[c1, c2]` renders as back row `[c2, c1]` on every row; even page counts for all five grids on Letter and A4; inner padding of at least 0.18 in per cell. | P0 |
| US-008 | As a user, I want to know before printing whether text overflows a card. | `fit_report.json` records each card's overflow in pixels; pass requires zero across layouts, themes and page sizes. | P1 |
| US-009 | As a user, I want the licence obligations met on the printed sheet. | Each PDF sheet carries deck title, week, the CC-BY-SA 4.0 URL and credits for Wiktionary contributors, OEWN and Tatoeba as applicable. | P0 |
| US-010 | As a Claude Code user, I want a guided chain of skills from intake to PDF. | All 7 SKILL.md files have valid frontmatter and explicit next-skill handoffs; the plugin manifest lists all 7. | P1 |
| US-011 | As a self-study learner, I want starter decks by grade band to print immediately. | Six example decks lint and validate clean with zero errors and complete provenance and hashes. | P2 |
| US-012 | As a maintainer, I want CI to enforce the licence and test gates. | pytest passes on Python 3.9 and 3.12; manifests parse; `reuse lint` passes; every font directory holds a font file and an OFL license; no user decks outside `examples/`. | P1 |

## 5. Technical Specifications

### 5.1 What exists now

- **Framework install, HACF v0.6.20** (`.agents/`): skills, scripts, schemas, rules, config, memory. `AGENTS.md` and `CLAUDE.md` carry the framework mandates. `.agentignore` and `.claude/settings.json` carry the rendered read/edit firewall.
- **OpenRig manifests**: `project.yaml` (`schema: openrig.project/v0alpha1`) points `install.intent` at `SPEC.md`, declares no extra context or skills, and sets `missions.root: missions`. `workspace.yaml` is its four-line companion.
- **Lore**: `lore_hypergraph.yml` is `hacf.lore/v1` with empty counters and no nodes; `lore/MAP.md` lists no canon, proposed, stale or rejected nodes.
- **Ledger**: absent. `spec/compiled/` is empty, so no component graph and no measurable blast radius exist yet.
- **Workbench**: `spec/active/`, `spec/archive/` and `spec/process/` are empty; `tests/integration`, `tests/fixtures` and `tests/candidate_outputs` are placeholder-only (`.gitkeep`); there is no `tests/unit` directory yet.
- **Handoff suite** (`docs/handoff/`): `VocabCard_Master_Handoff.md`, `VocabCard_Living_Master_Plan.md`, and version briefs `v0.1.0.md` … `v1.0.0.md`.
- **No application code**: no `plugins/`, no `LICENSES/`, no `REUSE.toml`, no `requirements*.txt`, no `pyproject.toml`, no `README.md`, no `CI` workflow.

### 5.2 Planned repository layout

```
VocabCard/
|-- .claude-plugin/marketplace.json
|-- .github/workflows/ci.yml
|-- LICENSES/{MIT,CC-BY-SA-4.0,CC-BY-4.0,CC0-1.0}.txt
|-- LICENSE  REUSE.toml  DATA_ATTRIBUTION.md  THIRD_PARTY.md
|-- requirements.txt  requirements-dev.txt   (see 4.3 conflict)
|-- plugins/vocabcard/
|   |-- .claude-plugin/{plugin.json,icon.png}
|   `-- skills/
|       |-- vocab-core/{SKILL.md,schemas/deck.schema.json,scripts/,templates/,fonts/,wordlists/,examples/}
|       |   `-- scripts/: index_kaikki.py fetch_word.py disambiguate.py validate.py
|       |                lint.py approval_hash.py render_duplex.py
|       `-- vocab-{new,fetch,draft,review,render,restyle}/SKILL.md
`-- tests/{test_schema.py,test_fetch_word.py,test_disambiguate.py,test_lint.py,
           test_approval_hash.py,test_render_duplex.py}
```

### 5.3 Data contracts (planned)

`deck.yaml` top level: `grade_band` (enum k-2, 3-5, 6-8, 9-12, college, gre, custom), `title` (non-empty string), `description`, `print` (`page_size`: letter|a4; `grid`: 2x2|2x3|2x4|2x5|2x6; `cards_per_page`: 4–12; `type_scale`: extra-large|large|standard|compact-medium|compact; `theme`: color|dark|mono), `source_policy` (`primary_wordlist`, `license`, `dictionary_source`, `allow_agent_draft_examples`) and `cards`.

Card object: `n` (integer ≥ 1, unique per deck), `week` (integer ≥ 1), `word` (non-empty), `part_of_speech`, `definition` (non-empty), `example_sentence` (non-empty), `approval_hash` (null before sign-off, SHA-256 hex after), and `provenance` (`definition_source`, `definition_dump_date`, `definition_url`, `definition_license`, `example_source` in wiktionary|tatoeba-cc0|oewn-2026|agent_draft, `example_id` nullable, `example_license`, `modified`, `modifications`).

### 5.4 Script contracts (planned)

```
python3 .../scripts/validate.py <deck.yaml> [--schema <deck.schema.json>]
python3 .../scripts/index_kaikki.py --input <path.jsonl[.gz]> --edition <simple|full> \
        --dump-date <YYYY-MM-DD> --out <cache.sqlite>
```

`validate.py` exits 0 on a schema-valid deck, 1 with a structured error path on failure. The index schema is `word`, `source_edition` (`simple-enwiktionary`|`enwiktionary`), `pos`, `glosses_json`, `tags_json`, `examples_json`, `dump_date`.

### 5.5 Rendering rules (planned)

Page sizes: letter 8.5 x 11 in, a4 210 x 297 mm. Grids 2x2 through 2x6 as listed in section 3. Duplex rule: every front row `[left, right]` renders its back as `[right, left]` for flip-on-long-edge printing. Cell inner padding at least 0.18 in to absorb 1–3 mm registration skew. Single-stroke dashed cut lines between adjacent cells. Footer colophon carries deck title, week, the CC-BY-SA URL and applicable credits. `fit_report.json` records per-card overflow pixels and requires zero for a pass.

### 5.6 Dependencies (planned)

Core: `jsonschema`, `ruamel.yaml`, `pytest`, Python standard library (`json`, `sqlite3`, `gzip`, `tarfile`, `hashlib`, `re`, `math`). Rendering: `Pillow`, `Playwright` (Chromium). Optional norm tables, loaded only if present: Kuperman 2012 age-of-acquisition via NoRaRe (CC-BY 4.0), Brysbaert 2014 concreteness, SUBTLEX-US (licence not stated in the handoff — open). No GPL/AGPL/LGPL dependency.

### 5.7 Blast radius

Measured today: none. `hyper_ledger.py show` reports no ledger, so `impact` has no nodes to traverse. The first measurable graph arrives after v0.1.0 lands and `/hyper-discover` initialises `spec/compiled/architecture.yml`.

## 6. Negative Constraints

- **DO NOT** bundle GPL, AGPL or LGPL libraries or datasets; GCIDE v0.54 is excluded by name.
- **DO NOT** bundle proprietary prep lists (Barron's, Magoosh, Manhattan Prep, Princeton Review, PrepScholar, Oxford 5k).
- **DO NOT** reference `newgeneralservicelist.org`; the `.com` site is the only permitted spelling.
- **DO NOT** call live Wikimedia APIs for batch deck builds. Live REST calls are for ad-hoc single-word verification only, with a compliant User-Agent.
- **DO NOT** vendor wiktextract as a dependency; consume its JSONL output through the standard library.
- **DO NOT** add a JSON deck format, a Typst renderer, or a live-API bulk ingestion path. All three are in the graveyard (discarded 2026-12-30).
- **DO NOT** ship a bundled font family without its SIL OFL 1.1 licence text.
- **DO NOT** render an approved card differently from its approval hash without invalidating the hash.
- **DO NOT** place Wiktionary-derived decks or PDFs under the MIT licence; they are CC-BY-SA 4.0.
- **DO NOT** treat the roadmap as implemented state. Every item in sections 3–5 is planned until its version lands.

## 7. Risks & Mitigation

| Risk | Impact | Mitigation (planned) |
|---|---|---|
| Wikimedia rate limits / User-Agent blocks make live sourcing fail. | Deck builds stall or return 403s. | Offline JSONL dumps are the primary path; live calls restricted to single-word checks. |
| Licence drift (a GPL dataset or proprietary list enters the tree). | The repository becomes unpublishable as MIT/CC-BY-SA. | REUSE.toml with per-file licence metadata; `reuse lint` in CI; explicit prohibited-list constraint. |
| Licence-first rule blocks reading the upstream tuckcard repository. | "Tuckcard parity" has no verified reference. | Treat parity as defined by this handoff until the person confirms tuckcard's licence. |
| Printer registration skew misaligns mirrored backs. | Cut cards carry the wrong back. | 0.18 in inner padding; parity test on row mapping; physical Letter 2x4 test at 100% scale in v1.0.0. |
| Text overflow on dense cards (GRE, compact type). | Definitions clipped or unreadable. | Fit report with zero-overflow pass gate across layouts, themes and page sizes. |
| Python floor conflict (3.9 vs 3.10) splits CI and local runs. | CI green locally, red on Ubuntu 3.9, or the reverse. | Resolve the rule/handoff conflict before v0.1.0 CI is written. |
| Dependency-manager conflict (`requirements.txt` vs `uv`). | Two sources of truth, drifting locks. | Resolve before v0.1.0 pins dependencies. |
| Optional psycholinguistic tables carry unclear licences (SUBTLEX-US). | Sense ranking cannot ship the table. | Load only if present and licence-cleared; deterministic fallback when absent. |
| Playwright/Chromium unavailable in CI or on user machines. | No PDF output. | Core validation path stays pure Python; rendering is a separate dev requirement and CI job. |
| Agent-drafted examples are factually or developmentally wrong. | Bad teaching material reaches print. | `example_source: agent_draft` flag, human approval round and hash sign-off before render. |

## 8. Success Metrics

| Version | Metric | Threshold |
|---|---|---|
| v0.1.0 | `reuse lint` | zero unlicensed or ambiguous files |
| v0.1.0 | `pytest tests/test_schema.py` | 100% including negative cases |
| v0.1.0 | Both plugin manifests parse as JSON | both valid |
| v0.2.0 | 20-word query spanning k-2 to gre | every record carries source, dump date, URL, licence |
| v0.3.0 | Polysemous "plant" case for k-2 | organism sense chosen |
| v0.3.0 | One-character edit to an approved definition | `lint.py` exits non-zero |
| v0.4.0 | PDF output on 5 grids x 2 page sizes | valid even page counts, zero overflow in fit report |
| v0.4.0 | Front/back row mapping | `[c1,c2]` to `[c2,c1]` on every row |
| v0.5.0 | Skill chain | 7 valid SKILL.md files, all listed by the plugin manifest |
| v0.6.0 | Starter decks | 6 decks, 196 words, zero validate/lint errors, hashes present |
| v1.0.0 | CI | green on Python 3.9 and 3.12 |
| v1.0.0 | Physical duplex print | Letter 2x4 at 100% scale aligns within scissor tolerance |

## Current Core Value Loop

**Today: none executable.** No script, skill, schema or manifest in this repository produces a flashcard, a PDF or a validated deck. Running anything in the tree today yields framework tooling and documentation, not product output.

**Planned loop (not yet implemented).** A user installs the plugin in Claude Code, runs `vocab-new` to answer the intake questions (grade band, optional custom words, page size, grid, theme) and writes `deck.yaml`; `vocab-fetch` resolves each word against the local kaikki SQLite index with Tatoeba and OEWN fallbacks and attaches provenance; `vocab-draft` runs one-week approval rounds, selects age-appropriate senses and drafts flagged synthetic examples where needed; `vocab-review` runs `validate.py` and `lint.py`; `vocab-render` runs `render_duplex.py` and reports fit; the user prints double-sided, flip on long edge, at 100% scale, and cuts along the dashed lines.

## Existing Data Models

**Implemented: none.** The repository holds configuration and documentation only.

**Planned:**

- `deck.yaml` (see 5.3): deck-level print and source policy plus a `cards` array; each card carries its own provenance and an optional SHA-256 approval hash.
- SQLite dictionary index (see 5.4): one row per word/edition/POS sense group with glosses, tags, examples and dump date.
- `fit_report.json` (see 5.5): per-card bounding-box overflow for a render.
- Word lists: `vocabcard-example-decks.yaml` and `vocabcard-example-seed-lists.json` under `wordlists/`, planned for v0.6.0.

## Established Patterns

**In code: none**, because there is no code.

**Established in the repository as it stands:**

- The HACF toolchain governs process: specs are written through `hyper_scope.py`, the ledger has a single writer (`hyper_ledger.py`), and lore is proposed by agents and approved only by the person.
- `.agents/rules/` is always on: Python with full type hints, Google-style docstrings, `pathlib.Path` for paths, `ruff` strict linting, `pytest` with `tests/unit` and `tests/integration` conventions (the `tests/unit` directory does not exist yet), and Pydantic-style validation of all incoming data.
- Licence-first: no third-party code or data is read before its licence is confirmed safe; the handoff suite is this project's own material.
- OpenRig owns the run: `project.yaml` and `workspace.yaml` describe the workspace; seats hand work over through the queue, not conversation.
- Deterministic over probabilistic: dependencies and blast radius come from scripts, never from a model's guess.

## Identified Technical Debt

1. **No product code exists.** Every script, schema, manifest and test in the roadmap is unwritten; the v0.1.0 milestone is the first code.
2. **Python floor conflict.** `docs/handoff/` requires Python 3.9+ for core validation; `.agents/rules/python.md` requires 3.10+. One must win before dependencies are pinned.
3. **Dependency-manager conflict.** The handoff pins `requirements.txt` and `requirements-dev.txt`; `package-management.md` requires `uv` with `pyproject.toml` and `uv.lock`. Two lock models cannot both be the source of truth.
4. **Tuckcard parity is unverifiable from inside this repository.** The upstream repository's licence is not recorded, so its code cannot be read under the project's licence-first rule until the person confirms it.
5. **Rule files are still installer templates.** `.agents/rules/python.md` carries placeholder `[Project Name]` and an `# Example libraries` comment; they have not been specialised for VocabCard.
6. **No ledger and no component graph.** `/hyper-discover` has not run; blast-radius checks are impossible until v0.1.0 code exists.
7. **No lore.** Every binding decision currently lives only in `docs/handoff/` and this SPEC; none has been proposed or approved as a lore node.
8. **No git remote.** Nothing can be pushed until the person creates the repository and grants access.
9. **SUBTLEX-US licence is unstated** in the handoff although the table is named as an optional input.
10. **`SPEC.md` was the installer's unfilled template** until this baseline replaced it; it carried no project-specific statement.

## Product Context

VocabCard is a plugin for Claude Code, not a standalone application: the user installs it into their editor and the skills orchestrate local Python scripts. Its output is physical: a printable PDF that becomes cut paper flashcards.

It serves English vocabulary study across six grade bands plus custom lists. One double-sided sheet is one week's study, sized to the band: four cards for K-2 up to twelve for GRE. Fronts show the word only; backs show a definition and an example sentence, mirrored horizontally so that flipping the sheet along its long edge puts each back behind its front.

The product is open source and licence-layered: MIT for code, skills, schemas and templates; CC-BY-SA 4.0 for Wiktionary-derived decks and the PDFs that carry them; SIL OFL 1.1 for any bundled font. Every rendered sheet must carry attribution to Wiktionary contributors, Open English WordNet and Tatoeba as applicable. The README must state that VocabCard is not affiliated with Anthropic.

The data path is deliberately offline: pre-parsed kaikki.org Wiktextract JSONL dumps are indexed locally, with Tatoeba CC0 and Open English WordNet 2026 as example fallbacks, and agent-drafted synthetic examples permitted only when flagged and human-approved. Quality gates are human-in-the-loop: an approval hash per card makes any later edit visible, and a linter enforces provenance, licence strings and layout arithmetic before a render is allowed.

The project models itself on Eta-Partners/tuckcard for structure and workflow parity, and is being built version by version from v0.1.0 (scaffold and schema) to v1.0.0 (CI, release and a verified physical print).

<!-- BEGIN HACF GENERATED: missions-index -->
- release-0.1.0 (OPR.0.1.0)
- release-0.2.0 (OPR.0.2.0)
- release-0.3.0 (OPR.0.3.0)
- release-0.4.0 (OPR.0.4.0)
- release-0.5.0 (OPR.0.5.0)
- release-0.6.0 (OPR.0.6.0)
<!-- END HACF GENERATED: missions-index -->
