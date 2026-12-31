# Red Team Report — v0.1.0 Draft PRD

> **Stage:** Phase 1 (red team), fresh context. The architect's conversation was not seen and no
> question was put to it; this report judges the artifact only.
>
> **Artifact under review:** `spec/active/Draft_PRD.md`, committed as `b0eac98`.
> **Base:** `a86c991` (baseline). **Review date:** 2026-12-31. **Reviewer:** `spec-red-team@vocabcard-hacf`.
>
> **Blast radius: none, and that is a measured statement.** `python3 .agents/scripts/hyper_ledger.py show`
> exits 2 — *"no ledger at spec/compiled/architecture.yml"* — and `spec/compiled/` is empty. The
> code-graph backend is `none` (`hyper_codegraph.py search` returns `status: unsupported`), so there is
> no graph to traverse; the repository holds no product code. This is greenfield: the first measurable
> graph arrives after v0.1.0 lands and `/hyper-discover` runs. Lore is empty
> (`hyper_lore.py list --json` → `[]`), so no CANON or PROPOSED node binds this review, and none is cited.
>
> **Licence-first:** no third-party code or data was read. `Eta-Partners/tuckcard` was not read and its
> licence remains unconfirmed. The only external tool executed was `reuse` (GPL-3.0-or-later, licence
> already stated in the PRD) against throwaway trees in `mktemp` directories, and `claude plugin
> validate` against throwaway manifests.
>
> **Severity key:** `Blocker` — the milestone must not execute as specified until it is fixed or the
> person decides. `High` — a binding rule or a P0 gate is contradicted; decide before resolve compiles.
> `Medium` — real defect or ambiguity with a bounded cost if fixed now. `Low` — hardening or accuracy.

## 1. Inputs, method and what was verified

Read in full: the Draft PRD; `SPEC.md`; `docs/handoff/v0.1.0.md`,
`docs/handoff/VocabCard_Master_Handoff.md`, `docs/handoff/VocabCard_Living_Master_Plan.md`;
`AGENTS.md`; `.agents/rules/{python,testing,package-management}.md`;
`.agents/config/safe_licences.yml`; `.gitignore`; the skill
`.agents/skills/hyper-redteam/SKILL.md`.

Checks run on 2026-12-31 (this is evidence, not a substitute for the builder's proof):

| Check | Result |
|---|---|
| `python3 .agents/scripts/hyper_lore.py list --json` | `[]` — no lore nodes |
| `python3 .agents/scripts/hyper_ledger.py show` | exit 2, no ledger |
| `python3 .agents/scripts/hyper_codegraph.py search --pattern validate --json` | `status: unsupported`, `backend: none` |
| `git ls-files \| wc -l` | **184** tracked; **156** under `.agents/`; 9 under `docs/` |
| `git status --porcelain` | `?? .claude/` — **54 untracked, not ignored files** (commands + settings) |
| Host toolchain | Python 3.10.22, uv 0.12.8, Claude Code 2.1.358, `reuse` not on `PATH` |
| `claude plugin validate <plugin> --strict` on the §5.6 manifest | exit 0; only the plugin-directory README notice and missing-icon warning, both suppressed by not running `--profile directory` |
| `claude plugin validate <plugin> --strict --profile directory` | exit 1 (missing README) — confirms why that profile is deliberately out of scope until v1.0.0 |
| `claude plugin validate .claude-plugin/marketplace.json --strict` on the §5.6 manifest | exit 0 |
| `uvx --from 'reuse[charset-normalizer]' reuse --version` | reuse 6.3.0; the PRD's command works on this host |
| `reuse lint`, annotation with `SPDX-License-Identifier` but no `SPDX-FileCopyrightText` | **fails**: "Files with copyright information: 0 / 1" |
| `reuse lint`, one untracked, non-ignored file present | **counted and linted** (`3 / 3` when three such files existed) |
| `reuse lint`, `path = "**"` MIT block plus `path = "data/**"` CC-BY-SA-4.0 block | compliant; both expressions used, no ambiguity error |

The PRD's manifest claim therefore holds on this CLI version, and the REUSE command it records is
reproducible. Two assumptions behind its REUSE plan do not hold as written; they are R-04 and R-15.

## 2. Findings summary

| ID | Severity | PRD location | Finding |
|---|---|---|---|
| R-01 | **Blocker** | §5.8, §5.11.6 | Pillow is licensed MIT-CMU (HPND), which is **not** on the project's safe list; §5.8's claim that every dependency is MIT/BSD/Apache-2.0 is false, and pinning Pillow puts an unapproved licence in `uv.lock`. |
| R-02 | **High** | §5.3 "Known tension", §7 | Deferring the `grid` / `cards_per_page` contradiction ships a contract that accepts decks no renderer can honour; v0.4 must later break decks v0.1 called valid. |
| R-03 | **High** | §5.3, §5.4 step 4 | `source_policy.allow_agent_draft_examples` is enforced nowhere: a deck can carry `example_source: agent_draft` while the policy says `false`, and every v0.1 gate passes it. |
| R-04 | **High** | §5.7, §5.10, §8 | The REUSE plan covers "every tracked path" but `reuse lint` also lints untracked-not-ignored files (`.claude/**`, 54 files) and resolve-created `missions/**`/`spec/**`; every annotation must carry `SPDX-FileCopyrightText`; and a catch-all MIT block would silently license future CC-BY-SA deck data as MIT. |
| R-05 | **High** | §8, §5.10 | The gates are written as bare `pytest`/`ruff`, not `uv run pytest`/`uv run ruff` as the binding rules require, so the milestone gate can test an environment the lock does not describe; the declared 3.10 floor is never exercised. |
| R-06 | Medium | §5.3, §6 | Provenance and policy fields are unconstrained strings: `definition_url` accepts `javascript:`/`data:` schemes, `definition_dump_date` accepts anything, and licence/POS strings may be empty, so the only gate cannot stop a deck whose attribution is blank or whose URL is unsafe to render at v0.4. |
| R-07 | Medium | §5.3 card `n`, handoff v0.1.0 | "unique within the deck" leaves multi-week numbering undefined; the v0.6 starter decks are multi-week, so per-week numbering (a natural author choice) is rejected, and whether `n` is displayed is unstated. |
| R-08 | Medium | §5.4, §5.5, US-V010-03 | The error contract has gaps: unreadable deck, invalid/unreadable schema, duplicate YAML keys and parser messages spanning several lines are unspecified or untested; jsonschema's `additionalProperties` error path is the parent (`cards[0]`), not the property, so the planned test can assert the wrong path. |
| R-09 | Medium | §5.4 step 2 | The YAML loader is not pinned (implementation, YAML version, duplicate-key policy, alias limits), so identical decks can parse differently across hosts and a duplicate key can pass or fail by accident. |
| R-10 | Medium | §5.6, §8, US-V010-02 | The manifest gate depends on an external CLI whose version is not recorded; it passed on 2.1.358 but nothing in the proof says which behaviour was verified. |
| R-11 | Medium | §5.11.1 | The `tests/test_schema.py` vs `tests/unit/` conflict is flagged and deferred; deferring means v0.2 restructures tests or the project carries a permanent, documented exception to an always-on rule. |
| R-12 | Medium | §5.11.11, §8 "Scope" | The scope metric ("zero files outside §5.2, by `git status`") is already false before the build (untracked `.claude/`) and after any test run (`.pytest_cache/`, `.ruff_cache/`, `.venv/`), and the ignore list adds only two entries. |
| R-13 | Medium | §5.11.2, §5.3 | No compatibility/versioning policy accompanies a strict schema; later field additions will be rejected by earlier validators, and new required fields will invalidate decks users already authored. |
| R-14 | Medium | §5.7 `DATA_ATTRIBUTION.md` | The file asserts third-party data licences (Wiktionary, OEWN, Tatoeba) inherited from the handoff; no licence check is recorded for any of them, contrary to the licence-first rule, and it does not say the kaikki dumps are never committed. |
| R-15 | Medium | §5.7, §5.11.9 | `SPDX-FileCopyrightText` is mandatory for every REUSE annotation (verified), and the single holder `2026 VocabCard contributors` misattributes HACF-authored toolchain files, whose own LICENSE is `Copyright (c) 2026 Thomas Mustard`. |
| R-16 | Medium | §3 out-of-scope | "Any network call at build or test time" is false as written: `uv sync`, `uv add` and `uvx ... reuse lint` are network calls in the build (this review's reuse run downloaded it). |
| R-17 | Low | §5.4 step 3 | Error output embeds raw deck values; a crafted deck can carry ANSI/OSC escapes or newlines into the maintainer's terminal and into the one-error-per-line output contract. |
| R-18 | Low | §5.1 | The counts are stale and slightly wrong: 184 tracked files today (the PRD's own commit added the 184th), 156 under `.agents/` — not "170+ of the 183". |
| R-19 | Low | §8 "Schema completeness" | Completeness is a human review row; a machine check of the property and enum sets would turn "no additions, no omissions" into a gate. |
| R-20 | Low | §5.4, §5.5 | No deck size bound and no alias-expansion guard; local trust keeps this Low, but a 1 KB YAML alias bomb can exhaust memory before any schema error is produced. |

Counts: **1 Blocker, 4 High, 11 Medium, 4 Low — 20 findings.**

## 3. Findings in detail

### R-01 — Pillow's licence is not on the person's safe list (Blocker)

**Rests on:** Draft §5.8 ("Every candidate dependency is on the project's safe list … Pillow
(MIT-CMU)") and §5.11.6 (Pillow pinned now); `docs/handoff/v0.1.0.md` "Reuse / Dependency Boundaries";
`.agents/config/safe_licences.yml`; the person's licence-first rule.

**What is wrong.** Pillow's declared licence is MIT-CMU — the Historical Permission Notice and
Disclaimer (HPND) — not the MIT licence text. The project's safe list enumerates MIT, BSD-2-Clause,
BSD-3-Clause, Apache-2.0, ISC, Zlib, PSF-2.0, Unlicense, 0BSD, CC0-1.0 and BSL-1.0 (plus CC-BY-4.0 for
data only). HPND and MIT-CMU appear on neither list, and the rule is explicit: anything on neither
list is not safe until the person says otherwise. §5.8 therefore asserts a safety fact that is not
true, and §5.11.6 pins the package anyway.

**Failure scenario.** v0.1.0 commits `uv.lock` containing Pillow; the audit's licence record either
repeats the false claim (a fabricated check) or contradicts the PRD. The person's hard rule is broken
by the artifact, not by a later mistake.

**Fix and cost.** (A) Put the HPND question to the person once: accept MIT-CMU/HPND for Pillow, and
record the answer as a decision — zero code change, one row. (B) Drop Pillow from the v0.1.0 pin and
pin it at v0.4.0 when the renderer first imports it — two lines and one recorded deviation from
handoff §"Reuse / Dependency Boundaries" and §5.11.6. (C) Replace the renderer library — large, and a
Tuckcard-parity break. Recommend A, else B. Do not proceed on the current §5.8 sentence. Also record
the check as the rule requires: package, version, licence, and how it was read.

### R-02 — The `grid` / `cards_per_page` contradiction is deferred, not resolved (High)

**Rests on:** Draft §5.3 "Known tension" and §7 risk row; handoff `v0.1.0.md` print fields; SPEC
"Product Context" ("One double-sided sheet is one week's study") and §5.5.

**What is wrong.** The schema will accept `grid: 2x2` with `cards_per_page: 12`. The PRD records the
tension and assigns it to the v0.4.0 renderer. But the schema is the contract every deck is written
against between v0.1.0 and v0.4.0; deferring means contradictory decks are *valid* for at least three
versions, and v0.4.0 must then silently ignore one field, derive one from the other, or reject decks
that v0.1.0 accepted. The last option is a breaking change after six starter decks and possibly user
decks exist.

**Failure scenario.** A teacher authors `grid: 2x2, cards_per_page: 8` in v0.2.0; `validate.py` passes;
v0.4.0 either prints four cards per sheet (ignoring the requested eight) or refuses to render a deck
the project told them was valid.

**Fix and cost.** Keep both fields (the handoff requires them) and add a semantic check in
`validate.py` now: either `cards_per_page == rows × columns` of `grid`, or
`cards_per_page <= rows × columns` with a documented precedence. Add one positive and one negative
test. If the intent is that `grid` alone determines capacity, deprecate `cards_per_page` in v0.2.0 with
a version. Cost now: one function and two tests. Cost later: a schema version, a migration, and
re-authoring.

### R-03 — `allow_agent_draft_examples` gates nothing (High)

**Rests on:** Draft §5.3 `source_policy` and §5.4 step 4 (the complete list of semantic checks); SPEC
US-004, US-006 and §7 risk row; handoff constraint 7.

**What is wrong.** A deck may declare `allow_agent_draft_examples: false` and every card may carry
`provenance.example_source: agent_draft`; JSON Schema does not express this cross-field rule, and
`validate.py`'s semantic checks are only duplicate `n`. The policy field is decorative. v0.3.0's
`lint.py` is the next gate, and decks may be authored and approved before it exists.

**Failure scenario.** An author who does not want synthetic examples receives a deck full of them;
the only gate in the repository said it was valid. The human sign-off is the product's trust
mechanism, and the field that is supposed to inform it is inert.

**Fix and cost.** One semantic check: if any card has `example_source: agent_draft` while
`source_policy.allow_agent_draft_examples` is false, emit one structured error at
`cards[i].provenance.example_source`. Add both directions as tests. Cost: roughly eight lines and two
tests now; later it is a breaking gate on decks already approved.

### R-04 — The REUSE plan does not cover what `reuse lint` actually lints (High)

**Rests on:** Draft §5.7, §5.10, §8, and the Q4 consequence "one MIT layer over every tracked file";
verified reuse 6.3.0 behaviour.

**What is wrong.** Four facts, measured:

1. Every annotation block must carry `SPDX-FileCopyrightText` as well as
   `SPDX-License-Identifier`; a licence-only block fails (`Files with copyright information: 0 / 1`).
   The PRD's §5.7 speaks only of licences; §5.11.9 names a copyright holder but does not require it in
   each block.
2. `reuse lint` counts **untracked, non-ignored** files. `.claude/` is untracked and not ignored today:
   **54 files** (commands plus settings). They will be linted and are not in the annotation plan.
3. Resolve creates `missions/<m>/SPEC.md` and slices and `spec/active/` reports before execute runs;
   these are tracked-or-linted files that the v0.1.0 audit sees, and none is mentioned.
4. A catch-all `path = "**"` MIT block passes the gate and would silently declare the v0.6.0 starter
   decks (CC-BY-SA 4.0) as MIT — the exact licence drift the gate exists to prevent. A separate
   `data/**`-style block does coexist without ambiguity under the default closest-path precedence
   (verified), but the plan has to write it.

`REUSE.toml` itself and `LICENSES/` are excluded from the per-file counts (verified); that part of the
PRD is right.

**Failure scenario.** The builder annotates only §5.2 paths plus `.agents/**`; `reuse lint` fails at
audit on 54 `.claude` files and on the mission specs resolve just created. Or the builder uses `**`
to make it pass, and v0.6.0's decks inherit MIT without anyone editing the file.

**Fix and cost.** Write the annotation plan now as path groups, each with copyright: toolchain
(`.agents/**`, `AGENTS.md`, `CLAUDE.md`, `HACF-uninstall.sh`, `.agentignore`, `.gitignore`), product,
`docs/handoff/**`, project state (`SPEC.md`, `lore/**`, `lore_hypergraph.yml`, `project.yaml`,
`workspace.yaml`, `spec/**`, `missions/**`), `.claude/**` (MIT, or decide it stays out of the published
tree and ignore it), and a reserved deck-data group (`plugins/vocabcard/skills/vocab-core/examples/**`
and any future deck path) at CC-BY-SA 4.0. Record that `REUSE.toml` and `LICENSES/` need no entries.
Cost: about fifteen lines now; later it is a re-annotation plus a re-audit.

### R-05 — The milestone gate is not run through the locked environment (High)

**Rests on:** Draft §8 and §5.10 (`pytest tests/test_schema.py`, `ruff check .`,
`ruff format --check .`); `.agents/rules/testing.md` ("Manager: `uv run pytest`"; both ruff commands
"`uv run`"); `.agents/rules/package-management.md` ("Run scripts via `uv run <script>`").

**What is wrong.** The binding, always-on rules require execution through `uv`; the PRD's gate
commands are bare. On this host a bare `pytest` may not exist, or may be a global install with
different package versions than `uv.lock`; either way the green metric does not prove the locked
environment. Separately, nothing exercises the declared 3.10 floor: `uv run` chooses a suitable
interpreter, and the inventory forbids the `.python-version` file that would pin one.

**Failure scenario.** The suite passes against a globally installed `jsonschema` while `uv sync`
resolves a different version; the v1.0.0 CI on 3.10/3.12 then fails on a build that was declared green.

**Fix and cost.** Change the three metric rows and the checklist to `uv run pytest
tests/test_schema.py`, `uv run ruff check .`, `uv run ruff format --check .`, and exercise the floor
with `uv run --python 3.10 pytest tests/test_schema.py` (no new file, so the inventory is respected).
Cost: four strings.

### R-06 — Provenance and policy fields accept anything (Medium)

**Rests on:** Draft §5.3 (field table), §6 (no Wiktionary text under MIT; attribution at print);
SPEC US-009; handoff `v0.1.0.md` field list.

**What is wrong.** The schema types are strings with no constraints:

- `definition_url` — accepts `javascript:alert(1)`, `data:…`, `file:///…`, or plain junk. At v0.4.0
  this provenance is available to the renderer and to any link it emits.
- `definition_dump_date` — accepts `"yesterday"`; `format` is annotation-only under the default
  validator, so a pattern plus a real-date semantic check is the only enforcement.
- `definition_license`, `example_license`, `source_policy.license` — may be empty. A deck carrying
  Wiktionary-derived text with `definition_license: ""` validates today; the printed sheet's
  attribution (US-009, P0) then depends on data the only gate never checked.
- `part_of_speech` — any string, including empty. The free-string decision is sound, but no vocabulary
  is recorded, so v0.3.0's linter must invent one.

**Failure scenario.** A deck imported from a colleague contains `definition_url:
"javascript:fetch('…')"` and `definition_license: "MIT"` over Wiktionary text. v0.1.0 says valid; the
v0.4.0 renderer embeds the URL and prints no CC-BY-SA credit.

**Fix and cost.** `definition_url`: `pattern: "^https://"` (test a `javascript:` URL rejected).
`definition_dump_date`: `pattern: "^[0-9]{4}-[0-9]{2}-[0-9]{2}$"` plus a semantic real-date check.
`definition_license`, `example_license`, `source_policy.license`: `minLength: 1`; record the accepted
licence vocabulary in the schema `description` for v0.3.0. `part_of_speech`: `minLength: 1`, and name
the Wiktextract POS vocabulary in `description` without turning it into a rejecting enum. Cost: five
constraints and tests now; a breaking change later.

### R-07 — `n`'s scope is undefined for multi-week decks (Medium)

**Rests on:** Draft §5.3 card table; handoff `v0.1.0.md` ("n: integer >= 1 (unique within deck)");
SPEC "Product Context" and the v0.6.0 metric (196 words across six decks).

**What is wrong.** The product model is one sheet per week, and the starter decks are multi-week, so a
grade-band deck will hold several weeks of cards. If an author numbers each week 1..8 — the natural
reading of "card 3 of this week" — the deck is rejected as duplicate `n`, because uniqueness is
deck-wide. If numbering is global, the renderer must know whether it prints `n` or recomputes a
per-week display number. Neither is stated.

**Failure scenario.** The first multi-week starter deck is authored per week, fails validation, and
someone "fixes" it by relaxing the uniqueness check — losing the check that catches copy-paste
duplicates.

**Fix and cost.** State in §5.3 that `n` is unique and contiguous-or-not across the whole deck and
global across weeks (or make it per-`week` and say so), say whether the renderer displays it, and add
a negative test with a second week reusing `n`. Cost: one sentence and one test now; changing it after
decks exist means renumbering.

### R-08 — The error contract and its tests have five gaps (Medium)

**Rests on:** Draft §5.4 steps 1–5, §5.5 negative list, US-V010-03.

**What is wrong.**

1. An unreadable deck (missing path, permission denied, non-UTF-8 bytes) has no specified output. An
   uncaught `OSError` gives a traceback and exit 1, which is not "one structured line".
2. An invalid or unreadable `--schema` has a contract but no test in §5.5, so the branch can rot.
3. `ruamel.yaml` parser messages are multi-line (they carry a problem mark and context). The contract
   says one line per error; the builder must flatten the message explicitly.
4. jsonschema reports `additionalProperties: false` at the **parent** path (`cards[0]`), naming the
   extra property in the message. §5.5 says the unknown-property test asserts "the expected path"
   without saying which; a test expecting `cards[0].sentence` will fail.
5. No test runs `validate.py` without `--schema`, so a broken default schema path (the sibling
   lookup) is invisible to the suite even though it is the path users take.

**Failure scenario.** The suite is 100% green and a user's first run on a missing file prints a
traceback; or the shipped schema breaks while every test passes a private test schema.

**Fix and cost.** Add the five cases to §5.5 and pin the expected path for `additionalProperties` as
the parent. Cost: about five tests and one sentence.

### R-09 — The YAML loader is not pinned (Medium)

**Rests on:** Draft §5.4 step 2 ("`ruamel.yaml`'s safe loader").

**What is wrong.** "Safe loader" is not a specification. The implementation (pure Python vs the C
parser), the YAML version (1.2 vs 1.1 changes `yes/no/on/off` and timestamps), duplicate-key behaviour
(raise vs last-wins, and which exception reaches the one-line handler), merge keys, and alias
expansion limits are all unstated. The ruamel version is pinned only indirectly through `uv.lock` and
is not recorded in the proof. Duplicate mapping keys are the dangerous one: a deck with two `cards:`
keys is a silent authoring error if the loader keeps the last.

**Failure scenario.** The same deck validates on one host and not another, or a duplicated key is
silently dropped and the deck is approved with the wrong cards.

**Fix and cost.** Specify `YAML(typ="safe", pure=True)` (deterministic across platforms), an explicit
YAML version, duplicate keys as a structured `(document):` error, merge-key policy, and an alias cap
(R-20). Add a duplicate-key test. Record the ruamel version in the proof. Cost: a few lines and two
tests now.

### R-10 — The manifest gate is tied to an unrecorded external CLI (Medium)

**Rests on:** Draft §5.6, §8 metric row, US-V010-02.

**What is wrong.** Both manifests pass `claude plugin validate --strict` on Claude Code 2.1.358
(verified in a throwaway tree, with the `license` field present). The PRD records that verification but
not the version, and the CLI is a fast-moving product: a later release can add a required field or
change a warning into an error, turning a green build red with no repository change. The PRD also
states `--profile directory` is not run in v0.1.0 — correct, and that is the only reason the missing
README is not a failure (verified: it exits 1 under that profile).

**Failure scenario.** The builder's machine has a newer CLI; the gate fails on a manifest the PRD
declared valid; the team spends a cycle discovering that the gate is version-dependent.

**Fix and cost.** Record `claude --version` and the exact commands in the proof beside the reuse
version; state that the gate is manifest-only and that README/icon enter at v1.0.0. Cost: one line.

### R-11 — The test-path conflict is deferred (Medium)

**Rests on:** Draft §5.11.1; `.agents/rules/testing.md` (unit tests under `tests/unit/`); handoff
`v0.1.0.md` acceptance criteria and SPEC §5.2 (both name `tests/test_schema.py`).

**What is wrong.** The PRD flags the conflict honestly and then defers it to "red team/resolve before
v0.2.0". Deferring is the risk: v0.2.0 will create `tests/unit/` for per-module tests, leaving
`tests/test_schema.py` as the only exception, or moving it and breaking the handoff's acceptance
wording and any CI glob. A deliberate deviation is acceptable; an undecided one is not.

**Failure scenario.** v0.2.0's CI globs both directories, one of them is wrong, and the schema tests
stop running without anyone noticing.

**Fix and cost.** Decide at resolve, now: keep `tests/test_schema.py` and record the rule deviation in
the mission's negative space and as a decision the person approves; or move to
`tests/unit/test_schema.py` and amend the acceptance sentence. Cost: one path now; a move and doc
edits later.

### R-12 — The scope metric cannot be measured as written (Medium)

**Rests on:** Draft §8 "Scope" row and §5.11.11; `.gitignore` (HACF managed block).

**What is wrong.** "Zero files created outside §5.2 — `git status` at audit" is false before the build:
`.claude/` is untracked and not ignored (54 files). It is false after any test run:
`.pytest_cache/`, `.ruff_cache/` and `.venv/` are created, and §5.11.11 adds only `.venv/` and
`__pycache__/`. The HACF managed `.gitignore` block cannot be edited (correctly stated), so the
additions must go outside it — and the list is incomplete.

**Failure scenario.** The audit sees untracked cache and `.claude` entries, calls them scope
violations, and either fails the milestone or forces a rushed ignore-list edit at audit time. A builder
under pressure may also edit the managed block, which the PRD forbids.

**Fix and cost.** Record a `git status --porcelain` baseline before the build; extend `.gitignore`
outside the managed block with `.venv/`, `__pycache__/`, `.pytest_cache/`, `.ruff_cache/`, `.coverage`,
`dist/`, `*.egg-info/`; define the metric as "no tracked path outside §5.2 and an unchanged untracked
baseline". Cost: one baseline record and five ignore lines.

### R-13 — No compatibility policy for a strict schema (Medium)

**Rests on:** Draft §5.11.2 (`additionalProperties: false` everywhere), §5.3, US-V010-04; the plugin's
user-authored decks.

**What is wrong.** Every object is strict and the deck has no version field. Any later field addition
makes a newer deck invalid under the v0.1.0-era schema (users who downgrade, or any tool pinned to an
older schema, reject it); any later *required* field invalidates decks users already authored. "Every
reader ships in this repository" is true for one release, not across releases, and the PRD does not say
whether additions are optional-only or how removal/narrowing is versioned.

**Failure scenario.** v0.4.0 adds a required `sense_id`; every deck authored under v0.1–v0.3 stops
validating, and there is no version marker to migrate them by.

**Fix and cost.** Record the policy now — new fields optional; removal, renaming or enum narrowing
requires a schema version and a migration; the schema's `description` states it. If resolve wants a
top-level `deck_version`, that is a handoff deviation to record. Cost: one paragraph now; a versioned
schema and migration later.

### R-14 — `DATA_ATTRIBUTION.md` promises licences nobody has checked (Medium)

**Rests on:** Draft §5.7; SPEC US-009 and §2; the licence-first rule ("Record each check where the
work is recorded: the package, its version, the licence, and how you read it").

**What is wrong.** The file will state that Wiktionary contributors, Open English WordNet 2026 and
Tatoeba impose specific obligations. Those licence facts are inherited from the handoff; no check of
the publishers' licence statements is recorded anywhere in the PRD. A public attribution file is a
legal promise, and the project's own rule says the check goes in the record before the claim. The file
also does not say that the kaikki dumps are never committed — only derived decks are CC-BY-SA — which
a reader can easily misread.

**Failure scenario.** The attribution file misstates OEWN's licence or omits a required credit; the
mistake reaches a printed sheet because it was authored from a summary rather than the source
statement.

**Fix and cost.** Record the three checks (dataset, version/date, licence, URL read, date) before the
file asserts them, or ship v0.1.0's file with a "verified at v0.2.0 when first used" note; add one
sentence that the dumps stay out of the repository. Cost: three small checks; the file is worth doing
correctly once.

### R-15 — The toolchain block needs its own copyright line (Medium)

**Rests on:** Draft §5.7 and §5.11.9; HACF's own `LICENSE` (MIT, "Copyright (c) 2026 Thomas Mustard");
verified reuse requirement that every annotation carry copyright.

**What is wrong.** A single holder, `2026 VocabCard contributors`, over the toolchain block asserts
something untrue about files HACF authored. REUSE annotations are copyright assertions, not just
licence labels; the person's rule (Q4) settled the *licence* for those files, not who holds their
copyright. Lint passes either way, which is why this needs a decision rather than discovery.

**Failure scenario.** The published repository attributes HACF's files to "VocabCard contributors";
a reviewer notices, and the licence layer's credibility is spent on a detail that cost one line.

**Fix and cost.** In the toolchain annotation block, use
`SPDX-FileCopyrightText = "2026 Thomas Mustard"` (or the person's preferred line), keeping the
product block at `2026 VocabCard contributors`. Cost: one line. If the person prefers one holder
everywhere, that is their call to record.

### R-16 — "No network call at build or test time" is false as written (Medium)

**Rests on:** Draft §3 out-of-scope bullet; §5.7 (`uvx … reuse lint`); §5.8 (`uv`).

**What is wrong.** The build needs the network: `uv sync`/`uv add` fetch packages, and
`uvx --from 'reuse[charset-normalizer]' reuse lint` fetches reuse (this review's run did). The sentence's
intent — the validator, schema and tests are offline at runtime — is right and worth keeping; as
written, an audit can read it as a constraint the build immediately violates.

**Failure scenario.** The audit charges the build with a scope violation for installing its own
dependencies, or the builder avoids `uv sync` to stay "compliant" and gates in the wrong environment
(compounding R-05).

**Fix and cost.** Reword: "No network call in `validate.py`, the schema, or the tests at runtime;
dependency installation and the REUSE linter are build-time steps that use the network and are
recorded with their versions." Cost: one sentence.

### R-17 — Error output can carry terminal control sequences (Low)

**Rests on:** Draft §5.4 step 3 (messages printed to stderr), §5.5.

**What is wrong.** jsonschema messages embed offending values (enum and type errors quote the
instance). A deck with `\u001b[2J` or an OSC sequence in `title` or `example_source` causes those bytes
to be written to the maintainer's terminal when validation fails. Newlines in values also break the
one-line-per-error contract the tests rely on.

**Failure scenario.** A deck received from someone else clears or rewrites the terminal on a
validation failure, or makes the test output unparseable.

**Fix and cost.** Escape control characters (or print `repr` of embedded values) in the error
formatter; add one test. Cost: one helper.

### R-18 — The starting-point counts are stale (Low)

**Rests on:** Draft §5.1 (183 tracked files; "170+ of the 183" are the HACF install).

**What is wrong.** `git ls-files` reports 184 tracked files today — the PRD's own commit made it
184 — with 156 under `.agents/`, 9 under `docs/`, and 54 untracked-but-linted files under `.claude/`.
"170+" is not accurate for the install. None of this changes the plan, but the audit should not repeat
a checkable number that is wrong.

**Fix and cost.** State 184 tracked, 156 under `.agents/`, and the `.claude/` set separately; re-measure
at audit. Cost: one sentence.

### R-19 — Schema completeness is a human gate (Low)

**Rests on:** Draft §8 "Schema completeness" row; US-V010-04.

**What is wrong.** "Field-by-field review at audit" is a judgment call. A missing enum member or a
renamed field can pass a tired review; the tests assert the members that exist, not that the set is
complete.

**Failure scenario.** `type_scale` loses a member, every test stays green, and the renderer later
rejects a deck that uses it.

**Fix and cost.** One test that compares the schema's property-name sets and enum lists to a literal
copy of the handoff's lists. Cost: about thirty lines; turns a judgment into a gate.

### R-20 — No size bound or alias guard (Low)

**Rests on:** Draft §5.3 (`cards` array unbounded), §5.4 step 2.

**What is wrong.** `cards` has no `maxItems`, and YAML alias expansion is unbounded. A 1 KB deck using
anchors can expand to gigabytes before the schema sees it. The audience is local authors, which is why
this is Low, but the deck format will later accept files from other people.

**Fix and cost.** A `maxItems` (for example 1000, stated as a deliberate product bound) and an alias
count/expansion guard in the loader (see R-09). Cost: one line and a small loader option.

## 4. Per-section analysis

### §1 — Introduction & Goals

* **Clarifying Questions.**
  * What does "admissible to the v0.2.0+ pipeline" mean when a deck validates but is internally
    contradictory (`grid` vs `cards_per_page`, R-02) or violates the deck's own policy (`agent_draft`
    vs `allow_agent_draft_examples`, R-03)? If the schema is the one authoritative contract, it has to
    carry the cross-field invariants or name where they live.
  * Is the contract intended to serve user-authored decks across plugin versions (R-13), or only decks
    authored in the same release as the validator?
  * Does "publishable" include the untracked `.claude/` set and the resolve-authored `missions/` tree,
    both of which `reuse lint` sees (R-04)?
* **What-If Scenarios.**
  * A deck validates in v0.1.0, is signed off, and v0.4.0 cannot render it; the author is told a
    different answer by each version.
  * A deck written on v0.4.0 is run through a v0.1-era validator (a pinned tool, a downgraded plugin)
    and rejected with no version marker to explain why.
  * The printed PDF omits an attribution because `definition_license` was empty and nothing checked
    it (R-06, R-14).
* **Points for Improvement.**
  * Make "one authoritative contract" mean fields **and** cross-field invariants, with the invariants
    located in the validator by name (R-02, R-03, R-06).
  * State the compatibility policy in the schema's `description`, not only in the PRD (R-13).

### §2 — Confidence Mandate

* **Clarifying Questions.**
  * Which list governs the safe-licence claim: the PRD's parenthetical "MIT, BSD, Apache-2.0" or the
    project's rendered `.agents/config/safe_licences.yml`? Pillow's MIT-CMU/HPND is on neither (R-01).
  * Was any check actually made of Pillow's licence metadata before §5.8 asserted it is safe? The PRD
    cites none.
  * Who records the data-licence checks behind `DATA_ATTRIBUTION.md` (R-14), and which copyright line
    does the toolchain block carry (R-15)?
* **What-If Scenarios.**
  * The audit opens Pillow's licence and finds MIT-CMU; the PRD's confidence claim ("all four
    answered", 9/10) is undermined by a checkable error rather than an uncertainty.
  * A later reader treats `2026 VocabCard contributors` as the copyright holder of the HACF install.
  * The Q4 decision is quoted as closing the licence question for the toolchain, while the annotation
    also asserts authorship; the two are not the same question.
* **Points for Improvement.**
  * Correct §5.8; replace "every candidate dependency is on the safe list" with a per-package table
    (package, version, licence, how read), the form the person's rule asks for.
  * Re-measure the §5.1 counts before the audit (R-18).

### §3 — Scope

* **Clarifying Questions.**
  * Does "any network call at build or test time" cover `uv sync`, `uv add` and `uvx … reuse lint`
    (R-16)? If yes, the build as specified violates its own scope.
  * Is the `.claude/` set part of the published tree? If not, it must be ignored or annotated anyway,
    because `reuse lint` lints it (R-04, R-12). Is the `missions/` tree (created by resolve, not by
    this feature) in or out of the annotation plan? It is in the lint output.
  * Is the test-path deviation settled here or at resolve (R-11)?
* **What-If Scenarios.**
  * Resolve commits `missions/<m>/SPEC.md` and its slices before execute begins; the v0.1.0 audit
    runs `reuse lint` and fails on files the builder never created (R-04).
  * A test run leaves `.pytest_cache/` at the root; the scope metric reads it as a created file
    (R-12).
  * A builder, blocked by the untracked baseline, edits the HACF managed `.gitignore` block to make
    the metric pass — the one thing §5.11.11 forbids.
* **Points for Improvement.**
  * Replace the out-of-scope network sentence with the runtime scope it actually means (R-16).
  * Define the annotation path set (R-04) and the scope metric against a recorded baseline (R-12).
  * Settle the test path here rather than at v0.2.0 (R-11).

### §4 — User Stories (Atomic)

* **Clarifying Questions.**
  * US-V010-03: for an unknown property, is the asserted path the parent (`cards[0]`) or the property
    (`cards[0].sentence`)? jsonschema emits the parent; the story and §5.5 leave it open (R-08).
  * US-V010-03: does the acceptance set include the unreadable-deck and invalid-schema cases, or only
    the 13 deck-content cases (R-08)?
  * US-V010-04: does "no additions" mean no fields, or no constraints? `additionalProperties`,
    `minItems` and the hash pattern are additions of constraint, recorded in §5.11 (R-19).
  * US-V010-02: which `claude plugin validate` version is the acceptance gate (R-10)?
* **What-If Scenarios.**
  * All 13 negative cases pass, the default schema path is broken, and every real user hits it first
    (R-08 gap 5).
  * US-V010-04's completeness check passes by inspection while an enum member is missing (R-19).
  * A deck with `agent_draft` examples and the policy set to false satisfies every story as written
    (R-03).
* **Points for Improvement.**
  * Add acceptance for unreadable deck, invalid schema, duplicate YAML keys and the agent-draft
    policy (R-03, R-08).
  * Make US-V010-04's completeness machine-checkable (R-19), and name the CLI version in US-V010-02
    (R-10).

### §5.1–5.2 — Starting point and file inventory

* **Clarifying Questions.**
  * Are the counts meant as a measured baseline for the audit? They are stale by one and the "170+"
    is not what `git ls-files` says (R-18).
  * Is `uv.lock` in the annotation plan as well as the inventory? It is a tracked file and needs a
    block (R-04).
  * Is `.claude/` expected to be untracked at audit, and is it part of what is published (R-04,
    R-12)?
* **What-If Scenarios.**
  * The builder creates every file in §5.2 and nothing else, and still fails the scope metric because
    of the pre-existing untracked baseline (R-12).
  * A generated `uv.lock` lands after `REUSE.toml` is written and is not covered by a narrow block
    (R-04).
* **Points for Improvement.**
  * State the measured counts and their date; re-measure at audit (R-18).
  * Enumerate annotation groups, including generated files (`uv.lock`) and the untracked set (R-04).

### §5.3 — `deck.schema.json` contract

* **Clarifying Questions.**
  * What does `cards_per_page` mean when it disagrees with `grid` (R-02)?
  * Is `n` global across weeks or per week, and does the renderer display it (R-07)?
  * May `definition_license`, `example_license`, `source_policy.license` and `part_of_speech` be empty
    (R-06)? What is the accepted POS vocabulary for v0.3.0's linter (R-06)?
  * Is `allow_agent_draft_examples` enforced by anything (R-03)?
  * Are later field additions required or optional, and how is a removal versioned (R-13)?
* **What-If Scenarios.**
  * A deck carries `definition_url: "javascript:…"` and a `data:` URI; the schema accepts both (R-06).
  * `definition_dump_date: "last spring"` passes the only gate (R-06).
  * `grid: 2x2, cards_per_page: 12` validates and is approved (R-02).
  * Week 2's first card is `n: 1`; the deck is rejected as a duplicate (R-07).
  * A card has `example_source: agent_draft` under a deck that forbids it (R-03).
* **Points for Improvement.**
  * Add the cross-field invariants as named semantic checks in the validator, tested both ways
    (R-02, R-03).
  * Constrain the provenance fields (R-06); define `n`'s scope (R-07); record the compatibility policy
    in the schema (R-13).

### §5.4–5.5 — `validate.py` and `tests/test_schema.py`

* **Clarifying Questions.**
  * What is the exact output for an unreadable deck, an invalid schema, a duplicate YAML key, and an
    `additionalProperties` error (R-08)?
  * Is the parser message flattened to one line, and does the contract survive multi-line messages
    (R-08)?
  * Which loader options are fixed: pure Python, YAML version, duplicate keys, merge keys, alias cap
    (R-09, R-20)?
  * Is `validate.py` ever run without `--schema` in the suite (R-08 gap 5)?
  * Are control characters escaped before printing (R-17)?
* **What-If Scenarios.**
  * A missing file produces a traceback where the contract promises one structured line (R-08).
  * `ruamel` raises `DuplicateKeyError`, the handler catches only `YAMLError`, and the user sees a
    traceback (R-08, R-09).
  * A crafted deck clears the terminal while printing an enum error (R-17).
  * A 1 KB alias bomb consumes memory before validation starts (R-20).
* **Points for Improvement.**
  * Add the five error-contract tests and pin the `additionalProperties` path (R-08).
  * Pin the loader and test duplicate keys (R-09); escape output (R-17); add a bound and an alias
    guard if decks may come from others (R-20).

### §5.6 — Manifests

* **Clarifying Questions.**
  * Is the CLI version recorded in the proof (R-10)?
  * Is the manifest-only scope (no `--profile directory`, no README, no icon until v1.0.0) stated as a
    deliberate boundary (R-10)?
  * Are `license` and `author` accepted by the strict check? Verified yes on Claude Code 2.1.358;
    the PRD should record the version it verified against.
  * Who owns `author.name`/`owner.name` if `git config user.name` changes between now and release?
* **What-If Scenarios.**
  * A newer CLI makes the README requirement an error outside the directory profile; the gate fails
    with no repository change (R-10).
  * The marketplace and plugin descriptions drift apart; the validator accepts both.
* **Points for Improvement.**
  * Record `claude --version` and the exact commands (R-10); keep the manifests minimal and
    version-stable.

### §5.7 — REUSE plan

* **Clarifying Questions.**
  * Which paths are in each annotation block, and does the plan include `.claude/**`, `spec/**`,
    `missions/**` and `uv.lock` (R-04)?
  * Does every block carry `SPDX-FileCopyrightText`, as the linter requires (R-04, R-15)?
  * Which copyright line does the toolchain block carry (R-15)?
  * Where is the future CC-BY-SA deck path carved out of the MIT catch-all (R-04)? What precedence is
    intended?
  * Were the data licences verified before `DATA_ATTRIBUTION.md` asserts them, and does the file say
    the dumps are never committed (R-14)?
  * Note for resolve, not a finding: the HACF safe list has **no CC-BY-SA 4.0** (share-alike data is
    research-use by default there), while the handoff — the person's own document — mandates
    CC-BY-SA 4.0 for decks. That is the person's exception to record as a decision now; if the strict
    reading were applied later, no CC-BY-SA deck could be committed at v0.6.0, contradicting the
    handoff.
* **What-If Scenarios.**
  * A catch-all MIT block passes the v0.1.0 gate and labels v0.6.0's decks MIT (R-04).
  * 54 untracked `.claude` files are linted and unlicensed (R-04).
  * Resolve's mission files arrive unannotated between the build and the audit (R-04).
  * Licence-only annotations fail the gate even though every path is covered (R-15).
* **Points for Improvement.**
  * Write the annotation plan as path groups with copyright in each (R-04, R-15); reserve the deck
    data block; record reuse 6.3.0 and the exact command; verify the data licences (R-14).

### §5.8 — Dependencies

* **Clarifying Questions.**
  * Is Pillow's MIT-CMU/HPND accepted by the person (R-01)? If not, does it slip to v0.4.0 or leave?
  * Are the gate commands `uv run …` (R-05)? Is the 3.10 floor exercised explicitly (R-05)?
  * Are `pytest`/`ruff` in the dev group as the rule requires (they are stated to be)?
* **What-If Scenarios.**
  * `uv.lock` ships an unapproved licence (R-01).
  * The suite runs against a global interpreter, or against 3.13 while the floor is 3.10 (R-05).
  * A future `uv add` writes a requirements export by accident; the PRD forbids it, the tooling
    permits it.
* **Points for Improvement.**
  * Resolve R-01 before the lock is cut; correct §5.8's safety claim and record each check.
  * Write the exact `uv run` commands, with the floor exercised (R-05).

### §5.9–5.11 — Blast radius, checklist and architect decisions

* **Clarifying Questions.**
  * Is the test-path deviation decided at resolve (R-11)?
  * Is the scope metric measured against a baseline (R-12)?
  * Is the `.gitignore` list complete for `uv`, `pytest` and `ruff` (R-12)?
  * Do the "decisions adopted without asking" include a compatibility policy (R-13) and a copyright
    line for the toolchain (R-15)?
* **What-If Scenarios.**
  * The checklist passes every item and the audit still fails on untracked files (R-12).
  * v0.2.0 creates `tests/unit/` and the project carries two test layouts indefinitely (R-11).
* **Points for Improvement.**
  * Add the baseline and ignore entries to §5.10 (R-12); settle the test path (R-11); add the
    compatibility and copyright decisions to §5.11 (R-13, R-15).

### §6 — Negative Constraints

* **Clarifying Questions.**
  * "DO NOT place Wiktionary-derived decks under MIT" — is there a machine check in v0.1.0, or only the
    REUSE blocks and free-string licence fields (R-04, R-06)?
  * Is the agent-draft policy a negative constraint the validator should enforce (R-03)?
  * Is invoking GPL `reuse` through `uvx` consistent with the no-GPL rule? The PRD's argument (external
    tool, never imported or shipped, like a compiler) is sound; record it as a decision the person
    accepts rather than leaving it implicit.
* **What-If Scenarios.**
  * A deck with `definition_license: "MIT"` over Wiktionary text validates (R-06).
  * A deck with an empty `example_license` prints without attribution (R-06, US-009).
* **Points for Improvement.**
  * Enforce non-empty licence fields now, and record the accepted licence vocabulary for v0.3.0
    (R-06); add the agent-draft policy check (R-03).

### §7 — Risks & Mitigation

* **Clarifying Questions.**
  * Why is Pillow's licence absent from the risk table (R-01)?
  * Is the `grid`/`cards_per_page` row "accepted" as a risk for v0.1.0 or accepted as a contract
    defect (R-02)? The mitigation ("flagged to resolve") does not reduce the cost.
  * Why is the agent-draft policy risk in `SPEC.md` §7 but not in the PRD's table (R-03)?
* **What-If Scenarios.**
  * All three land together: an unapproved dependency, a contradictory contract and an inert policy
    field ship in the first code release.
* **Points for Improvement.**
  * Add the Pillow, policy-enforcement and schema-versioning risks with mitigations that name a
    decision owner (R-01, R-03, R-13).

### §8 — Success Metrics

* **Clarifying Questions.**
  * Are the four gate commands run through `uv run`, and is 3.10 exercised (R-05)?
  * Which CLI version and which exact commands define the manifest metric (R-10)?
  * Is the scope metric measured against a baseline and an extended ignore list (R-12)?
  * Is "schema completeness" a review or a test (R-19)?
  * Does the `reuse lint` metric state that it covers untracked-not-ignored files (R-04)?
* **What-If Scenarios.**
  * Every metric is green and the build has tested the wrong environment, left an unapproved licence
    in the lock, and missed a missing schema field (R-01, R-05, R-19).
* **Points for Improvement.**
  * Make every metric a command with a recorded version and a recorded result (R-05, R-10, R-12);
    make completeness a test (R-19).

## 5. Handoff

**To:** `orch-lead@vocabcard-hacf`
**Report:** `spec/active/RedTeam_Report.md` (not committed; no code, missions, ledger or lore written).

**Findings:** 20 total — **1 Blocker, 4 High, 11 Medium, 4 Low**.

**What I would call blocking:**

- **R-01 (Blocker)** — the Pillow licence. Execution as specified cannot proceed: the PRD asserts a
  safe-list membership that is false. It needs one person decision (accept MIT-CMU/HPND) or the pin
  must move to v0.4.0. This is the only finding that stops the milestone outright.
- **R-02, R-03, R-04, R-05 (High)** — not blockers to the report, but they must be decided in
  resolve's mission before code: the `grid`/`cards_per_page` invariant, the agent-draft policy check,
  the REUSE annotation path set (including `.claude/**`, `missions/**` and the future deck block), and
  `uv run` gate commands with the 3.10 floor exercised.

The sixteen Medium and Low findings are real but bounded; each carries its fix and cost in §3 and can
be triaged one by one. Two deserve a person's eye even though they are Medium: R-14 (the data licences
behind `DATA_ATTRIBUTION.md` have not been checked) and R-15 (the toolchain block's copyright line).

**What I verified myself** (so resolve does not have to re-derive it): the manifests pass
`claude plugin validate --strict` on Claude Code 2.1.358; the PRD's `uvx` REUSE command works with
reuse 6.3.0; `reuse lint` requires copyright as well as licence text per annotation, lints untracked
non-ignored files, and accepts a catch-all MIT block plus a specific CC-BY-SA block without ambiguity.
Everything else in this report is a reading of the artifacts named in §1.
