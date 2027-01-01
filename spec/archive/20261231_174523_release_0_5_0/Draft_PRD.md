---
intent: 'Give VocabCard one guided path from intake to a printed duplex sheet: seven Claude Code skills, each a thin contract over the shipped scripts, with the human gates at the three places judgment is needed and nowhere else.'
hacf_schema: 1
hacf_type: SuperPRD
hacf_status: draft
lore_refs: []
---

# SuperPRD: v0.5.0 — The Seven-Skill Chain

## 1. Introduction and Goals

**Problem.** Every decision and every gate now exists as a script, but nobody can drive them. A user
would have to know that the sense choice lives in `disambiguate.py`, that the seal covers ten fields
and not the print settings, that `lint.py --strict` exits **3** for warnings and 1 for errors, that the
renderer refuses a dark deck, and that the index must be built before any of it. That knowledge is in
`SPEC.md` and the mission records, which is not where a teacher is.

**Solution (v0.5.0).** Seven `SKILL.md` files, no product code, no schema change. Each skill is a thin
contract: it reads one artefact, calls named scripts, refuses the things the product refuses, and hands
to exactly one next skill. The scripts remain the only thing that decides anything — the skills choose
order, ask the human, and transcribe.

**The chain, end to end.**

| # | Skill | Reads | Writes | Scripts it calls | Hands to |
|---|---|---|---|---|---|
| 0 | `vocab-core` | — | — | *none — a reference, never invoked* | any |
| 1 | `vocab-new` | the user's answers | `deck.yaml` header + `words.txt` | none (transcription of answers) | `vocab-fetch` |
| 2 | `vocab-fetch` | `deck.yaml`, `words.txt`, `.cache/index.sqlite` | `deck.yaml` cards with provenance | `fetch_word.py`, `disambiguate.py` | `vocab-draft` |
| 3 | `vocab-draft` | `deck.yaml`, one week at a time | approved card text; the seal | `approval_hash.py --write` | `vocab-review` |
| 4 | `vocab-review` | `deck.yaml` | nothing — diagnostics only | `validate.py`, `lint.py --strict` | `vocab-draft` (fail) / `vocab-render` (pass) |
| 5 | `vocab-render` | an approved `deck.yaml` | PDF, HTML, `fit_report.json` | `render_duplex.py` | the user (print) / `vocab-draft` (fit fail) |
| 6 | `vocab-restyle` | `deck.yaml`, a print change | `print` block, a preview PNG, a re-render | `render_duplex.py --preview`, then a full render | `vocab-review`, then back here |

**The value loop.** A teacher runs `vocab-new`, answers six questions, and has a deck header and a word
list → `vocab-fetch` turns each word into a card whose sense the ranker selected and whose provenance
`fetch_word.py` produced → `vocab-draft` walks the cards a week at a time and seals the deck once every
card is approved → `vocab-review` refuses anything the schema, the licences or the seal disagree with →
`vocab-render` prints or names the cards that do not fit → the teacher prints at 100%, flip on long
edge, and cuts. `vocab-restyle` repeats the last two steps when the paper or the type changes.

**Deliberate absence.** v0.5.0 writes instructions. It adds no script, changes no schema, drafts no deck
content (that is v0.6.0), and does not touch the renderer.

**Decisions carried in, not re-opened.**

- **v0.4.0 is untagged** and its mission close is paperwork in flight. This plan is written against what
  its slices **delivered and audited** — the sheet templates, the render engine, the capacity/split rule,
  the colophon clearance and the schema's grid wording — not against a tag that does not exist. Nothing
  here depends on the tag landing.
- **A dark deck cannot be printed.** The renderer refuses it; the chain surfaces that refusal and offers
  `--preview`, which is the only path that renders a dark card.
- **The ranker never invents a sense.** A word whose candidates are all ineligible is a refusal the human
  resolves, not something the chain works around.
- **The content gate is answered**: the school bands apply a project-authored content list, and an
  override exists only per candidate index, per deck, by the human.

## 2. Confidence Mandate

**Confidence in this draft: 9 of 10.** Each skill's contract, the failure routing and the gate placement
are specified precisely enough to write against and to attack. The point withheld from the 10 is not a
missing decision but a missing proof: nothing here has been run as a chain, because the chain is what
this version writes. The first execution of the whole path is v0.5.0's own proof, and until it runs, the
contracts are a plan.

Two facts that constrain the build and are recorded rather than assumed:

- **The plugin manifest does not list skills.** `plugins/vocabcard/.claude-plugin/plugin.json` carries
  `name`, `description`, `version`, `license` and `author`; it has no skills array, and Claude Code
  discovers a skill from the `skills/<name>/SKILL.md` directory. The handoff's acceptance line — "the
  plugin manifest lists all 7 skills cleanly" — is therefore met by seven well-formed directories plus a
  valid manifest, not by an edit to the manifest (§5.10).
- **The index is built outside the chain.** `index_kaikki.py` fetches and builds; no skill runs it. A
  deck build against a missing index is a refusal pointing at `vocab-core`'s index instructions (§5.4).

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

Each file is YAML frontmatter (`name`, `description`) plus a body. Nothing else is created or edited.

### Out of scope

- **Any script change.** Not `lint.py`, not `approval_hash.py`, not the renderer — the chain adapts to
  what they do, including their exit codes (§5.7).
- **Any schema change**; the deck schema is frozen and v0.4.0 has just finished correcting its grid
  prose.
- **Deck content**: starter decks and word lists are v0.6.0.
- **Index building**: `index_kaikki.py --download` and the build are operator steps documented by
  `vocab-core`, not a chain step.
- **CI, README, plugin-manifest edits, release tags** — v1.0.0.
- **A new file format.** The chain adds no `.json`/`.yaml` shape of its own; `words.txt` is a plain list
  and the deck is the deck.

## 4. User Stories (Atomic)

| ID | User Story | Acceptance Criteria | Priority |
|---|---|---|---|
| US-001 | As a teacher, I want one command to start. | `vocab-new` asks six questions (band, words, page size, grid, theme, type scale), writes a deck header and `words.txt`, and names `vocab-fetch` as the next step. | P0 |
| US-002 | As a teacher, I want cards built from the index, not invented. | `vocab-fetch` writes one card per resolved word, copying `definition.*` and `example.*` from the rank document's `selected` candidate; no card text is authored. | P0 |
| US-003 | As a teacher, I want to know when a word cannot become a card. | Every word the ranker refuses or the fetch cannot resolve is named with its reason, and the deck is written without it; nothing is faked to keep the count. | P0 |
| US-004 | As a reviewer, I want approval to be a real gate. | `vocab-draft` walks one week per round, requires an explicit sign-off per card, and seals only after the final round approved every card. | P0 |
| US-005 | As a reviewer, I want review to refuse, not repair. | `vocab-review` runs `validate.py` then `lint.py --strict`, never edits a card, and routes each failure to the skill that owns it. | P0 |
| US-006 | As a user, I want the fit report to stop a bad print. | `vocab-render` exits on the report: `pass: false` names the overflowing cards and returns to `vocab-draft`; a dark deck is refused with the two print themes named. | P0 |
| US-007 | As a user, I want to change paper or type without re-approving text. | `vocab-restyle` edits only the `print` block, previews one card, re-runs review and render, and never touches a sealed field. | P1 |
| US-008 | As a maintainer, I want the chain to be seven discoverable skills. | Seven `skills/<name>/SKILL.md` files with parseable frontmatter carrying non-empty `name` and `description`; each body names its next skill; the plugin manifest still parses. | P0 |
| US-009 | As a maintainer, I want no skill to improvise a decision. | Every card text, licence, sense and layout value on the path comes from a script's output; the only YAML a skill writes is transcription, verified afterwards by `validate.py`, `lint.py` and the seal. | P0 |

## 5. Technical Specifications

### 5.1 Starting point (measured)

- **Base:** `616e024` on `feature/v0.4.0`. v0.4.0's six slices are `audited`; the version is untagged.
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
  | `approval_hash.py` | `DECK [--write] [--re-approve]` | 0 sealed/matched; 1 mismatch, malformed card, failed verification; 2 usage |
  | `render_duplex.py` | `DECK --out DIR [--preview N] [--chromium PATH]` | 0 printed and `pass`; 1 deck/browser/font/fit failure; 2 usage, including the dark refusal |

- **What the chain may rely on**: the rank document's `selected` (with `tie`, `margin`, `components`),
  `excluded` with reasons, `content.matches`, and `edition.matches`; the fetch document's `index.edition`
  and candidate provenance; the fit report's per-card `overflow_px`, `back_row`/`back_col` and `pass`.
- **The example window** is the ranker's scoring rule, `EXAMPLE_TOKENS = (4, 18)`: an example inside it
  that contains the headword earns the ranker's only score component. It is not a filter, and a card
  whose example is longer still ranks and still prints if it fits.

### 5.2 File inventory (exactly what v0.5.0 creates)

| Path | Purpose |
|---|---|
| `plugins/vocabcard/skills/vocab-core/SKILL.md` | Reference: scripts, exit codes, schema, fonts, index build, refusal list (§5.4) |
| `plugins/vocabcard/skills/vocab-new/SKILL.md` | Intake: six answers → deck header + `words.txt` |
| `plugins/vocabcard/skills/vocab-fetch/SKILL.md` | Words → cards with provenance and assigned `n`/`week` |
| `plugins/vocabcard/skills/vocab-draft/SKILL.md` | Weekly rounds, agent-draft examples, the seal |
| `plugins/vocabcard/skills/vocab-review/SKILL.md` | validate + lint, never edits, routes failures |
| `plugins/vocabcard/skills/vocab-render/SKILL.md` | Render, fit report, print instructions |
| `plugins/vocabcard/skills/vocab-restyle/SKILL.md` | Print settings only, preview first, then re-render |

### 5.3 The one deterministic path

The order is fixed; a skill never skips forward and never runs a sibling's script.

1. **`vocab-new`** — six answers → `deck.yaml` with the top-level block and `cards: []`, plus
   `words.txt` (one word per line, the format `index_kaikki.py --words` already accepts). No script.
   A deck in this state is **not admissible** to `validate.py` or `lint.py`: the schema requires at
   least one card, and the chain says so rather than pretending otherwise.
2. **`vocab-fetch`** — per word, in `words.txt` order: `fetch_word.py --word W --db .cache/index.sqlite`
   → the fetch document → `disambiguate.py --fetch - --grade-band B` → the rank document → one card.
   Writes `deck.yaml` once at the end.
3. **`vocab-draft`** — per week: present the cards, take edits and sign-offs, write agent-draft examples
   where the fallback left none; at the end of the last round, `approval_hash.py --write`.
4. **`vocab-review`** — `validate.py`, then `lint.py --strict`. No edits.
5. **`vocab-render`** — `render_duplex.py --out build/`; surface `fit_report.json`; print instructions.
6. **`vocab-restyle`** — on a print change: edit `print` only, `render_duplex.py --preview N`, then
   re-enter at step 4 and 5.

### 5.4 Skill contracts

**`vocab-core`** — a reference, never invoked. Its body is the lookup table the other six point at:
which script does what; the exit codes above; where `deck.schema.json`, the two fonts, `data/content_flags.txt`
and the templates live; how the index is built and where it goes; and the list of things the product
refuses. It states plainly that it is not a step in the chain, so a reader cannot mistake it for one.

**`vocab-new`** — asks, in this order, one at a time: grade band (`k-2 … gre` or `custom`); the words
(a pasted list, or the band's seed list named as the source — it writes the words either way, so the
next version's seed lists drop in without changing this skill); page size (`letter`/`a4`); grid
(`2x2 … 2x6`); theme (`color`/`mono`/`dark`); type scale (defaulting to the band's). It writes the deck
header exactly as the schema requires and `words.txt`, then names `vocab-fetch`. For `dark` it says once,
at intake, that the deck will preview on screen and cannot be printed — the refusal belongs here too,
not only at the renderer.

**`vocab-fetch`** — refuses to start without the index, naming the path it looked for and pointing at
`vocab-core`. Per word, it runs fetch then rank and treats these outcomes distinctly:

- **resolved** — build the card: `definition` from `selected.definition`, `example_sentence` from the
  candidate's example text (`needs_agent_draft: true` when there is none), `part_of_speech`, `word`, and
  the nine provenance fields copied field-for-field from the fetch document, with `modified: false` and
  `modifications: ""`;
- **refused** (exit 1, `Refusal`) — record the word, the rank document's `excluded` reasons, and the
  document path; ask the human for a decision (drop it, or re-run allowing one content-flagged
  candidate by index); never invent a sense;
- **not found** (`found: false`) — record and ask; a word the index does not hold cannot become a card.

It assigns `n` (1…N in `words.txt` order) and `week` (`floor((i-1) / cards_per_page) + 1`, so one week
is one sheet), and writes the deck once, after the human has resolved or dropped every blocked word.
Because both are positional, removing a word later is a renumbering the seal does not notice — the seal
covers text and provenance, not `n` or `week` (§5.6).

**`vocab-draft`** — the human gate. It walks one week per round, shows each card's word, definition,
example, provenance and — where the ranker tied — `selected.tie` and `selected.margin`, so the human
sees a proposal rather than a verdict. It accepts edits to definitions and examples, and writes an
agent-draft example only where `needs_agent_draft` is true and `source_policy.allow_agent_draft_examples`
is `true`; such a sentence is `example_source: agent_draft`, `example_id: null`, and its
`example_license` is the deck's own `source_policy.license`. It seals **once**, after the final round:
`approval_hash.py --write` stamps every null card, so a per-week seal would seal weeks nobody has
reviewed — the rounds are weekly, the seal is the last act (§5.5, G3).

**`vocab-review`** — runs `validate.py`; on exit 1 it reports the `path: message` lines verbatim and
routes by path (a schema error in a card is `vocab-fetch`'s transcription or `vocab-draft`'s edit). On
exit 0 it runs `lint.py --strict` and distinguishes **exit 1** (errors: provenance, licence, seal,
ordering, page fill) from **exit 3** (warnings only: an unapproved `agent_draft` example, a week's cards
not filling its sheet). Warnings are presented for a decision — fix, or accept and re-run without
`--strict` to record the acceptance — and review never edits a card.

**`vocab-render`** — runs `render_duplex.py --out build/`; on 0 it surfaces the sheet count, the page
size and the print instructions (double-sided, flip on long edge, 100% / actual size, cut on the dashed
lines). On **1** it quotes the failing cards from `fit_report.json` (`n`, `overflow_px`) and returns to
`vocab-draft`; it never suggests shrinking type, because the renderer will not do it. On **2** with a
dark deck it repeats the renderer's one-line refusal and offers `--preview`.

**`vocab-restyle`** — changes only the `print` block (`page_size`, `grid`, `cards_per_page`,
`type_scale`, `theme`); `type_scale` may also change on the deck. It previews the worst-looking card
with `--preview N` — the only way to see a `dark` card — and then re-enters review and render, because a
new grid changes the fit and the per-week page arithmetic. It states that a restyle needs no
re-approval: the seal covers the ten text and provenance fields, none of which it touches.

### 5.5 The human gates

| Gate | Where | What the human decides | What happens on a refusal |
|---|---|---|---|
| G1 | `vocab-new` | The six intake answers | Nothing is written; the skill re-asks |
| G2 | `vocab-fetch` | Each refused or missing word: drop it, or allow one flagged candidate | The deck is written without that word; the report names it |
| G3 | `vocab-draft` | Every card's final text, week by week, then the seal | The round loops on the same week; no seal until the last round approves all |
| G4 | `vocab-review` | Accept a warning, or fix it | A fix re-enters `vocab-draft`; an acceptance re-runs review without `--strict` |
| G5 | `vocab-render` | Print, or fix the overflows | A fit failure re-enters `vocab-draft` with the named cards |
| G6 | `vocab-restyle` | The preview, before a full re-render | No full render; the print block stays as previewed or is reverted |

A gate failure always re-enters the skill that owns the artefact — never the one that noticed. The
artefact that travels back is the script's own output: the rank document for G2, the lint diagnostics for
G4, `fit_report.json` for G5.

### 5.6 What a skill may write, and what verifies it

The chain writes exactly three things as text: the deck header, `words.txt`, and card fields transcribed
from a script's JSON. Everything else is a script's output.

- **Header** (`grade_band`, `title`, `description`, `print.*`, `source_policy.*`): written by `vocab-new`
  from the answers. The `print` block's five keys and the `source_policy` block's four are fixed by the
  schema; no value is invented.
- **Cards**: `word`, `part_of_speech`, `definition`, `example_sentence` and the nine provenance fields
  are copied from the rank/fetch documents; `n` and `week` are positional; `approval_hash` is written by
  `approval_hash.py`, never by a skill.
- **The verifiers.** `validate.py` checks the shape and the four invariants; `lint.py` checks provenance
  completeness, licence-to-source agreement, ordering, page fill and the seal; `approval_hash.py`
  refuses a malformed card. A transcription error therefore has three chances to be caught before ink,
  which is why no skill needs to re-implement a check.

### 5.7 Failure routing

| Signal | Meaning | Re-enters |
|---|---|---|
| `fetch_word.py` exit 1 | Missing/foreign index, or a corrupt row | The operator: build or point at an index (`vocab-core`) |
| `disambiguate.py` exit 1 | Every candidate ineligible, or no candidates | G2: the human drops or overrides the word |
| `validate.py` exit 1 | Schema or invariant error | `vocab-fetch` if a card was never complete; `vocab-draft` if an edit broke it |
| `lint.py` exit 1 | Provenance, licence, seal, ordering or page fill | `vocab-draft` for text/seal; `vocab-fetch` for provenance it wrote |
| `lint.py` exit 3 | Warnings only | G4: fix, or accept and re-run without `--strict` |
| `approval_hash.py` exit 1 | Mismatch without `--re-approve`, or a malformed card | `vocab-draft`: a human re-approves the changed card |
| `render_duplex.py` exit 1 | Fit failure, missing font, no browser | `vocab-draft` (fit) or the operator (font/browser) |
| `render_duplex.py` exit 2 | Dark deck, or a usage error | `vocab-restyle` (change theme) or `--preview` |

### 5.8 What the chain refuses to do

It cannot shorten a definition by shrinking type, print a `dark` deck, invent a sense the ranker
refused, write a definition from scratch, seal a card nobody approved, bypass `lint.py`, or build the
index for the user. Each of those is a refusal with a named next step, not an error to work around.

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
behaviour and stays wherever this section goes.

### 5.10 Acceptance and test plan

Nothing here is a unit test: v0.5.0 has no code. The proof is a walk of the chain and a set of static
checks.

| # | Check | Expectation |
|---|---|---|
| 1 | Frontmatter of all seven files | Parses as YAML; non-empty `name` matching the directory; non-empty `description` |
| 2 | Next-skill handoff | Each body names its successor; `vocab-core` names none and says it is not a step |
| 3 | Script coverage | Every script named in the chain exists at the path the skill gives; every flag used appears in that script's `--help` |
| 4 | Exit-code agreement | The codes each skill cites match §5.1, including `lint.py --strict` = 3 and `render_duplex.py` dark = 2 |
| 5 | Manifest | `plugin.json` and `marketplace.json` still parse; seven `skills/` directories exist |
| 6 | The walk | A three-word `k-2` deck through `new → fetch → draft → review → render` on the real index, recorded in the proof: the deck, the diagnostics, the fit report, the PDF |
| 7 | Refusal walk | One dark deck refused with its one line; one over-long card returning to `vocab-draft` from `fit_report.json` |
| 8 | No drift | `git diff` over `scripts/`, `schemas/`, `templates/` is empty after the version |

### 5.11 Blast radius and execution checklist

1. Add node `skill_chain` (`member_of: [vocabcard]`, `files:` the seven SKILL.md paths) and edge it
   `depends_on: [deck_schema, deck_validator, sense_ranker, deck_linter, approval_hash, duplex_renderer]`.
2. Write `vocab-core` first — the other six cite it, and a missing fact there is copied six times.
3. Then `vocab-new` → `vocab-fetch` → `vocab-draft` → `vocab-review` → `vocab-render` → `vocab-restyle`,
   in chain order.
4. Run the walk in §5.10 check 6 on the staged `.cache/index.sqlite`; record the deck, the report and
   the PDF in the proof.
5. The plugin manifest is not edited. If a future Claude Code release requires an explicit skills array,
   that is a v1.0.0 CI question and is recorded, not guessed at here.

### 5.12 Dependencies

None new. The chain calls scripts already shipped and reads files already committed. `uv` remains the
runner; no skill installs anything.

## 6. Negative Constraints

- **DO NOT** put a decision in prose that a script already makes: the sense, the seal, the layout, the
  fit and the validation are the scripts'.
- **DO NOT** re-implement, wrap or "improve" a script's check inside a skill.
- **DO NOT** let a skill seal a card, or write an `approval_hash`, by hand.
- **DO NOT** ship a seed word list, a starter deck or example content in this version.
- **DO NOT** edit the plugin manifest for skill discovery; the directory convention is the mechanism.
- **DO NOT** route around a refusal — dark print, fit failure, refused sense, missing index — or present
  one as a warning the user may ignore.
- **DO NOT** run the indexer from a skill.
- **DO NOT** claim the chain works before §5.10 check 6 has been walked and recorded.
- **DO NOT** cite any PROPOSED lore node as a constraint; none is approved.

## 7. Risks and Mitigation

| Risk | Impact | Mitigation |
|---|---|---|
| A skill drifts from the script it calls. | The user follows a flag that no longer exists. | §5.10 check 3 asserts every named script and flag against `--help`; the check is re-run at audit. |
| Transcription errors when a skill writes YAML. | A card that validates but says the wrong thing. | Values come from the script's JSON; `validate.py`, `lint.py` and the seal each verify afterwards. |
| The seal is written before every week is reviewed. | Unreviewed text is sealed as approved. | One seal, after the last round (§5.4); the rounds are weekly and the seal is the final act. |
| A week's page-fill warning blocks a legitimate partial week. | Review fails on a deck the author wants. | `lint.py` exit 3 is distinguished from 1; G4 lets the human accept and re-record, never silently. |
| The user tries to print a dark deck. | A confusing failure at the last step. | `vocab-new` says it at intake; `vocab-render` repeats the renderer's one line and offers `--preview`. |
| The chain assumes a tagged v0.4.0. | Planning against something that does not exist. | The plan is written against the audited slices; nothing depends on the tag. |
| A word silently disappears from the deck. | The teacher does not notice a missing card. | Every dropped word is named with its reason in the deck's report from `vocab-fetch`. |

## 8. Success Metrics

| Metric | Threshold | Check |
|---|---|---|
| Seven skills discoverable | Seven `SKILL.md` files, frontmatter parseable, `name` matches the directory | §5.10 check 1 |
| One path, no orphans | Every skill names exactly one successor except `vocab-core` (none) and `vocab-render` (the user) | check 2 |
| Script coverage | Every flag a skill cites appears in that script's `--help` | check 3 |
| The walk | A 3-word k-2 deck reaches a PDF with `pass: true` and an even page count | check 6 |
| Refusals surface | Dark print and an over-long card each stop the chain with a named next step | check 7 |
| No product drift | `git diff` over `scripts/`, `schemas/`, `templates/` is empty | check 8 |
