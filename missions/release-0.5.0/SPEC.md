---
id: OPR.0.5.0
mission: release-0.5.0
stage: wip
verified: "2027-01-01 against the 13 v0.5.0 findings, the lead's R-02 decision, and this pass's measurements of the seal, lint and validate on the red team's probe decks; the renderer's refusal of the placeholder deck was measured by OPR.0.5.0.3's audit on the walk deck — render_duplex.py exits 1 at require_cards with `card 3 has an empty example_sentence`, one check before require_approved (R-15)"
created: "2027-01-01"
intent: "Give VocabCard one guided path from intake to a printed duplex sheet: seven Claude Code skills, each a thin contract over the shipped scripts, with the human gates at the three places judgment is needed and nowhere else."
depends_on: []
hacf_schema: 1
hacf_type: SuperPRD
hacf_status: compiled
node_id: null
lore_refs: []
hacf_source: {draft: spec/active/Draft_PRD.md}
---

# SuperPRD: v0.5.0 — The Seven-Skill Chain

## Intent

Give VocabCard one guided path from intake to a printed duplex sheet: seven Claude Code skills, each a thin contract over the shipped scripts, with the human gates at the three places judgment is needed and nowhere else.

## 1. Introduction & Goals

**Problem.** Every decision and every gate now exists as a script, but nobody can drive them. A user
would have to know that the sense choice lives in `disambiguate.py`, that the seal covers ten fields
and not the print settings, that `lint.py --strict` exits **3** for warnings and 1 for errors, that the
renderer refuses a dark deck, that a text edit cannot be re-sealed without `--re-approve`, and that the
index must be built before any of it. That knowledge is in `SPEC.md` and the mission records, which is
not where a teacher is.

**Solution (v0.5.0).** Seven `SKILL.md` files, no product code, no schema change. Each skill is a thin
contract: it reads one artefact, calls named scripts, refuses the things the product refuses, and hands
to exactly one next skill. The scripts remain the only thing that decides anything — the skills choose
order, ask the human, and transcribe.

**The chain, end to end.**

| # | Skill | Reads | Writes | Scripts it calls | Hands to |
|---|---|---|---|---|---|
| 0 | `vocab-core` | — | — | *none — a reference, never invoked* | the user's choice; it names no successor and says so |
| 1 | `vocab-new` | the user's answers | `deck.yaml` header + `words.txt` | none (transcription of answers and of `data/capacity.json`) | `vocab-fetch` |
| 2 | `vocab-fetch` | `deck.yaml`, `words.txt`, `.cache/index.sqlite` | `deck.yaml` cards with provenance | `fetch_word.py`, `disambiguate.py` | `vocab-draft` |
| 3 | `vocab-draft` | `deck.yaml`, one week at a time | approved card text; the seal (after `validate.py` passes) | `validate.py`, `approval_hash.py --write [--re-approve]` | `vocab-review` |
| 4 | `vocab-review` | `deck.yaml` | nothing — diagnostics only | `validate.py`, `lint.py --strict` | `vocab-draft` (fail) / `vocab-render` (pass) |
| 5 | `vocab-render` | an approved `deck.yaml` | PDF, HTML, `fit_report.json` | `render_duplex.py` | the user (print) / `vocab-draft` or `vocab-restyle` (refusal) |
| 6 | `vocab-restyle` | `deck.yaml`, a print change | `print` block, a preview PNG, a re-render | `render_duplex.py --preview`, then a full render | `vocab-review`, then back here |

**The value loop.** A teacher runs `vocab-new`, answers the intake, and has a deck header and a word
list → `vocab-fetch` turns each word into a card whose sense the ranker selected and whose provenance
`fetch_word.py` produced → `vocab-draft` walks the cards a week at a time, fills the examples the
fallback left empty, validates, and seals the deck once every card is approved → `vocab-review` refuses
anything the schema, the licences or the seal disagree with → `vocab-render` prints or names the cards
that do not fit → the teacher prints at 100%, flip on long edge, and cuts. `vocab-restyle` repeats the
last two steps when the paper or the type changes.

**Deliberate absence.** v0.5.0 writes instructions. It adds no script, changes no schema, drafts no
starter deck (that is v0.6.0), and does not touch the renderer.

**Decisions carried in, not re-opened.**

- **v0.4.0 is untagged** and its mission close is paperwork in flight. This plan is written against what
  its slices **delivered and audited** — the sheet templates, the render engine, the capacity/split rule,
  the colophon clearance and the schema's grid wording — not against a tag that does not exist.
- **A dark deck cannot be printed.** The renderer refuses it; the chain surfaces that refusal and offers
  `--preview`, which is the only path that renders a dark card.
- **The ranker never invents a sense.** A word whose candidates are all ineligible is a refusal the human
  resolves, not something the chain works around.
- **The content gate is answered**: the school bands apply a project-authored content list, and an
  override exists only per candidate index, per deck, by the human.
- **A re-seal is `--write --re-approve`, run by `vocab-draft` only, after G3** (R-01). No other skill may
  run it, and it never runs before the human has seen the changed card.
- **A card with no example is written as a bounded placeholder and is unsealable** (R-02). The deck holds
  `example_sentence: ""` with `example_source: agent_draft` between fetch and the end of draft's round;
  `vocab-draft` may not invoke the seal unless a `validate.py` run **ran and exited 0**, so the
  placeholder cannot become an artefact of record. The window and its guard are §5.4 and §5.6.
- **A card may exist in a deck that is deliberately not yet printable.** That is a normal state of this
  chain, not a defect: between `vocab-fetch` and the end of `vocab-draft` the deck holds cards with no
  example and no seal, and nothing may be printed from it. A reader meets this state here, at the
  version boundary, rather than discovering it at a release.
- **The seal does not enforce the schema, and this version does not make it.** `approval_hash.py`
  calling the validator is the structural fix; the script is v0.3.0-owned and closed, so the change is
  **owed, not done**, and carried by queue row `qitem-20270101014346-49c08c983d3a8c94` (§5.6, §7). The
  gate that keeps a placeholder off paper is the chain's, and it is prose.

## 2. Confidence Mandate

**Confidence in this plan: 9 of 10.** All thirteen findings of the v0.5.0 red-team report have a decision
in §5.11, and the two P0s are settled with measurements rather than arguments: R-01 by naming the two
seal invocations and the one skill that may run either, R-02 by the lead's decision of 2027-01-01 to
carry the placeholder in the deck with the seal gated on `validate.py`. The point withheld from the 10 is
the same one the draft withheld: nothing here has been run as a chain, because the chain is what this
version writes. The first execution of the whole path is v0.5.0's own proof (§5.10 check 6), and until it
runs, the contracts are a plan.

Three facts that constrain the build and are recorded rather than assumed:

- **The plugin manifest does not list skills.** `plugins/vocabcard/.claude-plugin/plugin.json` carries
  `name`, `description`, `version`, `license` and `author`; it has no skills array, and Claude Code
  discovers a skill from the `skills/<name>/SKILL.md` directory. The handoff's acceptance line — "the
  plugin manifest lists all 7 skills cleanly" — is therefore met by seven well-formed directories plus a
  valid manifest, not by an edit to the manifest (§5.10 check 5).
- **The index is built outside the chain.** `index_kaikki.py` fetches and builds; no skill runs it. A deck
  build against a missing index is a refusal pointing at `vocab-core`'s index instructions (§5.4).
- **The seal does not validate.** Measured this pass: `approval_hash.py --write` on a deck whose
  `example_sentence` is empty exits **0** and stamps it. `lint.py --strict` on that sealed deck exits
  **3** and does not mention the field at all. Only `validate.py` refuses it, at every stage. R-02's
  guard is therefore a prose gate on `vocab-draft`, fail-closed on any validate that did not run and exit
  0, and §5.10 check 7 pastes the output of the state it blocks rather than pretending a script enforces
  it. Making the seal itself validate is a v0.3.0-owned change that v0.3.0 cannot make in place; it is
  recorded as debt on queue row `qitem-20270101014346-49c08c983d3a8c94`, not as a property of this
  version.

Settled and sourced: the frozen deck schema and its four invariants; the nine provenance fields; the
ten-field seal; Python 3.10 with 3.12 supported; `uv`; the licence set; the two bundled faces; lore
unapproved, none binding.

## 3. Scope

### In scope — v0.5.0 only

- `plugins/vocabcard/skills/vocab-core/SKILL.md`
- `plugins/vocabcard/skills/vocab-new/SKILL.md`
- `plugins/vocabcard/skills/vocab-fetch/SKILL.md`
- `plugins/vocabcard/skills/vocab-draft/SKILL.md`
- `plugins/vocabcard/skills/vocab-review/SKILL.md`
- `plugins/vocabcard/skills/vocab-render/SKILL.md`
- `plugins/vocabcard/skills/vocab-restyle/SKILL.md`
- New ledger node `skill_chain` covering the seven files
- The walk's proof artefacts under `missions/release-0.5.0/slices/08-chain-walk/proof/`

Each `SKILL.md` is YAML frontmatter (`name`, `description`) plus a body. Nothing else is created or
edited in the product tree.

### Out of scope

- **Any script change.** Not `lint.py`, not `approval_hash.py`, not the renderer — the chain adapts to
  what they do, including their exit codes (§5.7) and the seal's failure to validate (§2).
- **Any schema change.** The deck schema stays v0.1.0. R-02 was decided as an in-deck placeholder
  precisely so that a transient state does not buy a versioned contract change (§5.11).
- **Deck content**: starter decks and word lists are v0.6.0.
- **Index building**: `index_kaikki.py --download` and the build are operator steps documented by
  `vocab-core`, not a chain step.
- **CI, README, plugin-manifest edits, release tags** — v1.0.0.
- **A new file format.** The chain adds no `.json`/`.yaml` shape of its own; `words.txt` is a plain list
  and the deck is the deck. This is also why R-02's rejected option B (a side work list) was rejected.

## 4. User Stories (Atomic)

- **US1 — One command to start.** As a teacher, I want `vocab-new` to ask everything the deck needs and write a valid header without my editing YAML. **Acceptance:** it asks band, title, words, page size, grid, theme, type scale and one agent-draft permission question; every other header value is written from the stated default table in §5.4; the deck it writes parses as YAML, carries all twelve required header values, and every default the product supplied is quoted back to me so I can change any of them. **P0.**
- **US2 — Cards built from the index, not invented.** As a teacher, I want each card's word, sense, definition and example to come from the index. **Acceptance:** `vocab-fetch` writes one card per resolved word, copying `definition.text`, `pos`, `example.text` and the nine provenance fields from the fetch candidate by the mapping in §5.4; no card text is authored by a skill; the mapping names the source field for every deck field. **P0.**
- **US3 — A word that cannot become a card is named.** As a teacher, I want to know which words were dropped and why. **Acceptance:** every refused word is reported with its refusal class (validity or content), the script's refusal line verbatim, and the candidate list with indices; a validity refusal offers no override; the deck is written without the word and the report names it. **P0.**
- **US4 — Approval is a real gate, and an edit can be re-approved.** As a reviewer, I want my sign-off to be per card, week by week, and re-sealable after an edit without a dead loop. **Acceptance:** `vocab-draft` walks one week per round and takes an explicit sign-off per card; it runs `validate.py` and refuses to seal unless it exits 0; the first seal is `--write` and a seal after an edit is `--write --re-approve`, run by draft only, after the sign-off on the new text, with the stderr `re-approved` lines quoted as the record. **P0.**
- **US5 — Review refuses, and routes by evidence.** As a reviewer, I want review to name a failure and say which skill owns it, without guessing about history. **Acceptance:** `vocab-review` runs `validate.py` then `lint.py --strict`, never edits a card, and routes by field class (§5.7): `provenance.*` → `vocab-fetch`, card text → `vocab-draft`, unclassifiable → `vocab-draft`; an exit 3 is presented as a decision, not a pass. **P0.**
- **US6 — The fit report stops a bad print.** As a user, I want a refusal to name its own cause and its own next step. **Acceptance:** each of `render_duplex.py`'s five exit-1 causes is classified from its stderr line and the presence of `fit_report.json`, and routed to the skill or operator that owns it; a dark deck exits 2 with the renderer's one line, and the skill says that `<deck>.html` was written before the refusal. **P0.**
- **US7 — Change paper or type without re-approving text.** As a user, I want a restyle to touch nothing I approved. **Acceptance:** `vocab-restyle` edits only the `print` block, previews one card, re-enters review and render, and states that no re-approval is needed because the seal covers ten text and provenance fields it does not touch. **P1.**
- **US8 — Seven discoverable skills.** As a maintainer, I want the chain to be seven well-formed skill directories. **Acceptance:** seven `skills/<name>/SKILL.md` files whose frontmatter parses and carries non-empty `name` (matching the directory) and `description`; each of the six step skills names exactly one successor; `vocab-core` names none and says why; the plugin manifest still parses. **P0.**
- **US9 — No skill improvises a decision.** As a maintainer, I want every value on the path accounted for. **Acceptance:** the three categories of §5.6 are exhaustive — transcription, the header, and one agent-authored example sentence per card under `example_source: agent_draft` and a G3 sign-off; nothing else is authored; every script, flag and exit code a skill cites appears in that script's `--help` or its source, and the proof records the check. **P0.**

## 5. Technical Specifications

### 5.1 Starting point (measured)

- **Base:** `53f413f` on `feature/v0.4.0`. v0.4.0's six slices are `audited`; the version is untagged.
- **Ledger:** 14 nodes — `vocabcard`, `plugin_manifests`, `deck_schema`, `deck_validator`,
  `project_dependencies`, `reuse_licensing`, `lexical_index`, `word_lookup`, `lexical_contract_tests`,
  `approval_hash`, `deck_linter`, `sense_ranker`, `render_templates`, `duplex_renderer`.
- **Blast radius, measured:** `hyper_ledger.py impact --files <the seven SKILL.md paths>` → `nodes: []`,
  all seven `unmapped`. The chain is one new node and edits none.
- **The scripts the chain calls, as built** — every flag below was read from the shipped CLI:

  | Script | Invocation | Exit codes |
  |---|---|---|
  | `fetch_word.py` | `--word W --db PATH [--edition simple\|full\|any] [--limit N]` | 0 read (including `found: false`); 1 four failure classes; 2 usage |
  | `disambiguate.py` | `--fetch PATH\|- --grade-band B [--strict-edition] [--allow-flagged I]…` | 0 ranked; 1 refusal or input failure; 2 misuse |
  | `validate.py` | `DECK [--schema PATH]` | 0 valid; 1 errors; 2 usage |
  | `lint.py` | `DECK [--allow-draft] [--strict]` | 0 clean or warnings; 1 errors; **3** warnings only under `--strict`; 2 usage |
  | `approval_hash.py` | `DECK [--write] [--re-approve]` | 0 sealed/matched; 1 mismatch, malformed card; 2 usage |
  | `render_duplex.py` | `DECK --out DIR [--preview N] [--chromium PATH]` | 0 printed and `pass`; 1 five causes (§5.7); 2 usage, including the dark refusal |

- **What the chain may rely on**: the rank document's `selected` (with `tie`, `margin`, `components`),
  `excluded` with reasons, `content.matches`, and `edition.matches`; the fetch document's `index.edition`,
  each candidate's `pos`, `definition.*`, `example.*` and `needs_agent_draft`; the fit report's per-card
  `overflow_px`, `back_row`/`back_col` and `pass`; `data/capacity.json`'s band → grid and type-scale rows.
- **The example window** is the ranker's scoring rule, `EXAMPLE_TOKENS = (4, 18)`: an example inside it
  that contains the headword earns the ranker's only score component. It is not a filter, and a card
  whose example is longer still ranks and still prints if it fits.

### 5.2 File inventory (exactly what v0.5.0 creates)

| Path | Purpose |
|---|---|
| `plugins/vocabcard/skills/vocab-core/SKILL.md` | Reference: scripts, exit codes, schema, fonts, index build, the nine-row card mapping, the refusal list |
| `plugins/vocabcard/skills/vocab-new/SKILL.md` | Intake: eight answers plus the header default table → deck header + `words.txt` |
| `plugins/vocabcard/skills/vocab-fetch/SKILL.md` | Words → cards with provenance and assigned `n`/`week`; the placeholder rule |
| `plugins/vocabcard/skills/vocab-draft/SKILL.md` | Weekly rounds, agent-draft examples, validate-gated seal, re-seal |
| `plugins/vocabcard/skills/vocab-review/SKILL.md` | validate + lint, never edits, routes failures by field class |
| `plugins/vocabcard/skills/vocab-render/SKILL.md` | Render, the five exit-1 causes, fit report, print instructions |
| `plugins/vocabcard/skills/vocab-restyle/SKILL.md` | Print settings only, preview first, then re-render |

### 5.3 The one deterministic path

The order is fixed; a skill never skips forward and never runs a sibling's script.

1. **`vocab-new`** — eight answers → `deck.yaml` with the top-level block and `cards: []`, plus
   `words.txt` (one word per line, the format `index_kaikki.py --words` already accepts). No script.
   A deck in this state is **not admissible** to `validate.py`: the schema requires at least one card,
   and the chain says so rather than pretending otherwise. `lint.py` only reads a deck the validator
   accepted — it runs after `validate.py` and does not repeat it — so on a header-only deck it exits 0
   in silence rather than refusing it, a division of labour rather than a gap. The placeholder deck of
   §5.6 is a different subject: there the absent seal is an error, so plain `lint.py` exits 1 and only
   `--allow-draft` exits 0. Neither number generalises beyond the deck it was measured on.
2. **`vocab-fetch`** — per word, in `words.txt` order: `fetch_word.py --word W --db .cache/index.sqlite`
   → the fetch document → `disambiguate.py --fetch - --grade-band B` → the rank document → one card.
   A resolved word whose candidate carries no example is written as the placeholder of §5.4. Writes
   `deck.yaml` once at the end.
3. **`vocab-draft`** — per week: present the cards, take edits and sign-offs, write agent-draft examples
   over every placeholder. At the end of the last round: `validate.py`; only a run that **ran and exited
   0** permits the seal, then `approval_hash.py --write` (or `--write --re-approve` when any card already
   carried a hash). Every other outcome — non-zero, a usage exit, a crash or signal code, a timeout, a
   missing script or an import error, a deck that will not load — refuses the seal.
4. **`vocab-review`** — `validate.py`, then `lint.py --strict`. No edits.
5. **`vocab-render`** — `render_duplex.py --out build/`; surface `fit_report.json`; print instructions.
6. **`vocab-restyle`** — on a print change: edit `print` only, `render_duplex.py --preview N`, then
   re-enter at step 4 and 5.

The placeholder window is steps 2 and 3 only. A deck in that state carries no seal, no fit report and no
PDF, and the chain produces none of them from it (§5.4, §5.6).

### 5.4 Skill contracts

**`vocab-core`** — a reference, never invoked. Its body is the lookup table the other six point at:
which script does what; the exit codes above; where `deck.schema.json`, the two fonts,
`data/content_flags.txt`, `data/capacity.json` and the templates live; how the index is built and where
it goes; the nine-row card mapping of §5.6; and the list of things the product refuses. It states
plainly that it is not a step in the chain and names no successor, so a reader cannot mistake it for one.

**`vocab-new`** — asks, one at a time: grade band (`k-2 … gre` or `custom`); the deck title; the words
(a pasted list, or the band's seed list named as the source — it writes the words either way, so the next
version's seed lists drop in without changing this skill); page size (`letter`/`a4`); grid
(`2x2 … 2x6`); theme (`color`/`mono`/`dark`); type scale; and one permission question — may this deck
carry agent-drafted example sentences? It then writes the header from this table and quotes back every
default it supplied — seven on the default path, five on a `custom` deck, which asks for `grid` and
`type_scale`:

| Header value | Source |
|---|---|
| `grade_band` | asked |
| `title` | asked |
| `description` | `""` unless the user offers one (the schema allows empty) |
| `print.page_size` | asked, default `letter` |
| `print.grid` | asked, default the band's row in `data/capacity.json` (`k-2` `2x2` … `gre` `2x6`) |
| `print.type_scale` | asked, default the band's row in `data/capacity.json` (`extra-large` … `compact`) |
| `print.theme` | asked, default `color` |
| `print.cards_per_page` | **derived**: the grid's capacity, 2 × N (invariant 2 holds by construction); the user may lower it and that is the only value that changes the week arithmetic |
| `source_policy.primary_wordlist` | the name the user gives, default `user-supplied` |
| `source_policy.license` | `CC-BY-SA-4.0` — the deck republishes Wiktionary text, so it inherits the share-alike |
| `source_policy.dictionary_source` | `Wiktionary (kaikki.org Wiktextract)` |
| `source_policy.allow_agent_draft_examples` | asked — no default; `false` means a word the fallback leaves exampleless is a G2 drop, not a placeholder |

For `dark` it says once, at intake, that the deck will preview on screen and cannot be printed — the
refusal belongs here too, not only at the renderer.

**`vocab-fetch`** — refuses to start without the index, naming the path it looked for and pointing at
`vocab-core`. Per word it runs fetch then rank and treats these outcomes distinctly:

- **resolved with an example** — build the card by §5.6's mapping: `definition` from `definition.text`,
  `part_of_speech` from `pos`, `example_sentence` from `example.text`, and the nine provenance fields per
  the table, with `modified: false` and `modifications: ""`;
- **resolved without an example** — the placeholder: `example_sentence: ""`,
  `example_source: agent_draft`, `example_id: null`, `example_license` = the deck's
  `source_policy.license`, definition and `pos` from the candidate. Legal only when
  `source_policy.allow_agent_draft_examples` is `true`; otherwise the word is a **G2 drop**. The deck is
  deliberately schema-invalid in this window and the skill says so;
- **refused** (`disambiguate.py` exit 1) — quote the refusal line verbatim, report the **fetch
  document's candidate list with indices** (the rank document does not exist on this path), and branch
  by refusal class: a **validity** refusal has no override — the word is dropped; a **content** refusal
  asks the human which candidate index to force, then runs
  `disambiguate.py --allow-flagged <chosen>`;
- **not found** (`found: false`, exit 0) — record and ask; a word the index does not hold cannot become
  a card;
- **misuse** (`disambiguate.py` exit 2) — the chosen index was out of range or not content-flagged;
  quote the message and re-ask. Never retried with a guessed index.

It assigns `n` (1…N in `words.txt` order) and `week` (`floor((i-1) / cards_per_page) + 1`, so one week
is one sheet), and writes the deck once, after the human has resolved or dropped every blocked word.
Because both are positional, removing a word later is a renumbering the seal does not notice — the seal
covers text and provenance, not `n` or `week` (§5.6).

**`vocab-draft`** — the human gate, and the only skill that may write card text or a seal. It walks one
week per round, shows each card's word, definition, example, provenance and — where the ranker tied —
`selected.tie` and `selected.margin`, so the human sees a proposal rather than a verdict. It accepts
edits to definitions and examples, and writes an agent-draft example over every card where
`example_sentence` is empty and `example_source` is `agent_draft` (and only when
`source_policy.allow_agent_draft_examples` is `true`); such a sentence keeps `example_source: agent_draft`,
`example_id: null` and the deck's `source_policy.license`. At the end of the last round it runs
`validate.py` and **the seal is permitted only by a validate run that ran and exited 0**. The gate is
fail-closed: a non-zero exit, a usage exit, a kill or signal code, a timeout, a missing or unimportable
script, a deck that will not load — every one of those refuses the seal, and the skill quotes whatever
the run produced (or the fact that it produced nothing) with its exit code. It then seals once:
`approval_hash.py --write` when no card carries a hash, `--write --re-approve` when a round edited a card
that already carried one. Both invocations are stated, with the moment each applies. The rounds are
weekly, the seal is the last act (§5.5, G3). `--re-approve` without `--write` is exit 2, so the flags
never travel apart.

**`vocab-review`** — runs `validate.py`; on exit 1 it reports the `path: message` lines verbatim and
routes by **field class**, not by history: every `cards[i].provenance.*` error is `vocab-fetch`'s (fetch
is the only skill that writes provenance); every card text error (`word`, `part_of_speech`,
`definition`, `example_sentence`) is `vocab-draft`'s (draft owns the text after G3); a card-level error
with no field, or one that cannot be attributed, goes to `vocab-draft` because that is where a human can
see and fix it. On exit 0 it runs `lint.py --strict` and distinguishes **exit 1** (errors) from
**exit 3** (warnings only) by §5.7's table. Warnings are presented for a decision — fix, or accept and
re-run without `--strict` — and review never edits a card.

**`vocab-render`** — runs `render_duplex.py --out build/`; on 0 it surfaces the sheet count, the page
size and the print instructions (double-sided, flip on long edge, 100% / actual size, cut on the dashed
lines). On **1** it classifies the cause by §5.7's five rows — reading `fit_report.json` **only when the
file exists**, and otherwise quoting the stderr line — and routes to `vocab-draft` (fit, seal),
`vocab-restyle` (print block) or the operator (font, browser). It never suggests shrinking type, because
the renderer will not do it. On **2** with a dark deck it repeats the renderer's one-line refusal, says
that `<deck>.html` was written before the refusal, and offers `--preview`.

**`vocab-restyle`** — changes only the `print` block (`page_size`, `grid`, `cards_per_page`,
`type_scale`, `theme`). It previews the worst-looking card with `--preview N` — the only way to see a
`dark` card — and then re-enters review and render, because a new grid changes the fit and the per-week
page arithmetic. `--preview` exits 0 on an overflow by design, so the preview informs and never gates.
It states that a restyle needs no re-approval: the seal covers the ten text and provenance fields, none
of which it touches.

### 5.5 The human gates

| Gate | Where | What the human decides | What happens on a refusal |
|---|---|---|---|
| G1 | `vocab-new` | The intake answers and the defaults the product supplied | Nothing is written; the skill re-asks |
| G2 | `vocab-fetch` | Each refused, missing or exampleless word: drop it, name a candidate index to force, or (exampleless, permission granted) accept a placeholder | The deck is written without that word; the report names it and its class |
| G3 | `vocab-draft` | Every card's final text, week by week, then the seal — including every agent-drafted sentence | The round loops on the same week; no seal until the last round approves all and `validate.py` exits 0 |
| G4 | `vocab-review` | Accept a warning, or fix it | A fix re-enters `vocab-draft`; an acceptance re-runs review without `--strict` |
| G5 | `vocab-render` | Print, or fix what the renderer named | The named skill re-enters with the script's own output |
| G6 | `vocab-restyle` | The preview, before a full re-render | No full render; the print block stays as previewed or is reverted |

A gate failure always re-enters the skill that owns the artefact — never the one that noticed. The
artefact that travels back is the script's own output: the refusal line plus the fetch candidate list
for G2, the lint diagnostics for G4, `fit_report.json` for G5.

**G4 and the normal case.** `lint.py --strict` exits 3 on every deck whose card count is not a multiple
of `cards_per_page` (measured on this version's own 3-word walk: `week 1: 3 cards leave 1 empty slot(s)
at cards_per_page=4`). That is the ordinary end state, not an edge case, and the chain says so: exit 3
is expected, the human decides once, and the acceptance is recorded in the proof's transcript of the
review output. There is no field for it and this version adds none — within one session `vocab-restyle`
need not re-ask a warning it saw accepted unless it changed the grid or `cards_per_page`; in a fresh
session it must ask again, and it says why.

### 5.6 What a skill may write, and what verifies it

The chain writes exactly three categories of text, and they are exhaustive:

1. **Transcription** — card fields copied from a script's JSON by the nine-row mapping below, and
   `words.txt`;
2. **The header** — the twelve values of `vocab-new`'s table, from the user's answers and the stated
   defaults, never invented;
3. **One agent-authored example sentence per card**, only where the fallback left none, only when
   `source_policy.allow_agent_draft_examples` is `true`, always marked `example_source: agent_draft`,
   always signed off at G3. This is the version's single deliberate exception, and it is stated so the
   "no skill authors text" rule keeps its force where it matters: definitions, senses, licences and
   layout values are never authored.

**The nine-row mapping** — what `vocab-fetch` copies, and from where (R-11):

| Deck field | Fetch candidate field |
|---|---|
| `definition` | `definition.text` |
| `part_of_speech` | `pos` |
| `example_sentence` | `example.text`, or `""` for the placeholder |
| `provenance.definition_source` | `definition.source` |
| `provenance.definition_dump_date` | `definition.dump_date` |
| `provenance.definition_url` | `definition.url` |
| `provenance.definition_license` | `definition.license` |
| `provenance.example_source` | `example.source`, or `agent_draft` for the placeholder |
| `provenance.example_id` | `example.id`, or `null` for the placeholder |
| `provenance.example_license` | `example.license`, or the deck's `source_policy.license` for the placeholder |
| `provenance.modified` / `.modifications` | pinned to `false` / `""` |

`n`, `week` and `approval_hash` are the only fields no candidate supplies: the first two are positional,
the third is written by `approval_hash.py` and never by a skill.

**The verifiers.** `validate.py` checks the shape and the four invariants; `lint.py` checks provenance
completeness, licence-to-source agreement, the seal, `n` ordering and page fill; `approval_hash.py`
refuses a malformed card. A transcription error therefore has three chances to be caught before ink,
which is why no skill needs to re-implement a check.

**The placeholder window is bounded.** A deck may carry an empty `example_sentence` only between
`vocab-fetch`'s write and the end of `vocab-draft`'s rounds. A card may therefore exist in a deck that is
deliberately **not yet printable**, and that is the ordinary shape of this chain rather than a defect. In
that window the deck has no seal, so `render_duplex.py` refuses it at `require_cards`, on the empty
`example_sentence`, one check before `require_approved`; `validate.py` refuses it at every stage;
`lint.py` exits 1 plainly and 0 only under `--allow-draft`, and never names the field; and `vocab-draft`
may not seal it, because the seal is permitted only by a `validate.py` run that ran and exited 0. No fit
report, PDF or seal may be produced from a deck in this state.

**The enforcement gap, stated plainly.** This closure is prose, not code. `approval_hash.py` does **not**
validate the deck — measured, it stamps an empty `example_sentence` and exits 0 — so a skill that skipped
`validate.py`, or a human running the script by hand, can still seal a placeholder. The structural fix is
for `approval_hash.py` to call the validator before it writes. That script is owned by v0.3.0, which is
closed and audited, so the change **cannot be made in place**: it needs its own slice in a later version,
with its own audit and a compatibility note (today the seal accepts what the validator rejects). It is
therefore **owed, not done**, and it does not belong to a version scoped to skills. The debt is carried by
queue row `qitem-20270101014346-49c08c983d3a8c94`, not by this document. Until it lands, the mission must
not be read as if the seal enforces the schema. The chain's gate is what stands between a placeholder and
paper, and §5.10 check 7 proves the state rather than a mechanism.

### 5.7 Failure routing

| Signal | Meaning | Re-enters |
|---|---|---|
| `fetch_word.py` exit 1 | Missing/foreign index, or a corrupt row | the operator: build or point at an index (`vocab-core`) |
| `fetch_word.py` exit 0, `found: false` | The index holds no such word | G2: the human drops it |
| `disambiguate.py` exit 1 | A validity refusal (no candidate carries a definition) or a content refusal | G2: a validity refusal has no override — drop; a content refusal offers one flagged index |
| `disambiguate.py` exit 2 | Misuse: the chosen `--allow-flagged` index is out of range or not content-flagged | G2: quote the message and re-ask; never guess an index |
| `validate.py` exit 1 | Schema or invariant error | `vocab-fetch` for `provenance.*`, `vocab-draft` for card text, `vocab-draft` when unclassifiable |
| `validate.py` did not run, or its run produced no exit 0 | Missing script, import error, unreadable deck, crash or signal, timeout | `vocab-draft` refuses the seal and quotes the run's output and exit code; the operator is named when the cause is the installation |
| `lint.py` exit 1 | Errors: provenance, licence, seal (`not approved` / `hash_mismatch`), duplicate `n`, a document that will not load | `vocab-fetch` (provenance) or `vocab-draft` (licence, seal, `n`) |
| `lint.py` exit 3 | Warnings only: an unapproved `agent_draft` example, `n` not ascending, a week's page fill | G4: fix, or accept and re-run without `--strict` |
| `approval_hash.py` exit 1 | Mismatch without `--re-approve`, or a malformed card | `vocab-draft`: G3 sign-off on the new text, then `--write --re-approve` |
| `approval_hash.py` exit 2 | `--re-approve` without `--write`, or usage | `vocab-draft`: state the usage error; never retried blind |
| `render_duplex.py` exit 1 — a card whose `approval_hash` is null | The deck is not approved | `vocab-draft` (the stderr line names `card N`) |
| `render_duplex.py` exit 1 — the print block cannot be laid out | A grid/`cards_per_page` disagreement, typically after a restyle | `vocab-restyle` |
| `render_duplex.py` exit 1 — no Chromium | The operator's cache | the operator |
| `render_duplex.py` exit 1 — a face did not load | The bundled fonts | the operator |
| `render_duplex.py` exit 1 — `pass: false` | Fit failure | `vocab-draft` with `fit_report.json` (`n`, `overflow_px`) |
| `render_duplex.py` exit 2 | A dark deck, or a usage error | `vocab-restyle` (change theme) or `--preview`; `<deck>.html` exists |

`vocab-render` distinguishes the five exit-1 causes by two facts it can see: whether `fit_report.json`
exists, and the stderr line. `vocab-core` records the five lines verbatim, read from `render_duplex.py`'s
source at build time, so the classifier is transcription rather than guesswork; a line that matches none
of them is reported verbatim and sent to the operator.

### 5.8 What the chain refuses to do

It cannot shorten a definition by shrinking type, print a `dark` deck, invent a sense the ranker
refused, write a definition from scratch, seal a deck `validate.py` refuses, re-seal without a sign-off
on the new text, bypass `lint.py`, or build the index for the user. Each of those is a refusal with a
named next step, not an error to work around.

### 5.9 Text budget — UNASSIGNED

**Status: unassigned. No version, no constants.**

A shared definition/example length budget for cards was raised by the owner and has not been given a
version. This section is the only place in this plan that mentions it.

- **If the owner assigns it to v0.5.0**: replace this section with the committed scope — the constants,
  the deterministic gate, and the skills that carry it. The gate belongs in `lint.py` (or a check it
  calls), because a length rule written in skill prose is not a gate; `vocab-draft` would enforce it
  while composing and `vocab-review` would check it before print. That means editing a v0.3.0-owned
  script inside a version scoped to skills, and the version's file inventory changes with it.
- **If the owner drops it**: **delete this whole section.** No other section of this plan references it,
  so nothing remains that could be read later as planned work.

Unrelated to this decision: the ranker's example window (`EXAMPLE_TOKENS = (4, 18)`) is settled scoring
behaviour and stays wherever this section goes. And a length rule already exists one layer down: the
index build bounds supplement examples to 4–15 words from its own metadata (`--min-example-words` /
`--max-example-words`; the staged index records `max_example_words: 15`), while Wiktionary dump examples
are unbounded (max 113 tokens in the staged index, 1,612 of them inside the ranker's 16–18 band). Any
future budget must say which of the three example sources it governs, or the product will carry two
budgets with one of them invisible (R-13).

### 5.10 Acceptance and test plan

Nothing here is a unit test: v0.5.0 has no code. The proof is a walk of the chain and a set of static
checks.

| # | Check | Expectation |
|---|---|---|
| 1 | Frontmatter of all seven files | Parses as YAML; non-empty `name` matching the directory; non-empty `description` |
| 2 | Next-skill handoff | Each of the six step skills names exactly one successor; `vocab-core` names none and says it is not a step |
| 3 | Script coverage | Every script named in the chain exists at the path the skill gives; every flag used appears in that script's `--help`; the five exit-1 lines of `render_duplex.py` are quoted from its source |
| 4 | Exit-code agreement | The codes each skill cites match §5.1 and §5.7, including `lint.py --strict` = 3 and `render_duplex.py` dark = 2 |
| 5 | Manifest | `plugin.json` and `marketplace.json` still parse; seven `skills/` directories exist |
| 6 | The walk | A three-word `k-2` deck through `new → fetch → draft → review → render` on the real index, including one card whose fallback left no example, recorded in the proof: the deck, the diagnostics, the fit report, the PDF. Review exits 3 on the short last week, accepted at G4, re-run without `--strict`, recorded in the transcript |
| 7 | The placeholder gate | The proof **pastes the output, not a sentence**: `validate.py` on an unfilled placeholder (exit 1, naming `example_sentence`); `lint.py` on it (exit 1 plainly and 0 under `--allow-draft`, never naming the field); `render_duplex.py` on the same unsealed deck (exit 1 at `require_cards`, `card 3 has an empty example_sentence`); `approval_hash.py --write` on it (exit 0, stamped — the gap, shown); and the seal **being refused** by `vocab-draft`'s gate, with the invocation, its exit code and its message copied from the transcript. A gate that cannot run (missing script, unreadable deck) is exercised once the same way |
| 8 | Refusal walk | One dark deck refused with its one line and its written `<deck>.html`; one over-long card returning to `vocab-draft` from `fit_report.json`; one print-block error returning to `vocab-restyle` |
| 9 | Re-seal walk | Seal, edit a definition, `--write` fails, G3 sign-off, `--write --re-approve` exits 0, the stderr `re-approved` line quoted |
| 10 | No drift | `git diff` over `scripts/`, `schemas/`, `templates/` is empty after the version |

### 5.11 The trade-off log

Every red-team finding and what this mission does with it.

| # | Severity | Decision |
|---|---|---|
| R-01 | P0 | **Two invocations, one owner.** First seal `approval_hash.py --write`; any seal after a round that edited a sealed card is `--write --re-approve`; only `vocab-draft` may run either, only after G3's sign-off on the new text, never before the human has seen the changed card. The evidence recorded is the exit code plus stderr's `card N: stamped` / `re-approved <old> -> <new>` lines. Stated in §5.3 step 3, §5.4's draft contract, §5.7 and §5.8. |
| R-02 | P0 | **In-deck placeholder, unsealable by design** (the lead's decision of 2027-01-01, on this pass's recommendation). Fetch writes `example_sentence: ""`, `example_source: agent_draft`, `example_id: null`, `example_license` = the deck's `source_policy.license`; draft finds placeholders by `(example_source == agent_draft and example_sentence == "")`. The seal is permitted only by a `validate.py` run that **ran and exited 0** — fail-closed against a non-zero exit, a usage exit, a crash or signal, a timeout, a missing or unimportable script and a deck that will not load. The window is steps 2–3 only and produces no seal, fit report or PDF. The gate is prose: `approval_hash.py` does not validate, and making it do so is a change to a v0.3.0-owned script that cannot be made in place — owed, not done, carried by queue row `qitem-20270101014346-49c08c983d3a8c94` (§5.6, §7). Rejected: a schema change (a versioned change to a frozen contract for a transient state), a side work list (a second record that can drift from the deck), and drafting at fetch time (the sentence would predate the definition the human edits at G3). |
| R-03 | P1 | **A header default table and one real question.** §5.4's table gives the source of all twelve values: six asked, `title` asked, `cards_per_page` derived from the grid, `description` empty, `primary_wordlist`/`license`/`dictionary_source` stated defaults, and `allow_agent_draft_examples` a genuine permission question with no default. The defaults are quoted back at G1 so the user can change any of them. |
| R-04 | P1 | **The refusal carries its own artefact.** On exit 1 there is no rank document, so the travelling artefact is the refusal line plus the fetch document's candidate list with indices; a validity refusal has no override and the word is dropped; a content refusal takes one chosen index; `disambiguate.py` exit 2 is its own row (§5.7) and re-asks rather than retries. Corrected in §5.4, §5.5 and §5.7. |
| R-05 | P1 | **Route by field class, not by history.** `provenance.*` → `vocab-fetch`; card text → `vocab-draft`; unclassifiable → `vocab-draft`. Decidable from the path alone, which is all review has (§5.4, §5.7). |
| R-06 | P1 | **Five exit-1 causes, five artefacts.** Each gets its own row in §5.7, and `vocab-render` reads `fit_report.json` only when it exists, otherwise the stderr line. A print-block refusal returns to `vocab-restyle`; the dark exit 2 states that `<deck>.html` exists. `--preview` exits 0 on an overflow by design and never gates. |
| R-07 | P1 | **The lint table is corrected.** Exit 1 is provenance, licence, seal, duplicate `n` and an unloadable document; exit 3 is the three warnings — an unapproved `agent_draft` example, `n` not ascending, and a week's page fill. Ordering and page fill leave the exit-1 row (§5.4, §5.7). |
| R-08 | P1 | **Exit 3 is the normal terminal state, and the acceptance is recorded once.** No script changes, so the partial last week keeps its warning. The chain says exit 3 is expected, G4 decides once, and check 6 records the acceptance in the proof transcript; restyle re-asks only if it changed the grid or `cards_per_page` (§5.5). |
| R-09 | P1 | **The invariant is restated as three exhaustive categories**, the third being one agent-authored example per card, marked `agent_draft` and signed off at G3. Definitions, senses, licences and layout stay absolutely prohibited (§5.6, US9). |
| R-10 | P2 | **Accepted, with the parsing contract.** The exit code is the verdict; stderr's `stamped`/`re-approved` lines say what changed; stdout's status word is the state *before* writing and is never read as the result. `cards[i]` is the 0-based path and `card N` the 1-based position, so the skill reports `i + 1` (§5.4). |
| R-11 | P2 | **Accepted, with the nine-row mapping table** (§5.6), including `pos` → `part_of_speech` and `example.*` → `example_*`. |
| R-12 | P2 | **Accepted.** The chain table says `vocab-core` hands to "the user's choice"; US8 says the six step skills name exactly one successor and `vocab-core` names none and says why. |
| R-13 | P2 | **Accepted, one sentence in §5.9**: the index build already bounds supplement examples to 4–15 words, dump examples are unbounded, and any future budget must say which source it governs. No constant changes and the budget stays unassigned. |
| R-14 | P2 | **Replan: three prose sentences corrected after the audit's PASS, and their mission restatements with them.** Close-out `263a053`, proof `proof/02-qa.md`; the build is faithful and the three claims are prose that does not survive a run of the script it names. **(1)** The skill's §7 and slice item 8 said a header-only deck is "not admissible to `validate.py` or `lint.py` … the linter refuses it for the same reason". Measured on the §4 deck: `validate.py` exits 1 with `cards: [] should be non-empty`; `lint.py` exits 0 printing nothing, with and without `--strict`, because it runs after the validator and does not repeat it (`lint.py:21`). Both now say `validate.py` refuses it and `lint.py` only reads a deck the validator accepted, and why that division exists. **(2)** "There are exactly seven" is the default path's count: a `custom` deck has the user typing `grid` and `type_scale` (`data/capacity.json`'s six rows carry no `custom` row), leaving five, and a named word list or an offered description lowers it again. The table of seven sources stays; the count is stated as path-dependent in the skill's §5 and slice item 6. **(3)** The skill's §4 called its ten-word example "the walk's `k-2` answers", and the mission's walk (§5.10 check 6, slice 08) is a three-word deck; the example is relabelled a `k-2` intake and the label's copies in slice item 2 and the task list go with it. No ruling is weakened — `custom` still asks and requires both values, and a default is still distinct from a constant. The mission's own copies of the three claims are corrected in the same pass: §5.3's step 1, §5.4's `vocab-new` paragraph, US1's acceptance and the G1 row. Prose only: no script, schema, template or ledger write; slice `02` only, slices 01 and 03–08 untouched. | resolve (replan) | §4 (US1), §5.3, §5.4, §5.5, seed deviations; slice `OPR.0.5.0.2` `## Replan (R-14)`; audit row `qitem-20270101020340-7a16abe5` |
| R-15 | P2 | **Replan: the placeholder gate's renderer line corrected after the audit's PASS, and four pointers that did not carry their claims.** Close-out `8096b51`, proof `proof/03-qa.md`; the build is faithful and the corrected line was prose that had never been measured — the `verified` note named only the seal, lint and validate runs. **(1)** §5.6 and §5.10 check 7 said `render_duplex.py` refuses the unsealed placeholder deck "at `require_approved`". Measured on the walk's own deck: it refuses at `require_cards`, `card 3 has an empty example_sentence`, one check earlier; `require_approved` is the line a deck whose text is complete gets, and the skill already said both. Both mission lines now say `require_cards`, and check 7 records the four measured outcomes with their exits: `validate.py` 1 naming the field; `lint.py` 1 plainly, 0 under `--allow-draft`, never naming the field; `render_duplex.py` 1 at `require_cards`; `approval_hash.py --write` 0, stamped. The `verified` line now names the renderer among what was run. **(2)** The intake's "lint exits 0" (R-14, §5.3) stays and is scoped to its own subject — a header-only deck, where there is no absent seal — and §5.3 now says the placeholder deck's plain `lint.py` exits 1: the two numbers are both true of their own deck and neither generalises. **(3)** The fetch skill's §8 cited `vocab-core` §1 for "runs *after* the validator and does not repeat it"; §1 lists the scripts and their exit codes, not this sentence. The pointer is now `lint.py:21`, the script's own docstring, and mission §5.5 carries the fact. **(4)** The fetch skill's §2 printed an `edition mismatch` line beside the walk's tie line as though the block were one transcript; the `k-2` walk's `apple` printed only the tie line, and `6-8`/`college` expect the full edition. §2 now says the lines come from separate runs, not one deck's transcript, and names each band's expected edition. **(5)** `measure.py` 5c's label named a paste where the check matches §5's instruction to list the candidates; relabelled outside the repository, re-run 52 PASS / 0 FAIL. The paste the Proof contract asks for is in `proof/03-qa.md`. Prose only: no product script, schema, template or ledger write; slice `03`'s skill and a `## Replan (R-15)` section only, slices 01, 02 and 04–08 untouched. | resolve (replan) | §5.3, §5.6, §5.10, seed deviations; `plugins/vocabcard/skills/vocab-fetch/SKILL.md` §§2, 8; slice `OPR.0.5.0.3` `## Replan (R-15)`; audit row `qitem-20270101021428-8cc1f62f` |

**Seed deviations (replans R-14 and R-15, 2026-12-31).**

| Row | Slice | Seed field | From | To | Why |
|---|---|---|---|---|---|
| R-14 | OPR.0.5.0.2 | `## Mini-requirements` items 6 and 8; the task-list item that ran the intake; `## Proof contract` item 2; a new `## Replan (R-14, 2026-12-31)`; `## Source material`; `## Status` | item 6: quote "the seven" values back; item 8: a header-only deck is not admissible to `validate.py` or `lint.py`; proof item 2: the walk's `k-2` answers with the seven defaults quoted back; the task-list item ran the intake against the walk's answers | item 6: the count is the default path's (seven there, five on `custom`); item 8: `validate.py` refuses it and `lint.py` only reads a deck the validator accepted; proof item 2: a `k-2` intake, seven defaults on this path; the task-list item runs the intake on a `k-2` example | The audit of the build PASSed (`263a053`, `proof/02-qa.md`) and measured the three claims false: `lint.py` exits 0 on that deck, `data/capacity.json` has no `custom` row so a `custom` deck leaves five defaults, and the mission's walk is three words where the example is ten. Only an audited slice's prose changed; its id, `depends_on` (`OPR.0.5.0.1`), `hacf_touches`, `hacf_oracle` and its build are unchanged |
| R-15 | OPR.0.5.0.3 | `plugins/vocabcard/skills/vocab-fetch/SKILL.md` §§2 and 8; a new `## Replan (R-15, 2026-12-31)`; `## Source material`; `missions/release-0.5.0/SPEC.md` §5.3, §5.6, §5.10 check 7 and the `verified` line | §8 cites `vocab-core` §1 for "runs after the validator and does not repeat it"; §2 prints an `apple: edition mismatch …` line beside the walk's tie line as one transcript | §8 cites `lint.py:21`, the script's own docstring; §2 says the three lines are shapes from different bands' runs, and that the `k-2` walk's `apple` printed only the tie line | The audit of the build PASSed (`8096b51`, `proof/03-qa.md`); it measured the renderer refusing the placeholder deck at `require_cards`, not `require_approved`, and found `vocab-core` §1 does not carry the ordering sentence and the `k-2` walk's `apple` carries no edition line. The slice's id, `depends_on`, `hacf_touches`, `hacf_oracle` and its audited build are unchanged |

### 5.12 Blast radius, ledger and execution checklist

1. Create node `skill_chain` (dimension `Module`, `member_of: [vocabcard]`, files: the seven
   `SKILL.md` paths, `depends_on: [deck_schema, deck_validator, sense_ranker, deck_linter,
   approval_hash, duplex_renderer]`) with `hyper_ledger.py ensure-node`. Slice `01` does this first.
2. Write `vocab-core` first — the other six cite it, and a missing fact there is copied six times.
3. Then `vocab-new` → `vocab-fetch` → `vocab-draft` → `vocab-review` → `vocab-render` → `vocab-restyle`,
   in chain order.
4. Run the walk in §5.10 check 6 on the staged `.cache/index.sqlite`; record the deck, the report and
   the PDF in the proof, with checks 7–9's refusals.
5. The plugin manifest is not edited. If a future Claude Code release requires an explicit skills array,
   that is a v1.0.0 CI question and is recorded, not guessed at here.

### 5.13 Dependencies

None new. The chain calls scripts already shipped and reads files already committed. `uv` remains the
runner; no skill installs anything.

## 6. Negative Constraints

- **DO NOT** put a decision in prose that a script already makes: the sense, the seal, the layout, the
  fit and the validation are the scripts'.
- **DO NOT** re-implement, wrap or "improve" a script's check inside a skill.
- **DO NOT** let a skill write an `approval_hash`, or run `--re-approve` before G3 has shown the new text.
- **DO NOT** run the seal unless a `validate.py` run **ran and exited 0**; a run that could not happen —
  missing script, import error, unreadable deck, crash, signal, timeout — is a refusal, never a pass.
- **DO NOT** produce a seal, a fit report or a PDF from a deck carrying an empty `example_sentence`.
- **DO NOT** let the mission read as if `approval_hash.py` enforces the schema; it does not, and the
  script change that would make it do so is owed, not done (§5.6).
- **DO NOT** let `vocab-fetch` write a placeholder when `allow_agent_draft_examples` is `false`.
- **DO NOT** ship a seed word list, a starter deck or example content in this version.
- **DO NOT** edit the plugin manifest for skill discovery; the directory convention is the mechanism.
- **DO NOT** change the deck schema, `lint.py`, `approval_hash.py` or the renderer.
- **DO NOT** route around a refusal — dark print, fit failure, refused sense, missing index, unfilled
  placeholder — or present one as a warning the user may ignore.
- **DO NOT** run the indexer from a skill.
- **DO NOT** claim the chain works before §5.10 check 6 has been walked and recorded.
- **DO NOT** cite any PROPOSED lore node as a constraint; none is approved.

## 7. Risks and Mitigation

| Risk | Impact | Mitigation |
|---|---|---|
| A skill drifts from the script it calls. | The user follows a flag that no longer exists. | §5.10 check 3 asserts every named script and flag against `--help`, and the five render exit-1 lines against the source. |
| Transcription errors when a skill writes YAML. | A card that validates but says the wrong thing. | The nine-row mapping is the only copy rule; `validate.py`, `lint.py` and the seal each verify afterwards. |
| The seal is written before every week is reviewed. | Unreviewed text is sealed as approved. | One seal, after the last round (§5.4); the rounds are weekly and the seal is the final act. |
| A placeholder is sealed and printed. | An empty back reaches paper. | The seal is gated on a `validate.py` run that ran and exited 0, fail-closed against every path where it did not run; the placeholder fails it at every stage. The gate is prose, so check 7 pastes the state and the refused seal rather than asserting it. |
| The prose gate is bypassed by a hand-run script. | The same empty back, outside the chain. | Named, not hidden: `approval_hash.py` does not validate (§5.6). The structural fix is that script calling the validator — a v0.3.0-owned change that cannot be made in place, owed and not done, carried by queue row `qitem-20270101014346-49c08c983d3a8c94` rather than by this version. |
| A re-seal blesses an edit no gate saw. | An unauthorised change is stamped. | Only `vocab-draft` runs `--re-approve`, only after G3 sign-off, and stderr's `re-approved` lines are the record. |
| A week's page-fill warning is treated as noise. | The gate stops being read. | Exit 3 is named as the normal end state; G4 decides once, and the proof records it. |
| The user tries to print a dark deck. | A confusing failure at the last step. | `vocab-new` says it at intake; `vocab-render` repeats the renderer's one line, says `<deck>.html` exists and offers `--preview`. |
| The chain assumes a tagged v0.4.0. | Planning against something that does not exist. | The plan is written against the audited slices; nothing depends on the tag. |
| A word silently disappears from the deck. | The teacher does not notice a missing card. | Every dropped word is named with its class and the script's own line in `vocab-fetch`'s report. |

## 8. Success Metrics

| Metric | Threshold | Check |
|---|---|---|
| Seven skills discoverable | Seven `SKILL.md` files, frontmatter parseable, `name` matches the directory | check 1 |
| One path, no orphans | Each of the six step skills names exactly one successor; `vocab-core` names none | check 2 |
| Script coverage | Every flag a skill cites appears in that script's `--help`; the five render exit-1 lines are quoted from source | check 3 |
| The walk | A 3-word k-2 deck, including one placeholder card, reaches a PDF with `pass: true` and an even page count; review's exit 3 accepted at G4 and recorded | check 6 |
| The placeholder gate | The output is pasted: `validate.py` exit 1 on an unfilled placeholder, the unsealed deck refused by the renderer, the seal refused by draft's gate with its exit code and message, and the seal's own acceptance of the placeholder shown as the owed gap | check 7 |
| Re-seal | A sealed deck, edited, is re-sealed by `--write --re-approve` after G3, with the stderr line quoted | check 9 |
| Refusals surface | Dark print, an over-long card and a print-block error each stop the chain with a named next step | check 8 |
| No product drift | `git diff` over `scripts/`, `schemas/`, `templates/` is empty | check 10 |

## Slices

<!-- BEGIN HACF GENERATED: slices -->
| id | slice | intent |
|---|---|---|
| OPR.0.5.0.1 | slices/01-core-reference | Write the reference skill every step skill points at — scripts, exit codes, paths, the nine-row card mapping, the index build and the refusal list — and create the ledger node the chain owns. |
| OPR.0.5.0.2 | slices/02-intake | Write the intake skill: eight answers plus a stated default table produce a deck header with all twelve required values and a words.txt, with every default quoted back. |
| OPR.0.5.0.3 | slices/03-word-to-card | Write the fetch skill: one card per resolved word by the nine-row mapping, two refusal classes each with its remedy, and the bounded placeholder for an exampleless word. |
| OPR.0.5.0.4 | slices/04-weekly-draft | Write the human gate: weekly rounds with per-card sign-off, the one agent-authored example over a placeholder, and a seal permitted only by a validate run that ran and exited 0. |
| OPR.0.5.0.5 | slices/05-review-routing | Write the review skill: validate then lint --strict, no edit ever, failures routed by field class, and an exit 3 presented as a decision rather than a pass. |
| OPR.0.5.0.6 | slices/06-render-and-fit | Write the render skill: run the renderer, classify all five exit-1 causes by their artefact and line, read the fit report only when it exists, and state the dark refusal with the HTML it leaves. |
| OPR.0.5.0.7 | slices/07-restyle | Write the restyle skill: the print block is the only thing it may change, a preview comes first, and it re-enters review and render without re-approving text. |
| OPR.0.5.0.8 | slices/08-chain-walk | Walk the finished chain end to end on the real index — three k-2 words including one exampleless card — and record the deck, diagnostics, fit report, PDF, refusals and re-seal. |
<!-- END HACF GENERATED: slices -->

## Status

- compiled
