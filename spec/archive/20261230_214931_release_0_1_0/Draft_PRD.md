---
intent: 'Make the VocabCard repository publishable — plugin manifests, REUSE 3.2 licensing and a deck.schema.json contract enforced by a validate.py that rejects invalid decks with structured errors.'
hacf_schema: 1
hacf_type: SuperPRD
hacf_status: draft
lore_refs: []
---

# SuperPRD: v0.1.0 — Repo Scaffold, REUSE Licensing & Deck Schema

> **Draft — Phase 1 (architect), 2026-12-31.** Scope is **v0.1.0 only**. Later versions appear
> here only as context for what this release must not do.
>
> **State of the interview:** the person's answers are recorded in §2 as they arrive, quoted with
> their queue-row id. **All four questions are answered.** Nothing here is decided by guess: every
> fixed item is sourced to `SPEC.md`, `docs/handoff/`, or a decision the person made in a queue
> row. The only items left unsettled are the ones §2 carries forward to later versions (bundled
> fonts and their OFL texts, Tuckcard parity) and the `grid` / `cards_per_page` tension flagged in
> §5.3 for v0.4.0.

## 1. Introduction & Goals

**Problem.** VocabCard is planned, not built. Before any lexical pipeline or renderer can exist,
three things must be true: Claude Code can load the repository as a plugin; the repository can be
published legally with every tracked file carrying an explicit licence; and the deck format has
one authoritative machine-checkable definition so that every later stage (fetch, disambiguate,
lint, render) agrees on what a deck is. Without the schema, four later scripts would each invent
their own idea of a card.

**Solution overview (v0.1.0).** Create the plugin skeleton (`.claude-plugin/marketplace.json`,
`plugins/vocabcard/.claude-plugin/plugin.json`), the FSFE REUSE 3.2/3.3 licensing layer
(`LICENSE`, `LICENSES/`, `REUSE.toml`, `DATA_ATTRIBUTION.md`), the authoritative JSON Schema
(`deck.schema.json`) and its CLI validator (`validate.py`), with `tests/test_schema.py` proving
both positive and negative behaviour. Pinned dependencies make the build reproducible.

**Primary inputs and outputs.**

| | |
|---|---|
| Input | A `deck.yaml` file authored by hand (later by the skills chain), plus the repository tree |
| Output | Exit status 0/1 with structured error lines naming the failing path; two loadable JSON manifests; a `reuse lint`-clean licence layer; a schema document every later script imports |

**The value loop.** An author writes `deck.yaml` → `validate.py` rejects it with `path: message`
lines that name exactly what is wrong → the author fixes it → the deck becomes admissible to the
v0.2.0+ pipeline. A maintainer publishes: `reuse lint` passes, both manifests parse.

**Audience.** Deck authors (teachers, tutors, parents, self-study learners) and the repository
maintainer. No end user runs anything in v0.1.0 except `validate.py`.

**Deliberate absence.** v0.1.0 produces no cards, no PDF, no lexical lookup and no skills chain.
Every one of those is a later version's acceptance gate and is listed out of scope in §3.

## 2. Confidence Mandate

**Confidence: 9 of 10.** The file inventory, the schema field list and the validator's behaviour
are specified precisely enough to build against, because `docs/handoff/v0.1.0.md` and `SPEC.md`
state them. The two conflicts between the handoff and the always-on rules, the unstated SUBTLEX-US
licence, and the undeclared licence over the installed toolchain were escalated to the person
rather than guessed, and **all four are answered** (§"Decisions the person made, quoted"). What
remains uncertain is not what the person wants — it is whether the red team accepts the technical
choices in §5.11 and the one flagged conflict in §5.5.

**Settled and sourced (not questioned):**

- The v0.1.0 inventory is the one in `docs/handoff/v0.1.0.md` ("Files to Create / Update").
- Code, skills, templates, schemas, tests and docs are MIT; Wiktionary-derived data is
  CC-BY-SA 4.0; bundled fonts are SIL OFL 1.1 with their licence text (`SPEC.md` §2, handoff
  "Hard Engineering, Licensing & Clean-Room Constraints").
- The deck is YAML, validated by `jsonschema` + `ruamel.yaml`; there is no JSON deck format
  (`SPEC.md` §2; the graveyard in `VocabCard_Living_Master_Plan.md`).
- Core dependencies are `jsonschema`, `ruamel.yaml`, `pytest`; dev/rendering are `Pillow`,
  `Playwright` (handoff v0.1.0, "Reuse / Dependency Boundaries").
- No GPL, AGPL or LGPL package (handoff constraint 3; `SPEC.md` §6).
- `reuse lint` passing with zero unlicensed or ambiguous files is the licensing gate (handoff
  acceptance criteria; `SPEC.md` §8).

**Questions put to the person — all answered** (A/B, one recommendation each; answers quoted
verbatim):

| # | Decision | Recommendation | Row | Answer |
|---|---|---|---|---|
| Q1 | Python runtime floor for v0.1.0 and CI | **3.10+** | `qitem-20261231014616-53f8108615169fd7` | **ANSWERED — Option A: "Python 3.10+ (recommended)"** |
| Q2 | Dependency manager: `uv` + `pyproject.toml` vs `requirements.txt` | **uv + `pyproject.toml`** | `qitem-20261231021010-7e84abba55f52bb5` | **ANSWERED — Option A: "uv + pyproject.toml (recommended)"** |
| Q3 | Whether v0.1.0's dependency set may name SUBTLEX-US | **exclude from v0.1.0** | `qitem-20261231021010-7e84abba55f52bb5` | **ANSWERED — Option A: "Exclude it from v0.1.0 (recommended)"** |
| Q4 | Licence declaration covering the installed HACF toolchain files in `REUSE.toml` | **MIT, same as the product** (confirm HACF is MIT) | `qitem-20261231021010-7e84abba55f52bb5` | **ANSWERED — Option A: "MIT, same as the product (recommended)"** |

**Decisions the person made, quoted.**

- **Python runtime floor — Python 3.10+.** Answer row `qitem-20261231014616-53f8108615169fd7`,
  answered 2026-12-31T02:09Z by `tj@external` through the decision buttons (`python-floor: "a"`).
  The quoted answer text: *"VocabCard v0.1.0: which Python runtime floor should the project
  support?: Python 3.10+ (recommended)"*. Consequences the draft applies: `requires-python`
  is `>=3.10`; the v1.0.0 CI metric in `SPEC.md` §8 changes from "Python 3.9 and 3.12" to
  "Python 3.10 and 3.12", and that amendment belongs to resolve when it compiles the mission.
- **Dependency manager — `uv` + `pyproject.toml`.** Answer row
  `qitem-20261231021010-7e84abba55f52bb5`, answered 2026-12-31T02:12Z by `tj@external`
  (`dep-manager: "a"`). Quoted: *"VocabCard v0.1.0: which dependency manager pins
  dependencies?: uv + pyproject.toml (recommended)"*. Consequences the draft applies: `pyproject.toml`
  is the single dependency manifest, `uv.lock` is committed, and the handoff's
  `requirements.txt` / `requirements-dev.txt` are **not** created — a generated export is allowed
  only if publishing ever needs one.
- **SUBTLEX-US — excluded from v0.1.0.** Same row, `subtlex: "a"`. Quoted: *"VocabCard v0.1.0:
  may the dependency set name SUBTLEX-US at all?: Exclude it from v0.1.0 (recommended)"*.
  Consequences: nothing in v0.1.0's dependency set, docs or schema names SUBTLEX-US; the question
  returns with v0.3.0's sense ranking, when the table would actually be used.
- **HACF toolchain licence — MIT, the same as the product.** Same row,
  `reuse-toolchain: "a"`. Quoted: *"VocabCard v0.1.0: what licence do the installed HACF
  toolchain files carry in REUSE.toml?: MIT, same as the product (recommended)"*. Consequences:
  `REUSE.toml` declares one MIT layer over every tracked file; no `LicenseRef-HACF` text is
  created.

**Q4 evidence, verified 2026-12-31** (advisor row `qitem-20261231021015-185799f93853e79d`):
HACF's own `LICENSE` is MIT (Copyright (c) 2026 Thomas Mustard), so the person's answer declares
in this tree the licence HACF already carries — not a reclassification.

Q4 was raised by this interview, not by the baseline: `reuse lint` lints **every tracked file**,
and 170+ of the 183 tracked files are the HACF install (`.agents/**`, `AGENTS.md`, `CLAUDE.md`).
The install carries no licence declaration of its own, so the handoff's gate could not pass until
the person said what those files are.

**Not asked, because the codebase answers it:** the validator's CLI signature, the schema's field
list and enums, the file inventory, the test cases, and every negative constraint in §6.

**Not asked, because it is not a v0.1.0 decision:** bundled fonts and their OFL texts (no font
ships until the renderer, v0.4.0), and "Tuckcard parity" (the upstream repository's licence is
unconfirmed, so it is not read — see §6).

## 3. Scope

### In scope — v0.1.0 only

- `.claude-plugin/marketplace.json` and `plugins/vocabcard/.claude-plugin/plugin.json`, both
  valid JSON, loadable by Claude Code.
- `LICENSE` (MIT) and `LICENSES/{MIT,CC-BY-SA-4.0,CC-BY-4.0,CC0-1.0}.txt`.
- `REUSE.toml` (REUSE 3.2/3.3) declaring a licence for every tracked file, and
  `DATA_ATTRIBUTION.md` stating the attribution obligations the product owes.
- Dependency pinning through `uv` (decided, Q2) for `jsonschema`, `ruamel.yaml`, `pytest`, and
  dev `Pillow`, `Playwright`; `ruff` as the configured lint tool per `.agents/rules/python.md`.
- `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json` — the authoritative deck
  contract (§5.3).
- `plugins/vocabcard/skills/vocab-core/scripts/validate.py` — the CLI validator (§5.4).
- `tests/test_schema.py` — positive and negative coverage of both (§5.5).

### Out of scope

- **All lexical data work**: `index_kaikki.py`, `fetch_word.py`, `disambiguate.py`, `lint.py`,
  `approval_hash.py` (v0.2.0, v0.3.0).
- **All rendering**: `render_duplex.py`, `card_sheet.html`, `styles.css`, fit reports, PDFs,
  fonts and their OFL texts (v0.4.0).
- **The 7-skill chain and `vocab-core/SKILL.md`** (v0.5.0). The `vocab-core/` directory exists in
  v0.1.0 only to hold `schemas/` and `scripts/`.
- **Starter decks, word lists, `examples/`** (v0.6.0).
- **CI, `THIRD_PARTY.md`, `README.md`, `CHANGELOG.md`, release tags, `icon.png`** (v1.0.0; the
  icon and banner are produced outside this rig).
- **A JSON deck format, a Typst renderer, vendored `wiktextract`, live Wikimedia batch calls** —
  graveyard decisions, quoted in §6.
- **Any `missions/`, slice, ledger or lore write** — those are resolve's and the person's.
- **Any network call at build or test time.** `validate.py` and the schema are offline.

## 4. User Stories (Atomic)

Stories are numbered `US-V010-NN` so they cannot collide with `SPEC.md`'s project-wide
`US-001`–`US-012`, which stay the system of record for the whole roadmap. The v0.1.0 subset
corresponds to `SPEC.md` US-001 (split here across licensing and manifests), US-002, and the
"both plugin manifests parse as JSON" half of US-012.

| ID | User Story | Acceptance Criteria | Priority |
|---|---|---|---|
| US-V010-01 | As a maintainer, I want every tracked file to carry an explicit licence so the repository is legally publishable. | `reuse lint` reports zero unlicensed and zero ambiguous files over the whole tracked tree; `LICENSES/` holds the four named texts verbatim; `LICENSE` is MIT. | P0 |
| US-V010-02 | As a Claude Code user, I want the repository to load as a plugin so the workflow can be installed. | `plugins/vocabcard/.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` parse as JSON and pass `claude plugin validate <path> --strict` with exit 0; the plugin's name is `vocabcard` and its version is `0.1.0`; the marketplace lists it with source `./plugins/vocabcard`. | P0 |
| US-V010-03 | As a deck author, I want an invalid `deck.yaml` rejected with a structured error so I learn what to fix without reading the schema. | `validate.py` exits 0 on a valid deck, and exits 1 printing `<json-path>: <message>` for each failure: missing `provenance`, invalid `grid`, invalid `example_source`, duplicate card `n`, non-hex `approval_hash`, unknown property. | P0 |
| US-V010-04 | As a later-stage builder (v0.2.0+), I want one authoritative deck contract so that fetch, lint and render cannot disagree about a card. | `deck.schema.json` declares every field, enum and range in `docs/handoff/v0.1.0.md` with no additions and no omissions; tests assert each enum member and each numeric boundary. | P0 |
| US-V010-05 | As a maintainer, I want the checks runnable by one command so the gate is repeatable. | `pytest tests/test_schema.py` passes on the project's declared Python floor, and `ruff check` / `ruff format --check` pass under the configured `pyproject.toml`. | P1 |

## 5. Technical Specifications

### 5.1 Starting point (measured, not assumed)

- Ledger: `python3 .agents/scripts/hyper_ledger.py show` → *"no ledger at
  spec/compiled/architecture.yml"*. **Greenfield.** `spec/compiled/` is empty, so there is no
  component graph and no blast radius to measure; the interview asks as a new system would.
- Workbench: `spec/active/` was empty; no mission exists; no prior Draft PRD.
- Git: 183 tracked files, of which the product has none — the tree is the HACF install
  (v0.6.20), `docs/handoff/` (9 documents), `SPEC.md`, and the OpenRig manifests.
- Gate mode: `python3 .agents/scripts/hyper_gates.py mode` → `interactive` (an interview is
  possible; it is not an autonomous run).
- Host tooling, checked 2026-12-31: `uv` 0.12.8 present; `reuse` **not installed** (the gate runs
  through `uvx`); `claude plugin validate` present and able to check both manifests; the host
  `python3` is 3.10.22. Test-driven against throwaway manifests: with `author` and a marketplace
  `description`, `claude plugin validate --strict` exits 0 on each; the only residual notices are
  the plugin-directory README check and the missing icon, both v1.0.0 items.
- Lore: `python3 .agents/scripts/hyper_lore.py list --json` → `[]`. No binding nodes; `lore_refs`
  is empty and there is nothing to cite.

### 5.2 File inventory (exactly what v0.1.0 creates)

| Path | Purpose |
|---|---|
| `.claude-plugin/marketplace.json` | Marketplace manifest listing the one plugin |
| `plugins/vocabcard/.claude-plugin/plugin.json` | Plugin manifest |
| `LICENSE` | MIT, full text |
| `LICENSES/MIT.txt` | Verbatim MIT text (REUSE copy) |
| `LICENSES/CC-BY-SA-4.0.txt` | Verbatim CC-BY-SA 4.0 text |
| `LICENSES/CC-BY-4.0.txt` | Verbatim CC-BY 4.0 text |
| `LICENSES/CC0-1.0.txt` | Verbatim CC0 1.0 text |
| `REUSE.toml` | Licence annotations for every tracked path |
| `DATA_ATTRIBUTION.md` | Attribution owed by decks and PDFs (Wiktionary contributors, OEWN, Tatoeba) |
| `pyproject.toml` | Dependency manifest and ruff config; `requires-python = ">=3.10"` (Q1) |
| `uv.lock` | Committed lockfile — the single pinned dependency record (Q2) |
| `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json` | The deck contract |
| `plugins/vocabcard/skills/vocab-core/scripts/validate.py` | CLI validator |
| `tests/test_schema.py` | Tests for schema + validator |

Creating any other file is a scope violation. The directory `plugins/vocabcard/skills/vocab-core/` is created to hold
these two files; its `SKILL.md`, `templates/`, `fonts/`, `wordlists/` and `examples/` are later
versions and are **not** created empty in v0.1.0.

### 5.3 `deck.schema.json` contract

A JSON Schema **2020-12** document (`$schema`, `$id`, `title`, `description`). Its shape is fixed
by `docs/handoff/v0.1.0.md`; every constraint below is quoted from that brief.

**Top level** — all fields required:

| Field | Type | Constraint |
|---|---|---|
| `grade_band` | string | enum `k-2`, `3-5`, `6-8`, `9-12`, `college`, `gre`, `custom` |
| `title` | string | `minLength: 1` |
| `description` | string | any string, including empty |
| `print` | object | all of `page_size`, `grid`, `cards_per_page`, `type_scale`, `theme` required |
| `source_policy` | object | all of `primary_wordlist`, `license`, `dictionary_source`, `allow_agent_draft_examples` required |
| `cards` | array | array of card objects; `minItems: 1` (architect decision, §5.11) |

**`print`**: `page_size` enum `letter`, `a4`; `grid` enum `2x2`, `2x3`, `2x4`, `2x5`, `2x6`;
`cards_per_page` integer 4–12 inclusive; `type_scale` enum `extra-large`, `large`, `standard`,
`compact-medium`, `compact`; `theme` enum `color`, `dark`, `mono`.

**`source_policy`**: `primary_wordlist` string; `license` string; `dictionary_source` string;
`allow_agent_draft_examples` boolean.

**Card object** — all fields required:

| Field | Type | Constraint |
|---|---|---|
| `n` | integer | `minimum: 1`; unique within the deck (enforced by `validate.py`, not JSON Schema) |
| `week` | integer | `minimum: 1` |
| `word` | string | `minLength: 1` |
| `part_of_speech` | string | any string (the handoff gives no enum) |
| `definition` | string | `minLength: 1` |
| `example_sentence` | string | `minLength: 1` |
| `approval_hash` | string **or** null | nullable before sign-off; when a string, pattern `^[a-f0-9]{64}$` (SHA-256 hex) |
| `provenance` | object | all of the nine fields below required |

**`provenance`**: `definition_source` string; `definition_dump_date` string;
`definition_url` string; `definition_license` string; `example_source` enum `wiktionary`,
`tatoeba-cc0`, `oewn-2026`, `agent_draft`; `example_id` string or null; `example_license` string;
`modified` boolean; `modifications` string.

**Known tension, recorded not resolved here.** `print.grid` already determines how many cards
fit on a page (2x2 → 4, 2x6 → 12), while `print.cards_per_page` is an independent 4–12 integer
from the handoff. The two can disagree (grid `2x2`, `cards_per_page` 12). The schema must accept
both exactly as the handoff states; the renderer (v0.4.0) has to decide what `cards_per_page`
means when it is not rows × columns. That is a v0.4.0 question and is flagged for resolve, not
answered in this draft.

### 5.4 `validate.py` contract

```
python3 plugins/vocabcard/skills/vocab-core/scripts/validate.py <deck.yaml> [--schema <deck.schema.json>]
```

1. Read the schema: `--schema` if given, else the sibling
   `Path(__file__).resolve().parent.parent / "schemas" / "deck.schema.json"`. An unreadable or
   invalid schema is a validator failure (exit 1) with a structured line naming the schema path;
   it is never reported as a deck error.
2. Load the deck with `ruamel.yaml`'s safe loader. A YAML syntax error exits 1 with one
   structured line: `(document): <parser message>`.
3. Validate with `jsonschema`'s `Draft202012Validator.iter_errors`, emitting one line per error
   to **stderr**, sorted by path then message, each `<json-path>: <message>` where `json-path` is
   the JSONPath-style dotted/bracketed location (`cards[2].provenance`) — empty for a top-level
   error, printed as `(root)`.
4. Run the semantic checks JSON Schema cannot express: card `n` values unique within the deck
   (`cards[3].n: duplicate card number 2`).
5. Exit 0 when there are no errors and print nothing on stdout; exit 1 when there is at least one
   error. argparse's own usage errors exit 2 and are not part of the deck contract.

No colour, no network, no file writes. The script is importable (a `main() -> int` guarded by
`if __name__ == "__main__"`), so tests can call it without a subprocess where convenient.

### 5.5 `tests/test_schema.py`

Tests are hand-authored YAML strings inside the test module. **No fixture files**: `tests/fixtures/`
is for person-promoted baselines and `tests/candidate_outputs/` is written only by the project's
generator — v0.1.0 has neither, and nothing in v0.1.0 is a novel output (§5.9).

Positive: a complete valid deck validates (exit 0); each `grade_band`, `page_size`, `grid`,
`type_scale`, `theme` and `example_source` member is accepted; `cards_per_page` at 4 and 12;
`approval_hash: null` and a 64-hex hash; `example_id: null`.

Negative (each asserts exit 1 **and** the expected path in the output): missing card
`provenance`; `provenance` missing one of its nine fields; invalid `grid` (`2x7`); invalid
`example_source` (`owen-2026`); `approval_hash` not 64 hex characters; duplicate card `n`;
`cards: []`; unknown property in a card (`sentence`) and at top level; card `n` of 0;
`cards_per_page` of 13; missing top-level `source_policy`; unparseable YAML.

### 5.6 Manifests

`plugins/vocabcard/.claude-plugin/plugin.json`:

```json
{
  "name": "vocabcard",
  "description": "Printable two-sided vocabulary flashcards by grade band, built from an offline, licence-clean lexical pipeline.",
  "version": "0.1.0",
  "license": "MIT",
  "author": {"name": "<git config user.name>"}
}
```

No `icon` is declared and no `icon.png` exists in v0.1.0 (the icon is produced outside this rig);
a manifest field that points at a missing file is worse than an absent field, and the validator
reports the missing icon as a warning, not an error.

`.claude-plugin/marketplace.json`:

```json
{
  "name": "vocabcard",
  "description": "VocabCard: printable two-sided vocabulary flashcards by grade band.",
  "owner": {"name": "<git config user.name>"},
  "plugins": [
    {"name": "vocabcard", "source": "./plugins/vocabcard", "description": "Printable two-sided vocabulary flashcards by grade band."}
  ]
}
```

`author.name` and `owner.name` carry the maintainer name already configured in git
(`graymustard` today), not a name invented by the build; the person may change both. The
`description` fields are what stop the validator's only remaining manifest warnings.

**Gate (stronger than the handoff's "parses as JSON").** Both files must pass
`claude plugin validate <path> --strict` with exit 0, which is achievable in v0.1.0 once `author`
and the marketplace `description` are present (verified 2026-12-31 against throwaway manifests).
The plugin-directory profile checks (`README.md`, icon) are **not** part of this gate: they are
v1.0.0 deliverables, and `--profile directory` is not run in v0.1.0.

### 5.7 REUSE plan

- `LICENSE` holds the MIT text; `LICENSES/*.txt` hold the four verbatim texts. Standard licence
  texts are copied from the SPDX licence list; they are not rewritten by hand.
- `REUSE.toml` (version 1) carries `[[annotations]]` blocks covering **every tracked path**, so
  that no file depends on an SPDX header inside it (JSON and YAML files cannot carry headers).
- `DATA_ATTRIBUTION.md` states the obligation the product owes its data sources: Wiktionary
  contributors (CC-BY-SA 4.0), Open English WordNet 2026 (CC-BY 4.0), Tatoeba (CC0), and that
  Wiktionary-derived decks and PDFs are CC-BY-SA 4.0, never MIT.
- The gate is `reuse lint` over the whole tracked tree with zero unlicensed and zero ambiguous
  files. Verified 2026-12-31: `reuse` is **not installed** on the build host, plain
  `uvx reuse` **fails** there (`NoEncodingModuleError` — no usable libmagic binding), and the
  working command is
  `uvx --from 'reuse[charset-normalizer]' reuse lint` (reuse 6.3.0, run through `uv` 0.12.8).
  The builder records that version in its proof. A gate whose exact command is not written down
  is a gate that gets "worked around".
- `reuse` is **GPL-3.0-or-later**. It is a command-line tool invoked against the tree, never a
  dependency of the product, never imported, never shipped — the same class as a compiler. The
  project's no-GPL constraint applies to bundled libraries and datasets, not to the external
  linter the handoff itself instructs the project to use. It must not be added to
  `pyproject.toml` dependencies.
- The installed HACF toolchain (`.agents/**`, `AGENTS.md`, `CLAUDE.md`) is declared **MIT, the
  same as the product** (decided, Q4), in its own `[[annotations]]` block so the boundary stays
  legible even though the licence is identical. No `LicenseRef-HACF` text is created. The
  product's own paths and `docs/handoff/` are MIT in the same file.

### 5.8 Dependencies

Runtime (imported by shipped code): `jsonschema`, `ruamel.yaml`. Dev: `pytest`, `ruff`, `Pillow`,
`Playwright` (the last two pinned now per the handoff, first imported in v0.4.0).

`uv` is the manager (decided, Q2). One shape applies:

- `pyproject.toml` `[project]` with `requires-python = ">=3.10"` (decided, Q1) and the runtime
  dependencies; a dev dependency group for pytest/ruff/Pillow/Playwright; `uv.lock` committed;
  `[tool.ruff]` exactly as `.agents/rules/python.md` gives it (line-length 100, select E/F/W/I/D,
  google docstrings, double quotes).
- No `requirements.txt` or `requirements-dev.txt` is created. The handoff's pinning is satisfied
  by `uv.lock`; a requirements export is permitted only if publishing ever needs one.
- SUBTLEX-US is **not named** in the manifest, the schema or the docs (decided, Q3).

Every candidate dependency is on the project's safe list (MIT, BSD, Apache-2.0): `jsonschema`
(MIT), `ruamel.yaml` (MIT), `pytest` (MIT), `ruff` (MIT), `Pillow` (MIT-CMU), `Playwright`
(Apache-2.0). The builder records each package, version and licence where the work is recorded,
per the licence-first rule.

### 5.9 Blast radius

Measured: **none** — no ledger exists, so `hyper_ledger.py impact` has nothing to traverse. The
first graph node set arrives after v0.1.0 lands and `/hyper-discover` initialises
`spec/compiled/architecture.yml`. This feature is therefore greenfield, and the expected future
nodes are `deck_schema`, `deck_validator` and `plugin_manifests` — named here as a hypothesis for
resolve, not as ledger state.

**Novel-output frontier:** none in v0.1.0. The schema, the validator and the tests are all
deterministic; no Candidate Artifact protocol applies until agent-drafted examples (v0.3.0+).

### 5.10 Execution checklist

- [ ] Cut `feature/v0.1.0` from base `a86c9919c7df3674b3f4f81a43abd209b790ea4d`.
- [ ] `LICENSE` + the four `LICENSES/*.txt` texts.
- [ ] `REUSE.toml` covering every tracked path (Q4: one MIT layer, toolchain block separate);
  `uvx --from 'reuse[charset-normalizer]' reuse lint` clean.
- [ ] `DATA_ATTRIBUTION.md`.
- [ ] Both manifests; `claude plugin validate <path> --strict` exits 0 on each.
- [ ] `pyproject.toml` (`requires-python = ">=3.10"`, Q1) + committed `uv.lock` (Q2); `ruff`
  configured per the rule; no `requirements*.txt`.
- [ ] `deck.schema.json` with every field in §5.3 and no others.
- [ ] `validate.py` per §5.4.
- [ ] `tests/test_schema.py` per §5.5, all green.
- [ ] Q3 honoured: the dependency set names no SUBTLEX-US.
- [ ] Nothing created outside §5.2.

### 5.11 Decisions the architect adopted without asking

Each is derivable from the handoff or is a low-stakes technical choice; each is stated here so
the red team can overturn it deliberately rather than discover it later.

1. **Test path** `tests/test_schema.py`, with the conflict flagged rather than hidden. The
   handoff's file inventory **and** its acceptance criterion name `tests/test_schema.py`, and
   `SPEC.md` §5.2's planned layout repeats it. But `.agents/rules/testing.md` is a real,
   specialised rule (not a placeholder template) that puts unit tests under `tests/unit/`, and
   `SPEC.md`'s "Established Patterns" repeats that convention. v0.1.0 follows the handoff path
   because this milestone's acceptance criterion is then checkable exactly as written; the
   directory convention is left for red team/resolve to settle before v0.2.0 adds per-module
   unit tests. Recorded as a deliberate deviation, not an oversight.
2. **Strict schemas**: `additionalProperties: false` at the deck object, `print`, `source_policy`,
   every card and `provenance`. Provenance typos are the failure the linter exists to catch;
   forward compatibility is not needed because every reader of the schema ships in this
   repository.
3. **`cards.minItems: 1`** — a deck with no cards cannot be printed or studied, and `n` must be
   unique over a non-empty set.
4. **No `icon.png` and no `icon` field** in `plugin.json`; the icon is produced outside this rig.
5. **No bundled fonts and no OFL text** in v0.1.0; fonts arrive with the renderer (v0.4.0), and
   the handoff's v0.1.0 inventory has no `fonts/` content.
6. **Pillow and Playwright are pinned in v0.1.0** even though nothing imports them, because the
   handoff pins them at this milestone and `uv.lock` stays the one lock.
7. **`part_of_speech` is a free string**, not the handoff's silence turned into an enum. An enum
   invented here would reject valid later data.
8. **`definition_dump_date` stays a plain string**, as the handoff states; tightening it to a
   date pattern is red-team material, not an architect invention.
9. **Copyright holder** in `REUSE.toml` is `2026 VocabCard contributors`. The person may replace
   it with their own name at any time; it is not worth a round trip.
10. **No `tests/fixtures/` or `tests/candidate_outputs/` writes**; test decks are inline strings.
11. **`.gitignore` gains `.venv/` and `__pycache__/`** outside HACF's managed block, because the
    uv environment and Python bytecode are created by running the tests and must not appear as
    untracked noise at audit. The managed block itself is never edited.
12. **`author.name` and `owner.name` come from `git config user.name`**, and the manifest gate is
    `claude plugin validate --strict` rather than parse-only. The handoff's criterion ("both
    manifests parse as JSON") is weaker than what the installed CLI can check; the strict check
    passes today once `author` and the marketplace `description` are present (verified against
    throwaway manifests), so the builder gets a real gate instead of a syntax check.

## 6. Negative Constraints

- **DO NOT** bundle GPL, AGPL or LGPL libraries or datasets. *Quoted:* "Do not bundle GPL, AGPL,
  or LGPL libraries or datasets (specifically exclude GCIDE v0.54)." (handoff, constraint 3)
- **DO NOT** bundle proprietary prep lists. *Quoted:* "Do not bundle proprietary prep lists
  (Barron's, Magoosh, Manhattan Prep, Princeton Review, PrepScholar, Oxford 5k)." (handoff)
- **DO NOT** reference `newgeneralservicelist.org`. *Quoted:* "Never reference
  newgeneralservicelist.org; use newgeneralservicelist.com only." (handoff)
- **DO NOT** call live Wikimedia APIs for batch builds. *Quoted:* "Never call en.wiktionary.org
  live APIs for batch deck builds… Reserve live REST calls strictly for ad-hoc single-word
  verification." (handoff, constraint 4)
- **DO NOT** read the upstream `Eta-Partners/tuckcard` repository. Its licence is unconfirmed, so
  the project's licence-first rule forbids reading it; parity is defined by `docs/handoff/` until
  the person says otherwise.
- **DO NOT** place Wiktionary-derived decks or PDFs under MIT; they are CC-BY-SA 4.0.
- **DO NOT** ship a bundled font family without its SIL OFL 1.1 licence text.
- **DO NOT** add a JSON deck format, a Typst renderer, vendored `wiktextract`, or a bulk
  live-API ingestion path; all four are in the graveyard.
- **DO NOT** create any file outside §5.2, any `missions/` content, or any ledger or lore write.
- **DO NOT** name SUBTLEX-US in the dependency manifest, the schema or the docs (decided, Q3, row
  `qitem-20261231021010-7e84abba55f52bb5`); it returns with v0.3.0.
- **DO NOT** introduce `requirements.txt` or `requirements-dev.txt` as a source of truth (decided,
  Q2); `pyproject.toml` + `uv.lock` is the one pinning record.
- **DO NOT** add `reuse` to the project's dependencies. It is an external GPL linter run through
  `uvx`; importing or shipping it would drag GPL into the product.
- **DO NOT** make a network call in the validator, the schema or the tests.
- **DO NOT** let a card's `approval_hash` survive an edit to the fields it covers (v0.3.0
  enforces it; v0.1.0 must not make it impossible — the hash is nullable and hashed over the
  fields the handoff names).
- **DO NOT** treat this draft as implemented state. Nothing in §5 exists until v0.1.0 lands.

## 7. Risks & Mitigation

| Risk | Impact | Mitigation |
|---|---|---|
| `reuse lint` fails over the HACF install (no licence declaration in 170+ tracked files). | US-V010-01 cannot pass; the milestone is blocked at its own gate. | **Closed 2026-12-31: MIT, same as the product** (row `qitem-20261231021010-7e84abba55f52bb5`); HACF's own LICENSE is MIT. The gate command itself is verified (§5.7). |
| Python floor conflict (handoff 3.9+, rule 3.10+) splits local and CI behaviour. | A green suite that fails on the other interpreter; the v1.0.0 metric names 3.9 and 3.12. | **Closed 2026-12-31: 3.10+** (row `qitem-20261231014616-53f8108615169fd7`). Resolve amends `SPEC.md` §8's v1.0.0 metric from 3.9 and 3.12 to 3.10 and 3.12. |
| Dependency-manager conflict (`requirements*.txt` vs `uv`). | Two lock sources drift; the builder and v1.0.0 CI disagree. | **Closed 2026-12-31: uv + `pyproject.toml` + `uv.lock`** (row `qitem-20261231021010-7e84abba55f52bb5`); no requirements files are created. |
| Schema drifts from the handoff (a field renamed, an enum widened). | Every later script agrees with a contract the brief never stated. | §5.3 transcribes the handoff field by field; US-V010-04 asserts it; the red team re-reads `docs/handoff/v0.1.0.md` against the schema. |
| `jsonschema` draft mismatch (2020-12 vs the library's default validator). | Patterns and `$schema` behave subtly differently; error messages change. | The schema declares `$schema` 2020-12 and the validator constructs `Draft202012Validator` explicitly. |
| Error output is treated as stable API and a later message change breaks tests. | Brittle tests. | Tests assert the **path** and exit code, not the exact wording, except where §5.4 fixes it. |
| No CI exists until v1.0.0, so the gates are manual. | A regression can land unnoticed between milestones. | The audit stage runs the three gates by hand each slice; CI is a v1.0.0 deliverable and is not pulled forward. |
| The `grid` / `cards_per_page` ambiguity is baked into the contract. | A renderer later has to guess. | Accepted for v0.1.0 (the handoff fixes both fields); flagged to resolve in §5.3 for v0.4.0. |

## 8. Success Metrics

| Metric | Threshold | How it is checked |
|---|---|---|
| `reuse lint` | zero unlicensed, zero ambiguous, over the whole tracked tree | `uvx --from 'reuse[charset-normalizer]' reuse lint` in the repo root (the host has no `reuse`, and plain `uvx reuse` fails there) |
| `pytest tests/test_schema.py` | 100% pass, including every negative case in §5.5 | run in the repo root |
| Both manifests parse as JSON | 2 of 2 | `python3 -m json.tool` on each |
| Both manifests validate | `claude plugin validate <path> --strict` exits 0 on each; no manifest warnings | run on the plugin directory and the marketplace file |
| `validate.py` exit codes | 0 on the valid deck; 1 with the expected path on each of the 13 negative cases | the test module |
| Schema completeness | every field, enum and range in `docs/handoff/v0.1.0.md` present, none added | field-by-field review at audit |
| Lint/format | `ruff check .` and `ruff format --check .` exit 0 | per `.agents/rules/python.md` |
| Scope | zero files created outside §5.2 | `git status` at audit |
