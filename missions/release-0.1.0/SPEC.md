---
id: OPR.0.1.0
mission: release-0.1.0
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope mission create)"
created: "2026-12-31"
intent: "Make the VocabCard repository publishable \u2014 plugin manifests, REUSE 3.2 licensing and a deck.schema.json contract enforced by a validate.py that rejects invalid decks with structured errors."
depends_on: []
hacf_schema: 1
hacf_type: SuperPRD
hacf_status: compiled
node_id: null
lore_refs: []
hacf_source: {draft: spec/active/Draft_PRD.md}
---

# SuperPRD: v0.1.0 — Repo Scaffold, REUSE Licensing & Deck Schema

## Intent

Make the VocabCard repository publishable — plugin manifests, REUSE 3.2 licensing and a deck.schema.json contract enforced by a validate.py that rejects invalid decks with structured errors.

## 1. Introduction & Goals

**Problem.** VocabCard is planned, not built. Before any lexical pipeline or renderer can exist, three things must be true: Claude Code can load the repository as a plugin; the repository can be published legally with every linted file carrying an explicit licence and copyright; and the deck format has one authoritative, machine-checkable definition so every later stage (fetch, disambiguate, lint, render) agrees on what a deck is. Without the schema, four later scripts would each invent their own idea of a card.

**Solution overview (v0.1.0).** Create the plugin skeleton (`.claude-plugin/marketplace.json`, `plugins/vocabcard/.claude-plugin/plugin.json`), the FSFE REUSE 3.2/3.3 licensing layer (`LICENSE`, `LICENSES/`, `REUSE.toml`, `DATA_ATTRIBUTION.md`), the authoritative JSON Schema (`deck.schema.json`) and its CLI validator (`validate.py`), with `tests/test_schema.py` proving both positive and negative behaviour. A locked `uv` environment makes the build reproducible and every gate runs through it.

**Primary inputs and outputs.**

| | |
|---|---|
| Input | A `deck.yaml` file authored by hand (later by the skills chain), plus the repository tree |
| Output | Exit status 0/1 with structured error lines naming the failing path; two loadable JSON manifests; a `reuse lint`-clean licence layer; a schema document every later script imports |

**The value loop.** An author writes `deck.yaml` → `validate.py` rejects it with `path: message` lines that name exactly what is wrong → the author fixes it → the deck becomes admissible to the v0.2.0+ pipeline. A maintainer publishes: `reuse lint` passes, both manifests validate.

**Audience.** Deck authors (teachers, tutors, parents, self-study learners) and the repository maintainer. No end user runs anything in v0.1.0 except `validate.py`.

**Deliberate absence.** v0.1.0 produces no cards, no PDF, no lexical lookup and no skills chain. Every one of those is a later version's acceptance gate and is out of scope below.

**Provenance of this mission.** `spec/active/Draft_PRD.md` (commit `b0eac98`) is the architect's draft; `spec/active/RedTeam_Report.md` (commit `eeff60b`) names 20 findings across 1 Blocker, 4 High, 11 Medium and 4 Low. This mission is the resolved form: each finding has a decision in §5.11, the person's answers are quoted with their queue-row ids, and the slices are cut from those decisions.

## 2. Confidence Mandate

**Confidence in the documented plan: 9 of 10.** The file inventory, the schema contract, the validator's behaviour and the licensing path set are specified precisely enough to build against. The Red Team's 20 findings are each decided (§5.11): the person made the three calls that were genuinely theirs (Pillow's licence, the `grid` / `cards_per_page` semantics, and CC-BY-SA 4.0 deck data against the safe list), and resolve took the remaining seventeen with a recorded reason and owner. What remains uncertain is not what to build but whether the build matches this mission — that is the execute and audit stages' question.

**Settled and sourced (not reopened):**

- **Python floor 3.10+** — person answer row `qitem-20261231014616-53f8108615169fd7`, `python-floor: "a"`. `requires-python = ">=3.10"`; the v1.0.0 CI metric becomes 3.10 and 3.12 (§5.12).
- **`uv` + `pyproject.toml`, committed `uv.lock`, no `requirements*.txt`** — person answer row `qitem-20261231021010-7e84abba55f52bb5`, `dep-manager: "a"`.
- **SUBTLEX-US excluded from v0.1.0** — same row, `subtlex: "a"`. Nothing in v0.1.0's dependency set, docs or schema names it; the question returns with v0.3.0.
- **Installed HACF toolchain files are MIT in `REUSE.toml`** — same row, `reuse-toolchain: "a"`. HACF's own files are MIT; the OpenRig-derived `.agents/schemas/openrig/**` keep the Apache-2.0 their own `NOTICE` declares (§5.7, an accuracy amendment, not a reopening).

**Person decisions taken during resolve** are quoted verbatim with their row id in §5.11.

## 3. Scope

### In scope — v0.1.0 only

- `.claude-plugin/marketplace.json` and `plugins/vocabcard/.claude-plugin/plugin.json`, both valid JSON and passing `claude plugin validate --strict`.
- `LICENSE` (MIT) and `LICENSES/{MIT,CC-BY-SA-4.0,CC-BY-4.0,CC0-1.0,Apache-2.0}.txt` (Apache-2.0 is added to the draft's four by R-04).
- `REUSE.toml` (REUSE 3.2/3.3) declaring a licence and a copyright line for every linted file, and `DATA_ATTRIBUTION.md` stating the attribution obligations the product owes, each backed by a recorded licence check.
- Dependency pinning through `uv` for `jsonschema`, `ruamel.yaml`, `pytest`, and dev `ruff`, `Pillow`, `Playwright`; `uv.lock` committed; every gate runs via `uv run`.
- `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json` — the authoritative deck contract (§5.3).
- `plugins/vocabcard/skills/vocab-core/scripts/validate.py` — the CLI validator (§5.4).
- `tests/test_schema.py` — positive and negative coverage of both (§5.5).
- A recorded `git status --porcelain` baseline and `.gitignore` additions outside the HACF managed block (§5.10).

### Out of scope

- **All lexical data work**: `index_kaikki.py`, `fetch_word.py`, `disambiguate.py`, `lint.py`, `approval_hash.py` (v0.2.0, v0.3.0).
- **All rendering**: `render_duplex.py`, `card_sheet.html`, `styles.css`, fit reports, PDFs, fonts and their OFL texts (v0.4.0).
- **The 7-skill chain and `vocab-core/SKILL.md`** (v0.5.0). The `vocab-core/` directory exists in v0.1.0 only to hold `schemas/` and `scripts/`.
- **Starter decks, word lists, `examples/` content** (v0.6.0). The `examples/` path is reserved in `REUSE.toml` at CC-BY-SA 4.0 but holds no file.
- **CI, `THIRD_PARTY.md`, `README.md`, `CHANGELOG.md`, release tags, `icon.png`** (v1.0.0).
- **A JSON deck format, a Typst renderer, vendored `wiktextract`, live Wikimedia batch calls** — graveyard decisions.
- **Any `missions/`, slice, ledger or lore write beyond this mission** — the mission tree is resolve's output; no product code is written here.
- **No network call in `validate.py`, the schema or the tests at runtime.** Dependency installation (`uv sync` / `uv add`) and the REUSE linter (`uvx … reuse lint`) are build-time steps that use the network and are recorded with their versions (R-16).

## 4. User Stories (Atomic)

- **US1 — Licensing.** As a maintainer, I want every linted file to carry an explicit licence and copyright so the repository is legally publishable. **Acceptance:** `uvx --from 'reuse[charset-normalizer]' reuse lint` reports zero unlicensed and zero ambiguous files over the whole linted tree; `LICENSES/` holds the five named texts verbatim; `LICENSE` is MIT; every `[[annotations]]` block carries `SPDX-FileCopyrightText` as well as `SPDX-License-Identifier`; the Apache-2.0 subtrees and the CC-BY-SA deck reservation are exactly as §5.7 states. **P0.**
- **US2 — Plugin load.** As a Claude Code user, I want the repository to load as a plugin so the workflow can be installed. **Acceptance:** both manifests parse as JSON and pass `claude plugin validate <path> --strict` with exit 0; the plugin's name is `vocabcard`, its version is `0.1.0`, and the marketplace lists it with source `./plugins/vocabcard`; the verifying CLI version is recorded in the proof. **P0.**
- **US3 — Validator errors.** As a deck author, I want an invalid `deck.yaml` rejected with a structured error so I learn what to fix without reading the schema. **Acceptance:** `validate.py` exits 0 on a valid deck and exits 1 printing one `<json-path>: <message>` line per failure, covering at least: missing `provenance`, a `provenance` field missing, invalid `grid`, invalid `example_source`, duplicate card `n`, non-hex `approval_hash`, unknown property (path = the parent object), `cards: []`, `cards_per_page` over grid capacity, `example_source: agent_draft` under `allow_agent_draft_examples: false`, a non-`https` `definition_url`, an empty licence string, a malformed or impossible `definition_dump_date`, an unparseable deck, a duplicate YAML key, an unreadable deck and an invalid `--schema`; parser messages are flattened to one line and control characters are escaped. **P0.**
- **US4 — One authoritative contract.** As a later-stage builder (v0.2.0+), I want one authoritative deck contract so that fetch, lint and render cannot disagree about a card. **Acceptance:** `deck.schema.json` declares every field, enum and range in `docs/handoff/v0.1.0.md` with no additions and no omissions of *fields or enum members*; a machine test compares the schema's property-name sets and enum lists to a literal copy of the handoff's lists; the compatibility policy is stated in the schema `description`. **P0.**
- **US5 — One-command gates.** As a maintainer, I want the checks runnable through the locked environment so the gate is repeatable and proves the pinned interpreter. **Acceptance:** `uv run pytest tests/test_schema.py` passes; `uv run --python 3.10 pytest tests/test_schema.py` passes (the declared floor is exercised); `uv run ruff check .` and `uv run ruff format --check .` exit 0 under the configured `pyproject.toml`; `uv.lock` is committed and `uv sync --locked` succeeds. **P1.**

## 5. Technical Specifications

### 5.1 Starting point (measured, not assumed)

- Ledger: `python3 .agents/scripts/hyper_ledger.py show` → *"no ledger at spec/compiled/architecture.yml"*. **Greenfield.** `spec/compiled/` is empty, so there is no component graph and no blast radius to measure.
- Lore: `python3 .agents/scripts/hyper_lore.py list --json` → `[]` before this mission. Nothing binds this compile; the decisions this mission makes are proposed as new PROPOSED nodes (§5.11), never approved.
- Gate mode: `python3 .agents/scripts/hyper_gates.py mode` → `interactive`; the person's decisions are taken through queue rows, not guessed.
- Counts, measured 2026-12-31 with `git ls-files` and `git status --porcelain --untracked-files=all`: **185 tracked** files, **156** under `.agents/`, **9** under `docs/`, and **53 untracked** files under `.claude/` (13 under `.claude/plugins/openrig-core/`, the rest commands and settings). The draft's "183 / 170+" is stale (R-18); the builder re-measures at audit.
- Host tooling, re-verified 2026-12-31: `uv` 0.12.8, `python3` 3.10.22, `claude` 2.1.358, `reuse` **not** on `PATH` (the gate runs through `uvx`). `.claude/schemas` aside, no product code exists.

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
| `LICENSES/Apache-2.0.txt` | Verbatim Apache-2.0 text (for the OpenRig-derived `.agents/schemas/openrig/**`; added by R-04) |
| `REUSE.toml` | Licence and copyright annotations for every linted path (§5.7) |
| `DATA_ATTRIBUTION.md` | Attribution owed by decks and PDFs, with the checked sources (§5.7) |
| `pyproject.toml` | Dependency manifest and ruff config; `requires-python = ">=3.10"` |
| `uv.lock` | Committed lockfile — the single pinned dependency record |
| `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json` | The deck contract (§5.3) |
| `plugins/vocabcard/skills/vocab-core/scripts/validate.py` | CLI validator (§5.4) |
| `tests/test_schema.py` | Tests for schema + validator (§5.5) |

Creating any other *product* file is a scope violation. `LICENSES/Apache-2.0.txt` is the one addition to the draft's inventory, required to annotate the Apache-2.0 subtrees honestly; it is recorded as an R-04 amendment in §5.11. The directory `plugins/vocabcard/skills/vocab-core/` is created to hold `schemas/` and `scripts/`; its `SKILL.md`, `templates/`, `fonts/`, `wordlists/` and `examples/` are later versions and are **not** created empty in v0.1.0.

### 5.3 `deck.schema.json` contract

A JSON Schema **2020-12** document (`$schema`, `$id`, `title`, `description`). Its shape is fixed by `docs/handoff/v0.1.0.md`; every constraint below cites the finding that added it. The schema's `description` states the compatibility policy (§ R-13) and the `grid` / `cards_per_page` precedence (§ R-02).

**Top level** — all fields required, `additionalProperties: false`:

| Field | Type | Constraint |
|---|---|---|
| `grade_band` | string | enum `k-2`, `3-5`, `6-8`, `9-12`, `college`, `gre`, `custom` |
| `title` | string | `minLength: 1` |
| `description` | string | any string, including empty |
| `print` | object | all of `page_size`, `grid`, `cards_per_page`, `type_scale`, `theme`; `additionalProperties: false` |
| `source_policy` | object | all of `primary_wordlist`, `license`, `dictionary_source`, `allow_agent_draft_examples`; `additionalProperties: false`; `license` `minLength: 1` |
| `cards` | array | `minItems: 1`, `maxItems: 1000` (R-20); item = card object |

**`print`**: `page_size` enum `letter`, `a4`; `grid` enum `2x2`, `2x3`, `2x4`, `2x5`, `2x6`; `cards_per_page` integer 4–12 inclusive, and **semantically `≤ rows × columns` of `grid`** (R-02); `type_scale` enum `extra-large`, `large`, `standard`, `compact-medium`, `compact`; `theme` enum `color`, `dark`, `mono`.

**`source_policy`**: `primary_wordlist` string; `license` string `minLength: 1` (R-06); `dictionary_source` string; `allow_agent_draft_examples` boolean.

**Card object** — all fields required, `additionalProperties: false`:

| Field | Type | Constraint |
|---|---|---|
| `n` | integer | `minimum: 1`; **unique across the whole deck** (R-07), enforced by `validate.py` |
| `week` | integer | `minimum: 1` |
| `word` | string | `minLength: 1` |
| `part_of_speech` | string | `minLength: 1`; free string, with the Wiktextract POS vocabulary named in `description` (R-06) |
| `definition` | string | `minLength: 1` |
| `example_sentence` | string | `minLength: 1` |
| `approval_hash` | string **or** null | when a string, pattern `^[a-f0-9]{64}$` |
| `provenance` | object | all nine fields below; `additionalProperties: false` |

**`provenance`** — all nine fields required, `additionalProperties: false`:

| Field | Type | Constraint |
|---|---|---|
| `definition_source` | string | plain string |
| `definition_dump_date` | string | pattern `^[0-9]{4}-[0-9]{2}-[0-9]{2}$` **and** a real calendar date (semantic, R-06) |
| `definition_url` | string | pattern `^https://` (R-06) |
| `definition_license` | string | `minLength: 1` (R-06) |
| `example_source` | string | enum `wiktionary`, `tatoeba-cc0`, `oewn-2026`, `agent_draft` |
| `example_id` | string **or** null | — |
| `example_license` | string | `minLength: 1` (R-06) |
| `modified` | boolean | — |
| `modifications` | string | — |

**Cross-field invariants live in `validate.py`, by name, not in JSON Schema:** (1) `n` unique across the deck; (2) `cards_per_page ≤ rows × columns`; (3) `example_source: agent_draft` requires `allow_agent_draft_examples: true`; (4) `definition_dump_date` is a real date. Each is tested in both directions where a direction exists.

### 5.4 `validate.py` contract

```
python3 plugins/vocabcard/skills/vocab-core/scripts/validate.py <deck.yaml> [--schema <deck.schema.json>]
```

1. Read the schema: `--schema` if given, else the sibling `Path(__file__).resolve().parent.parent / "schemas" / "deck.schema.json"`. An unreadable or invalid schema is a validator failure (exit 1) with one structured line naming the schema path, printed as `(schema): <message>`; it is never reported as a deck error (R-08).
2. Load the deck with `YAML(typ="safe", pure=True)` (deterministic across platforms), YAML 1.2 semantics, `allow_duplicate_keys=False` so a duplicate key is a structured `(document): <message>` error, merge keys resolved by the safe loader and documented, a raw-file size cap of 1 MiB and an alias-token cap of 1000 (R-09, R-20). A YAML syntax error exits 1 with one flattened line: `(document): <parser message>` (R-08).
3. Validate with `jsonschema`'s `Draft202012Validator.iter_errors`, emitting one line per error to **stderr**, sorted by path then message, each `<json-path>: <message>` where `json-path` is the dotted/bracketed location; a top-level error prints `(root)`. A jsonschema `additionalProperties` error is asserted at the **parent** path (e.g. `cards[0]`), because that is where the library reports it (R-08).
4. Run the semantic checks JSON Schema cannot express: `n` unique across the deck; `cards_per_page ≤ rows × columns`; `example_source: agent_draft` vs `allow_agent_draft_examples`; `definition_dump_date` a real date.
5. Escape C0/C1 control characters and newlines in every message before printing, so a crafted deck cannot rewrite the terminal or break the one-line contract (R-17).
6. Exit 0 when there are no errors and print nothing on stdout; exit 1 when there is at least one error. argparse usage errors exit 2 and are not part of the deck contract.

No colour, no network, no file writes. The script is importable (`main() -> int` guarded by `if __name__ == "__main__"`), so tests call it without a subprocess where convenient.

### 5.5 `tests/test_schema.py` contract

Tests are hand-authored YAML strings inside the test module. **No fixture files**: `tests/fixtures/` is for person-promoted baselines and `tests/candidate_outputs/` is written only by the project's generator; v0.1.0 has neither.

Positive: a complete valid deck validates (exit 0); each enum member of `grade_band`, `page_size`, `grid`, `type_scale`, `theme` and `example_source` is accepted; `cards_per_page` at 4 and 12; `approval_hash: null` and a 64-hex hash; `example_id: null`; `validate.py` run **without** `--schema` (the default sibling path).

Negative — each asserts exit 1 **and** the expected path in the output: missing card `provenance`; `provenance` missing one of its nine fields; invalid `grid` (`2x7`); invalid `example_source` (`owen-2026`); `approval_hash` not 64 hex characters; duplicate card `n` (including a second week reusing an `n`, R-07); `cards: []`; unknown property in a card (`sentence`) and at top level, asserting the **parent** path; card `n` of 0; `cards_per_page` of 13; missing top-level `source_policy`; unparseable YAML; a duplicate YAML key (R-09); a `javascript:` `definition_url` (R-06); an empty `definition_license` (R-06); a malformed and an impossible `definition_dump_date` (R-06); `example_source: agent_draft` under `allow_agent_draft_examples: false` and the same deck under `true` (R-03); `cards_per_page` over the `grid` capacity and at it (R-02); an unreadable deck path (R-08); an invalid `--schema` (R-08); a value carrying an ESC control character (R-17).

A **schema-completeness test** (R-19) compares the schema's top-level, `print`, `source_policy`, card and `provenance` property-name sets and every enum list against a literal copy of the handoff's lists; a field or enum member added or omitted fails. Added *constraints* (`additionalProperties`, `minItems`, `maxItems`, patterns) are expected and are not failures.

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

`author.name` and `owner.name` come from `git config user.name` (the maintainer, `graymustard` today), not a name invented by the build; the person may change both. **Gate:** both files pass `claude plugin validate <path> --strict` with exit 0. The proof records `claude --version` (2.1.358 at compile) and the exact commands; the gate is manifest-only, and `--profile directory`, `README.md` and `icon.png` are v1.0.0 deliverables (R-10).

### 5.7 REUSE and attribution plan

`LICENSE` holds the MIT text; `LICENSES/*.txt` hold the five verbatim texts copied from SPDX. `REUSE.toml` (version 1) carries `[[annotations]]` blocks by path group, **each with `SPDX-FileCopyrightText` as well as `SPDX-License-Identifier`** (REUSE 6.3.0 rejects a licence-only block). `REUSE.toml` and `LICENSES/` need no per-file entries.

| Path group | Licence | Copyright line |
|---|---|---|
| `.agents/**` except `.agents/schemas/openrig/**`; `AGENTS.md`; `CLAUDE.md`; `HACF-uninstall.sh`; `.agentignore`; `.gitignore` | MIT | `2026 Thomas Mustard` |
| `.agents/schemas/openrig/**` (including its `NOTICE`) | Apache-2.0 | `Copyright 2026 Mike Schwarz` |
| `.claude-plugin/**`, `plugins/**`, `tests/**`, `pyproject.toml`, `uv.lock` | MIT | `2026 VocabCard contributors` |
| `docs/handoff/**` | MIT | `2026 VocabCard contributors` |
| `SPEC.md`, `lore/**`, `lore_hypergraph.yml`, `project.yaml`, `workspace.yaml`, `spec/**`, `missions/**` | MIT | `2026 VocabCard contributors` |
| `plugins/vocabcard/skills/vocab-core/examples/**` (reserved; no file in v0.1.0) | CC-BY-SA-4.0 | `2026 VocabCard contributors` |
| `.claude/**` | not published — added to `.gitignore`, so `reuse lint` does not scan it | — |

The Apache-2.0 row is the R-04 accuracy amendment: `.agents/schemas/openrig/NOTICE` states those templates are distributed under Apache-2.0 and are `Copyright 2026 Mike Schwarz`; declaring them MIT would be a false licence assertion and would breach Apache-2.0's notice terms. Adding `LICENSES/Apache-2.0.txt` is the one inventory addition. HACF's own files stay MIT exactly as the person decided (Q4). The future deck block is reserved so a catch-all MIT block cannot later mislabel v0.6.0's CC-BY-SA decks (R-04). The CC-BY-SA 4.0 reservation is the person's **explicit exception to the safe list** (row `qitem-20261231022216-bde6cb0f1a81b1a0`, `ccbysa-decks: "a"`): the handoff mandates CC-BY-SA for Wiktionary-derived decks, and a separate closest-path block keeps future deck data out of the MIT layer.

**Gate:** `uvx --from 'reuse[charset-normalizer]' reuse lint` over the whole linted tree, zero unlicensed and zero ambiguous. The proof records reuse 6.3.0 and the exact command. `reuse` is GPL-3.0-or-later, an external CLI never imported, shipped or added to `pyproject.toml`.

**`DATA_ATTRIBUTION.md`** states the obligations and the checks behind them (R-14):

- **Wiktionary text** — CC BY-SA 4.0 (dual-licensed with GFDL); read at `https://en.wiktionary.org/wiki/Wiktionary:Copyrights` on 2026-12-31.
- **Open English WordNet** — CC BY 4.0, itself derived from Princeton WordNet under the WordNet License; attribute both the OEWN team and Princeton WordNet; read at `https://raw.githubusercontent.com/globalwordnet/english-wordnet/main/LICENSE.md` on 2026-12-31.
- **Tatoeba** — CC0 1.0 for the "Sentences (CC0)" export; read at `https://tatoeba.org/en/downloads` on 2026-12-31.
- The file says plainly that the kaikki, WordNet and Tatoeba **dumps are never committed**; only derived decks are, and they are CC-BY-SA 4.0, never MIT.

### 5.8 Dependencies and the locked environment

Runtime (imported by shipped code): `jsonschema`, `ruamel.yaml`. Dev: `pytest`, `ruff`, `Pillow`, `Playwright` (the last two pinned now per the handoff, first imported in v0.4.0). `pyproject.toml` `[project]` has `requires-python = ">=3.10"` and a dev dependency group; `[tool.ruff]` is exactly `.agents/rules/python.md` (line-length 100, select E/F/W/I/D, google docstrings, double quotes); `uv.lock` is committed; no `requirements*.txt` is created.

**Per-package licence checks, read 2026-12-31** (package, version read, licence as read, where read):

| Package | Version read | Licence as read | Read from |
|---|---|---|---|
| `jsonschema` | 4.26.0 | MIT | `https://pypi.org/pypi/jsonschema/json` (`license_expression`) |
| `ruamel.yaml` | 0.19.1 | MIT | `https://pypi.org/pypi/ruamel.yaml/json` (`license` + classifier) |
| `pytest` | 9.2.0 | MIT | `https://pypi.org/pypi/pytest/json` (`license_expression`) |
| `ruff` | 0.17.8 | MIT | `https://pypi.org/pypi/ruff/json` (`license_expression`) |
| `Playwright` | 1.66.1 | Apache-2.0 | `https://pypi.org/pypi/playwright/json` (`license_expression`) |
| `Pillow` | 13.0.0 | **MIT-CMU (HPND)** | `https://pypi.org/pypi/Pillow/json` (`license_expression`) |

The versions above are the latest at check; `uv.lock` is authoritative and the builder re-records the locked versions and licences in its proof (R-01). Pillow's MIT-CMU/HPND is **approved by the person** (R-01) and is recorded as an explicit exception to the safe list, so no later audit repeats the draft's false claim that every dependency is on the safe list.

**Gates (R-05):** `uv run pytest tests/test_schema.py`; `uv run --python 3.10 pytest tests/test_schema.py`; `uv run ruff check .`; `uv run ruff format --check .`; `uv sync --locked`. No `.python-version` file is created (the inventory forbids it); the 3.10 floor is exercised by `uv run --python 3.10`.

### 5.9 Blast radius and planned nodes

Measured: **none** — no ledger exists, so `hyper_ledger.py impact` has nothing to traverse. This feature is greenfield; the first graph node set arrives after v0.1.0 lands and `/hyper-discover` initialises `spec/compiled/architecture.yml`. The planned nodes are `project_dependencies`, `reuse_licensing`, `plugin_manifests`, `deck_schema` and `deck_validator`, with planned files exactly §5.2. These are hypotheses named for `/hyper-discover`, not ledger state.

**Novel-output frontier:** none in v0.1.0. The schema, the validator and the tests are deterministic; no Candidate Artifact protocol applies until agent-drafted examples (v0.3.0+).

### 5.10 Execution checklist

- [ ] Record `git status --porcelain` as the pre-build baseline (R-12, R-18).
- [ ] Cut `feature/v0.1.0` from the base the lead dispatches; do not reuse this mission's docs commit as the base.
- [ ] `pyproject.toml` (`requires-python = ">=3.10"`, ruff config) + `uv sync`; commit `uv.lock`; no `requirements*.txt`.
- [ ] Extend `.gitignore` outside the HACF managed block with `.venv/`, `__pycache__/`, `.pytest_cache/`, `.ruff_cache/`, `.coverage`, `dist/`, `*.egg-info/`, `.claude/` (R-12).
- [ ] `LICENSE` + the five `LICENSES/*.txt` texts.
- [ ] `REUSE.toml` per §5.7 (Apache-2.0 subtrees, toolchain copyright, reserved deck block); `uvx --from 'reuse[charset-normalizer]' reuse lint` clean.
- [ ] `DATA_ATTRIBUTION.md` per §5.7.
- [ ] Both manifests; `claude plugin validate <path> --strict` exits 0 on each.
- [ ] `deck.schema.json` per §5.3 and no other fields.
- [ ] `validate.py` per §5.4.
- [ ] `tests/test_schema.py` per §5.5, all green through `uv run`.
- [ ] Q3 honoured: the dependency set names no SUBTLEX-US.
- [ ] Nothing created outside §5.2 (product files) and the `.gitignore` baseline; `git status` matches the recorded baseline plus §5.2.

### 5.11 Trade-off log — every Red Team finding, decided

Owner `person` means the person answered a queue row (quoted below); owner `resolve` means the decision is this stage's, with its reason and the finding's own fix-and-cost.

| ID | Severity | Decision | Owner | Where |
|---|---|---|---|---|
| R-01 | Blocker | **Accept MIT-CMU/HPND for Pillow.** The person approved a licence on neither list by name; the safety verdict is the person's, not the builder's, and the build re-records the locked version and licence. | person | `qitem-20261231021938-3e7cc806a4df34a7`, `pillow-licence: "a"` |
| R-02 | High | **Require `cards_per_page ≤ rows × columns` of `grid`; `grid` is the physical capacity and `cards_per_page` the requested placement count.** One semantic check and two tests (at capacity, over capacity); the precedence is stated in the schema `description`. | person | `qitem-20261231021938-3e7cc806a4df34a7`, `grid-cards: "b"` |
| R-03 | High | Enforce the policy in `validate.py`: any card with `provenance.example_source: agent_draft` while `source_policy.allow_agent_draft_examples` is `false` is a structured error at `cards[i].provenance.example_source`; tests both directions. The field's only purpose is this gate, and SPEC US-004/US-006 and handoff constraint 7 require it. | resolve | §5.3, §5.4, §5.5 |
| R-04 | High | Write the annotation plan as §5.7's path groups, each with copyright; gitignore `.claude/**`; reserve the CC-BY-SA deck block; **and** split out `.agents/schemas/openrig/**` as Apache-2.0 with its own copyright and `LICENSES/Apache-2.0.txt`, because its `NOTICE` declares that licence. CC-BY-SA 4.0 deck data is **approved by the person** as an exception to the safe list. | resolve + person | §5.7; `qitem-20261231022216-bde6cb0f1a81b1a0`, `ccbysa-decks: "a"` |
| R-05 | High | All gates through `uv run`; exercise the 3.10 floor with `uv run --python 3.10`; no `.python-version`. The binding rules (`testing.md`, `package-management.md`) require it, and a bare `pytest` proves nothing about `uv.lock`. | resolve | §5.8 |
| R-06 | Medium | Constrain the provenance fields: `definition_url` `^https://`; `definition_dump_date` date pattern + real-date check; `definition_license`, `example_license`, `source_policy.license` `minLength: 1`; `part_of_speech` `minLength: 1` with the Wiktextract POS vocabulary in `description`. Five constraints and tests now; a breaking change later. | resolve | §5.3, §5.5 |
| R-07 | Medium | `n` is unique across the **whole deck** (not per week) and need not be contiguous; `n` is the stable identifier, not necessarily the printed number — the v0.4.0 renderer derives per-week display ordinals from position. Negative test: week 2 reuses an `n`. | resolve | §5.3, §5.5 |
| R-08 | Medium | Close all five gaps: structured unreadable-deck and invalid-schema lines; duplicate-key line; flatten multi-line parser messages; pin the `additionalProperties` path to the parent; add the no-`--schema` test. | resolve | §5.4, §5.5 |
| R-09 | Medium | Pin the loader: `YAML(typ="safe", pure=True)`, YAML 1.2, `allow_duplicate_keys=False`, merge keys documented, alias/size caps (R-20); record the ruamel version in the proof. | resolve | §5.4 |
| R-10 | Medium | Record `claude --version` and the exact validate commands in the proof; state the gate is manifest-only; README/icon at v1.0.0. | resolve | §5.6 |
| R-11 | Medium | Keep `tests/test_schema.py` (the handoff's acceptance criterion and SPEC §5.2 both name it); record the deviation from `.agents/rules/testing.md`'s `tests/unit/` convention; carry "v0.2.0 must add a CI/test glob covering both or migrate" as a recorded debt. | resolve | §5.5, §5.12 |
| R-12 | Medium | Record a `git status --porcelain` baseline; extend `.gitignore` outside the managed block with `.venv/`, `__pycache__/`, `.pytest_cache/`, `.ruff_cache/`, `.coverage`, `dist/`, `*.egg-info/`, `.claude/`; define scope as "no tracked path outside §5.2 and an unchanged untracked baseline". | resolve | §5.10, §8 |
| R-13 | Medium | Compatibility policy: new fields are optional; removal, renaming or enum narrowing requires a schema version and a migration; the schema `description` states it. No top-level `deck_version` in v0.1.0; add one when the first breaking change is planned. | resolve | §5.3, §5.12 |
| R-14 | Medium | `DATA_ATTRIBUTION.md` records the three licence checks with source URL and date before it asserts them; states that the dumps are never committed. Checks read 2026-12-31 (§5.7). | resolve | §5.7 |
| R-15 | Medium | Toolchain block `2026 Thomas Mustard`; product block `2026 VocabCard contributors`; OpenRig-derived `Copyright 2026 Mike Schwarz`. An annotation asserts copyright, not just a licence label. | resolve | §5.7 |
| R-16 | Medium | Reword the network scope to what it means: no network at runtime; dependency installation and the REUSE linter are build-time steps, recorded with their versions. | resolve | §3 |
| R-17 | Low | Escape control characters and newlines in the error formatter; one test. | resolve | §5.4, §5.5 |
| R-18 | Low | Re-measure counts at compile and audit; state 185 tracked / 156 `.agents/` / 9 `docs/` / 53 untracked `.claude/` at compile, with the command and date. | resolve | §5.1 |
| R-19 | Low | One machine test compares the schema's field-name sets and enum lists to a literal copy of the handoff's lists; completeness becomes a gate, not a review. | resolve | §5.5 |
| R-20 | Low | `cards.maxItems: 1000`, a 1 MiB raw-file cap and a 1000-alias cap in the loader; stated as deliberate product bounds. | resolve | §5.3, §5.4 |
| R-21 | High | **Replan: amend `OPR.0.1.0.2` proof contract 1 to an allow-list form.** `reuse lint` 6.3.0 exits 1 whenever a text in `LICENSES/` is unused, and the three reserved texts — `CC-BY-4.0`, `CC0-1.0`, `CC-BY-SA-4.0` — can be consumed by no v0.1.0 file (the dumps are never committed; `examples/**` is reserved and empty). The gate becomes: every SUMMARY criterion zero, every linted file carrying both SPDX fields, and `Unused licenses:` drawn only from that three-text allow-list; a *new* unused text still fails. Mini-requirement 1 keeps all five texts (the person reserved CC-BY-SA 4.0; `DATA_ATTRIBUTION.md` asserts OEWN and Tatoeba) and every other proof item is unchanged. | resolve (replan) | §5.11, seed deviations; slice `OPR.0.1.0.2` `## Replan (R-21)`; loop `hacf-loop-02-reuse-licensing.md` |

**Seed deviations (replan R-21, 2026-12-31).**

| Row | Slice | Seed field | From | To | Why |
|---|---|---|---|---|---|
| R-21 | OPR.0.1.0.2 | `## Proof contract` item 1 | `reuse lint` exits 0 | exit 1 permitted only when `Unused licenses` names a text from `CC-BY-4.0` / `CC0-1.0` / `CC-BY-SA-4.0`; all other criteria zero | The seed contradicted mini-requirement 1 together with the reserved `examples/**` block; only an unfinished slice's seed changed |

**Person decisions quoted verbatim.**

- **Round 1** — row `qitem-20261231021938-3e7cc806a4df34a7`, answered 2026-12-31T02:22Z by `tj@external` through the decision buttons:
  - `pillow-licence: "a"` — *"VocabCard v0.1.0: Pillow's licence is MIT-CMU/HPND, on neither your safe list nor the unsafe list. How should v0.1.0 treat it?: Accept MIT-CMU/HPND for Pillow (recommended)"*.
  - `grid-cards: "b"` — *"VocabCard v0.1.0: how should the schema relate print.grid to print.cards_per_page?: Require cards_per_page <= rows x columns; grid is capacity (recommended)"*.
- **Round 2** — row `qitem-20261231022216-bde6cb0f1a81b1a0`, answered 2026-12-31T05:48Z by `tj@external`:
  - `ccbysa-decks: "a"` — *"VocabCard v0.1.0: may the licence layer reserve CC-BY-SA 4.0 for future deck data, which your safe list does not include?: Accept CC-BY-SA 4.0 for deck data, reserve now (recommended)"*.

**Resolve's own decisions** are the rows above with owner `resolve`; each names the finding's own fix and cost, so a later audit can overturn it deliberately rather than discover it.

### 5.12 Owed amendments and carry-forwards

These are recorded, **not edited into `SPEC.md`** — the lead routes them to the scribe:

1. **`SPEC.md` §8** — the v1.0.0 CI metric says "green on Python 3.9 and 3.12"; decision 1 (3.10+) makes it **3.10 and 3.12**.
2. **`SPEC.md` §5.2** — the planned layout lists `requirements.txt` / `requirements-dev.txt`; the `uv` decision replaces them with `pyproject.toml` + `uv.lock`.
3. **`SPEC.md` §5.2** — the planned layout's `tests/` has no `tests/unit/`; the v0.1.0 test path stays `tests/test_schema.py` (R-11), and v0.2.0 must add a glob covering both or migrate.
4. **`SPEC.md` §5.2 / `docs/handoff/`** — `LICENSES/` gains `Apache-2.0.txt` for the OpenRig-derived subtrees (R-04).
5. **`SPEC.md` §6 and `docs/handoff/`** — the "no network at build or test time" wording is narrowed to runtime (R-16).

## 6. Negative Constraints

- **DO NOT** bundle GPL, AGPL or LGPL libraries or datasets; GCIDE v0.54 is excluded by name.
- **DO NOT** bundle proprietary prep lists (Barron's, Magoosh, Manhattan Prep, Princeton Review, PrepScholar, Oxford 5k).
- **DO NOT** reference `newgeneralservicelist.org`; the `.com` site is the only permitted spelling.
- **DO NOT** call live Wikimedia APIs for batch deck builds; live REST calls are for ad-hoc single-word verification only.
- **DO NOT** vendor `wiktextract`; consume its JSONL output through the standard library.
- **DO NOT** add a JSON deck format, a Typst renderer, or a live-API bulk ingestion path.
- **DO NOT** ship a bundled font family without its SIL OFL 1.1 licence text.
- **DO NOT** render an approved card differently from its approval hash without invalidating the hash.
- **DO NOT** place Wiktionary-derived decks or PDFs under MIT; they are CC-BY-SA 4.0.
- **DO NOT** read the upstream `Eta-Partners/tuckcard` repository; its licence is unconfirmed.
- **DO NOT** declare `.agents/schemas/openrig/**` MIT; it is Apache-2.0 under its own `NOTICE`.
- **DO NOT** add `reuse` to the project's dependencies; it is an external GPL linter run through `uvx`.
- **DO NOT** make a network call in `validate.py`, the schema or the tests at runtime.
- **DO NOT** name SUBTLEX-US in the dependency manifest, the schema or the docs (Q3, row `qitem-20261231021010-7e84abba55f52bb5`).
- **DO NOT** introduce `requirements.txt` or `requirements-dev.txt` as a source of truth (Q2).
- **DO NOT** create product files outside §5.2, or any ledger or lore write beyond this mission's proposed decisions.
- **DO NOT** let a card's `approval_hash` survive an edit to the fields it covers (v0.3.0 enforces it; v0.1.0 keeps the hash nullable).
- **DO NOT** treat this mission as implemented state; nothing in §5 exists until v0.1.0 lands.

## 7. Risks & Mitigation

| Risk | Impact | Mitigation |
|---|---|---|
| Pillow's MIT-CMU/HPND is unapproved when the lock is cut. | An unapproved licence in `uv.lock`; a fabricated licence record at audit. | Person decision (R-01) recorded with package, version, licence and source; the build re-records the locked version. |
| A contradictory `grid` / `cards_per_page` deck ships as valid. | v0.4.0 must break decks v0.1 called valid. | Person decision (R-02) becomes a semantic check and two tests now. |
| The agent-draft policy is inert. | Decks with forbidden synthetic examples pass the only gate. | R-03 semantic check, tested both ways. |
| The REUSE plan mislabels an Apache-2.0 subtree as MIT. | A false copyright assertion; Apache notice terms breached. | §5.7 splits the OpenRig subtrees; `LICENSES/Apache-2.0.txt`; `reuse lint` gate. |
| Gates run outside the lock or on the wrong interpreter. | A green suite that does not prove the build. | `uv run` everywhere; `uv run --python 3.10` exercises the floor (R-05). |
| A later schema change breaks user decks. | Decks authored under v0.1 stop validating. | Compatibility policy in the schema `description` (R-13); versioning deferred to the first breaking change. |
| The scope metric reads cache or `.claude` noise as violations. | A false audit failure, or a rushed managed-block edit. | Recorded baseline; `.gitignore` additions outside the managed block (R-12). |
| `jsonschema` draft mismatch. | Patterns and `$schema` behave differently. | The schema declares 2020-12; the validator constructs `Draft202012Validator` explicitly. |
| No CI until v1.0.0. | A regression lands unnoticed. | The audit runs the four gates by hand per slice. |
| A crafted deck rewrites the terminal or exhausts memory. | Unreadable audit output; a denial of service on the maintainer. | Control-character escaping (R-17); size/alias caps (R-20). |

## 8. Success Metrics

| Metric | Threshold | How it is checked |
|---|---|---|
| `reuse lint` | zero unlicensed, zero ambiguous over the linted tree | `uvx --from 'reuse[charset-normalizer]' reuse lint` in the repo root |
| Tests | 100% pass, including every positive and negative case in §5.5 | `uv run pytest tests/test_schema.py` |
| Declared floor | 100% pass on Python 3.10 | `uv run --python 3.10 pytest tests/test_schema.py` |
| Both manifests parse | 2 of 2 | `uv run python -m json.tool` on each (or `python3 -m json.tool`) |
| Both manifests validate | exit 0 on each; no manifest warnings | `claude plugin validate <path> --strict`, version recorded |
| `validate.py` exit codes | 0 on the valid deck; 1 with the expected path on every negative case | the test module |
| Schema completeness | every handoff field and enum member present, none added | the machine completeness test (R-19) |
| Lint/format | exit 0 | `uv run ruff check .` and `uv run ruff format --check .` |
| Scope | no tracked path outside §5.2 and an unchanged untracked baseline | `git status --porcelain` against the recorded baseline |
| Locked environment | `uv.lock` committed and reproducible | `uv sync --locked` |

## Slices

<!-- BEGIN HACF GENERATED: slices -->
| id | slice | intent |
|---|---|---|
| OPR.0.1.0.1 | slices/01-project-dependencies | Pin the locked Python environment and point every gate at it, on the declared 3.10 floor. |
| OPR.0.1.0.2 | slices/02-reuse-licensing | Declare every linted path's licence and copyright, and state the attribution the product owes, so reuse lint passes and no annotation asserts something false. |
| OPR.0.1.0.3 | slices/03-plugin-manifests | Make the repository load as a Claude Code plugin, gated by the strict manifest validator. |
| OPR.0.1.0.4 | slices/04-deck-schema | Freeze the handoff's deck contract as a strict JSON Schema 2020-12 document with every field, enum, range and cross-field constraint the later stages depend on. |
| OPR.0.1.0.5 | slices/05-deck-validator-and-tests | Reject an invalid deck with one structured line per error and prove every positive and negative contract case in tests that run through the locked environment on the declared 3.10 floor. |
<!-- END HACF GENERATED: slices -->

## Status

- compiled
