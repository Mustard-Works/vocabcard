---
id: OPR.0.6.0
mission: release-0.6.0
stage: wip
verified: "2027-01-01 against scaffold (hyper_scope mission create)"
created: "2027-01-01"
intent: "v0.6.0 gives VocabCard its six starter grade-band decks and the text-budget rule that keeps their card text concise and printable: one shared per-band maximum in characters, a floor under each field, and the two-sentence definition maximum, all gated in lint.py."
depends_on: []
hacf_schema: 1
hacf_type: SuperPRD
hacf_status: compiled
node_id: null
lore_refs: [ADR-0011, ADR-0013, ADR-0035, ADR-0039, ADR-0041, ADR-0050, ADR-0051, ADR-0052, STORY-0011]
hacf_source: {draft: spec/active/Draft_PRD.md}
---

# SuperPRD: v0.6.0 — the six starter decks and the text-budget rule

## Intent

Give VocabCard its six starter grade-band decks and the text-budget rule that keeps their card
text concise and printable: one shared per-band maximum in characters, a floor under each field,
and the two-sentence definition maximum, gated in `lint.py` **before** the seal, not after it.

## 1. Introduction & Goals

**Problem.** A k-2 mockup printed a `friend` definition of 513 characters / 95 words and it ran into
the colophon; the renderer refuses overflow but there is no rule about how long a card's text may
be. The handoff also promises six starter decks (196 words) from a word list that **does not
exist** in the repository or on this host. v0.6.0 supplies both, and it must supply them in the
right order: the rule first, so no deck is approved under a rule that did not exist.

**Solution.** Four tests in `lint.py`, run before a card is signed off:

1. the definition carries at most **two sentences**;
2. a **floor under each field** — the definition is non-empty after `strip()`, the example carries
   at least **four whitespace words**;
3. one **shared per-band maximum in characters including spaces** on `definition + example`
   together, the exact minimum of the band's measured capacity curve.

Plus six starter decks (`examples/<band>/deck.yaml`), their word list, and the six-skill inventory
edit that stops the chain telling a human that no length rule exists.

**This mission is compiled from a red team report of 17 findings (2 P0, 8 P1, 7 P2) and records a
decision for every one of them** — §5.9. Two of those decisions change what the draft proposed:

- **the rule gates before the seal** (R-02), so the owner approves compliant text once;
- **an unmeasured layout is refused, not warned** (R-06), so the rule cannot silently not apply.

**Both owner questions are answered, and both answers are decisions of this mission** (2027-01-01):

- **R-01 — the promise.** The shape A TJ approved was described by a guarantee shape A does not
  deliver — *"it can never produce a three-word definition beside a two-hundred-character
  example"*. Asked whether to add the bound that would deliver it, or withdraw the promise, TJ
  chose **A** (`qitem-20270101033638-0f54922a84088905`, answer `definition-floor: "a"`): a
  **four-word minimum on the definition**, mirroring the example's existing four-word floor,
  alongside the shared per-band maximum. The promise therefore holds by construction. Measured cost
  in §5.2: 483 of the 18,792 buildable senses refused by the minimum alone, the whole rule at
  4.64–4.99% of that base.
- **The seed words.** Asked who authors the 196 starter words — the file the handoff cites does not
  exist — TJ chose **A** (`qitem-20270101033702-683a998223e7d293`, answer `seed-lists: "a"`): this
  version authors them, as project-authored selections per band, no third-party list text copied,
  `CC-BY-SA-4.0` with a REUSE annotation, locked only once all 196 resolve through the fetch chain
  and pass the rule (§5.7).

The six maxima are not a third question: they are the measured minima of each band's capacity curve
and apply either way.

**Deliberate absence.** No schema change (deck schema stays `0.1.0`), no new text category, no
agent-authored definition, no truncation, no type scaling, no A4 measurement, and no edit to the
closed missions `release-0.4.0` / `release-0.5.0`.

## 2. Confidence Mandate

**Settled by measurement (this pass, read-only over `.cache/index.sqlite`, 73,204 senses):** the six
exact minima; the refusal cost of the rule on three named denominators; the cost of the
**definition minimum the owner chose**, at two, three, four and five words; the fact that
the example floor's own count is `len(text.split())`, not `disambiguate.tokenize` (R-04), which
moves the example-floor refusals from 252 to 260 of 18,792.

**Settled by the owner, 2027-01-01:** the four-word minimum on the definition (`definition-floor:
"a"`) and this version authoring the 196 words (`seed-lists: "a"`).

**Settled by this resolution:** the per-deck order (R-02), the severity of an unmeasured layout
(R-06), the counting units (R-04), the fixture pair (R-05), the evidence run (R-07), the
denominators (R-08), the guarantee's wording (R-09), the human-edit licence reading (R-10), the
report contract (R-11), and the inventory (R-03). Each is in §5.9 with its reason.

**Nothing is open.** Both owner answers are recorded above with their queue rows, and every other
finding has a decision in §5.9. The mission is unblocked: slice 1 builds the rule with the four-word
minimum fixed, and slice 2 authors the word list. A slice that writes `368`, `280`, `308`, a
three-word floor or any other number of its own choosing is out of contract.

**Named limits, not gaps to be fixed here:** the guarantee holds for text whose wrapping behaves
like the measured filler (the fit gate is the only absolute gate); the sentence counter misses a
terminator that a closing quote follows (R-16); the minimum is attained at an *empty* example, so
the guarantee is soundness, not completeness (R-09); and three of the cited lore nodes are `stale:
true` with no node in the graph CANON, so nothing in §5.9 is binding lore (R-17).

## 3. Scope

### In scope

| Path | Change |
|---|---|
| `plugins/vocabcard/skills/vocab-core/scripts/lint.py` | The four tests — sentences, the two floors, the shared budget — the per-band table keyed by `(print.grid, print.type_scale)`, and the documented counting rules |
| `plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py` | The `split` block applies the one rule function; `split_violations` is populated; the pass-gate term can fail |
| `plugins/vocabcard/skills/vocab-core/data/capacity.json` | Five curves densified to every integer definition length; each row carries its exact minimum paired total as evidence |
| `tests/test_lint.py`, `tests/test_render_duplex.py` | The rule's cases, the counting limits, the tokenizer-parity table, the unmeasured refusal, the fixture-pair move, object-identity of the rule |
| `plugins/vocabcard/skills/vocab-core/wordlists/vocabcard-example-decks.yaml` | The 196-word six-band starter list, project-authored, with a provenance header |
| `plugins/vocabcard/skills/vocab-core/wordlists/README.md` | The selection method, the licence reads, the cross-band dedupe |
| `plugins/vocabcard/skills/vocab-core/examples/<band>/deck.yaml` (six) | The six starter decks |
| `plugins/vocabcard/skills/vocab-core/examples/<band>/README.md` (six) | Per-deck source notes and remaining warnings |
| six `SKILL.md` files | The complete inventory in §5.8: the rule replaces every "no length rule exists" sentence, and the per-deck order in `vocab-draft` / `vocab-review` |
| `REUSE.toml` | `wordlists/**` annotated `CC-BY-SA-4.0` (`examples/**` already is) |
| `spec/compiled/architecture.yml` | Written by `hyper_ledger.py` only: node `starter_decks`, and the marks its impact run makes |

### Out of scope

- Any schema change, any new text category, any agent-authored definition.
- Truncation, type scaling, dropping an example, a fixed split and any separate per-field
  **maximum**. The definition carries a **minimum**, not a maximum: a maximum cannot forbid a short
  definition beside a long example, which is the pair this version exists to make impossible.
- A4 capacity rows (the number applies; the guarantee is Letter-only; the fit gate governs).
- v1.0.0 items (CI, README, CHANGELOG, tag, physical print verification).
- Any edit to `missions/release-0.4.0/` or `missions/release-0.5.0/`.

## 4. User Stories (Atomic)

- **US1 — the number is ours, and it reproduces.** As the owner, I want the maximum to be a number
  we derived from the measurement, so I can approve a cost I can see. Acceptance: one maximum per
  measured layout, each the exact minimum of its paired curve; each printed with the refusals it
  causes on all 73,204 senses, on the 37,687 the ranker accepts, and on the 18,792 that can carry an
  example; the table reproduces from a named command with a named constant set.
- **US2 — an over-long card is refused before print, on every layout.** As a deck author, I want an
  over-long card refused before anything is printed. Acceptance: `lint.py` exits 1 naming the card,
  the field and the rule (`definition_sentences`, `definition_floor`, `definition_min_words`,
  `example_floor`, `shared_budget`, `budget_unmeasured`); a deck on a layout with no measured number
  fails `budget_unmeasured` rather than passing ungated; a sealed deck that fails cannot be printed.
- **US3 — collapsed fields are refused, and so is a definition too short to mean anything.** As a
  teacher, I want a field that carries text and a definition with substance. Acceptance: a
  definition under four words fails `definition_min_words` — so `"A language."` is **refused**, which
  is the cost the owner accepted when choosing the floor; a whitespace-only definition fails
  `definition_floor`; an example under four words fails `example_floor`; a definition that is long
  enough may spend the rest of the budget, up to `B − (a four-word example)` characters.
- **US4 — a failure shortens text, never type.** As a user, I want a failure to change the text.
  Acceptance: the refusal routes to a shorter gloss of the same sense, a human edit, or a different
  word, and the proof quotes a run of each; no code path changes `type_scale`, truncates a string,
  or empties a field.
- **US5 — the renderer's split check can fail.** As a maintainer, I want the split term to be real.
  Acceptance: `render_duplex.py` fills `split_violations` from the same function object `lint.py`
  exports (`render.split_rule is lint.split_rule`), sets `split.applied: true`, and a test proves a
  violating deck makes the pass gate false.
- **US6 — compatibility is stated honestly.** As an existing deck author, I want to know what
  changes. Acceptance: the note names the five new error classes, states that no committed deck
  exists, names the fixture's pair and the change it needs (R-05), and describes the per-card
  re-seal path.
- **US7 — six decks print immediately.** As a self-study learner, I want six starter decks.
  Acceptance: `examples/<band>/deck.yaml` with 20/24/32/32/40/48 cards on the handoff's grids and
  weeks, each `validate.py` exit 0 and `lint.py` exit 0, every card carrying full provenance and a
  non-null `approval_hash`.
- **US8 — the list is committed and licence-clean.** As a maintainer, I want a list we own.
  Acceptance: `wordlists/vocabcard-example-decks.yaml` holds exactly 196 words in six bands;
  `wordlists/README.md` records the selection method, the licence read for each named third-party
  reference (source, date, verdict) and the dedupe; no third-party list text is copied.
- **US9 — starter decks are approved per deck.** As the owner, I want to approve a deck, not 196
  cards. Acceptance: the per-deck sign-off paragraph is in `vocab-draft` once; each deck's proof
  quotes the owner's approval of that deck and the `approval_hash.py --write` record that followed a
  `validate.py` exit 0 and a silent `lint.py`.
- **US10 — a rule failure routes by evidence.** As a reviewer, I want the routing to be by class.
  Acceptance: `vocab-review` classifies each of the five rule lines as card text and names
  `vocab-draft` as the owner, quotes the routing table in its proof, and states that a rule line at
  G4 on a sealed deck is a defect, not the expected path.

## 5. Technical Specifications

### 5.1 The rule, in units a test can pin

| Test | Rule name | Counts | Threshold |
|---|---|---|---|
| 1 | `definition_sentences` | runs of `.` `!` `?` `…` followed by whitespace or end of text | ≤ 2 |
| 2a | `definition_floor` | `definition.strip()` — at least one non-space character | ≥ 1 |
| 2b | `example_floor` | `len(example.strip().split())` — **whitespace words**, the same count `disambiguate.py:494` uses for the 4–18 window (R-04) | ≥ 4 |
| 3 | `shared_budget` | `len(definition) + len(example_sentence)` — Unicode code points, spaces included | ≤ B for the deck's `(grid, type_scale)` |
| 2c | `definition_min_words` | `len(definition.strip().split())` — whitespace words, the same count as `example_floor` | ≥ **4** (the owner's choice, `definition-floor: "a"`); the smallest minimum that forbids a three-word definition |
| — | `budget_unmeasured` | the deck's `(grid, type_scale)` is not one of the five measured pairs | **error, exit 1** (R-06) |
| — | `budget_page_unmeasured` | `page_size` is not the measured Letter | warning (exit 3 under `--strict`) |

Every error is one `<json-path>: <message>` line naming the card, the field and the rule, exiting
1. Named limitations, each pinned by a test: an abbreviation followed by whitespace ("e.g. a tool")
splits; a terminator followed by a closing quote (`He said "go." Then he left.`) does **not** split
(R-16); `1 2 3 4` satisfies `example_floor` while being no sentence.

### 5.2 The constants, and the effective ceiling

`B` is keyed by `(print.grid, print.type_scale)`, the physical pair the table measured — not by
`grade_band`. The effective definition ceiling is `B − (a four-word example)`, which is the number a
teacher feels and the draft never stated (R-09 improvement).

| band | layout | B | effective definition ceiling (≈ B−20) | budget alone | whole rule / 73,204 | whole rule / 37,687 | whole rule / 18,792 buildable |
|---|---|---|---|---|---|---|---|
| k-2 | 2x2 `extra-large` | **369** | ≈349 | 17 | 1312 (1.79%) | 1266 (3.36%) | 872 (4.64%) |
| 3-5 | 2x3 `large` | **281** | ≈261 | 117 | 1377 (1.88%) | 1323 (3.51%) | 929 (4.94%) |
| 6-8 | 2x4 `standard` | **309** | ≈289 | 62 | 1339 (1.83%) | 1289 (3.42%) | 897 (4.77%) |
| 9-12 | 2x4 `standard` | **309** | ≈289 | 62 | 1339 (1.83%) | 1289 (3.42%) | 897 (4.77%) |
| college | 2x5 `compact-medium` | **293** | ≈273 | 90 | 1355 (1.85%) | 1305 (3.46%) | 911 (4.85%) |
| gre | 2x6 `compact` | **278** | ≈258 | 131 | 1386 (1.89%) | 1331 (3.53%) | 938 (4.99%) |

The table prices **the rule this mission ships**: the two-sentence maximum, the owner's four-word
definition minimum, the four-word example floor and the shared budget. Without the definition
minimum the same rule refuses 0.66–0.76% of 73,204, 1.21–1.39% of the valid, and 2.12–2.49% of the
buildable — the figures the draft carried; the owner chose the minimum and these are what it costs.

Band-independent components: the two-sentence maximum refuses **221** (205 of the valid 37,687);
the example floor refuses **260** of the 18,792 carrying an example (252 if the floor counted
`disambiguate.tokenize`, which is why R-04 had to be decided); the definition minimum refuses 836
(817 valid, 483 buildable).

**How the 221 is counted**, because the draft's 218 was not the same rule (the audit's finding).
Predicate: take `glosses_json[0]`, split it on runs of `.` `!` `?` `…` that are followed by
whitespace or the end of the text — `re.split(r"[.!?\u2026]+(?=\s|$)", gloss)` — drop every segment
that is empty after `strip()`, and count what is left, or 1 when nothing was found. More than two
is a violation. That is §5.1's own wording, executed. The draft's evidence script
(`propose_budget.py:sentences`) instead counted **terminator runs** —
`len(re.findall(...))`, floored at 1 — which is the number of boundaries, not of sentences. The two
counters give a different answer on **102** senses (a gloss whose last sentence carries no
terminator is under-counted by one; a run followed by nothing but whitespace is over-counted), of
which **five** cross the two-sentence threshold — four up, one down — so the draft's 218 becomes
**221**. The linter implements §5.1 and always did; it is the number that was wrong, not the rule.
This is R-07's failure in a second place: an evidence script pricing a rule the SPEC does not state.

**Against the physical floor.** 19/28/28/28/28/35 senses per band cannot fit at any budget with an
example. On the buildable base the shipped rule costs **27–46×** that floor (k-2 45.9×, gre 26.8×).
The earlier 13–21× priced the rule without the owner's definition minimum; the minimum roughly
doubles the cost, which is the price of the guarantee and was put to the owner as such.

**How the three denominators are produced**, stated so a reader can re-run them rather than trust
them (R-08). Read-only over `.cache/index.sqlite`, table `senses`
(`SELECT id, word, pos, glosses_json, examples_json FROM senses ORDER BY id`; the read is
`mode=ro` and writes nothing):

- **all — 73,204.** Every sense row.
- **valid — 37,687.** Those whose selected gloss (`glosses_json[0]`, with the row's `pos`) returns
  `None` from `disambiguate.validity_reason(...)` — the ranker's own definition-validity test.
- **buildable — 18,792.** Those whose `examples_json` decodes to a list carrying at least one
  object whose `text` is a **string with at least one non-space character** — exactly the predicate
  `propose_budget.py:read_senses` uses to choose a card's example, and the only senses that can
  become a sealed card at all (an empty example is refused, ADR-0052).
- **The 127 senses this excludes** — 73,204 − 54,285 − 18,792 — carry `examples_json = [{}]`: a list
  of **empty objects with no `text` key** (129 entries across the 127 senses), so no example can be
  read from them and they can never become a card with one. A base that counts them instead is
  **18,919**, and on that base the four-word minimum refuses **484** rather than 483, because one of
  the 127 (`jasmine`, *"A yellow color."*) has a three-word definition. The two bases give 2.57% and
  2.56%, and the same conclusion: this SPEC quotes the 18,792 one, and quotes it with this sentence.

**The definition minimum the owner chose — four words**, measured the same way (whitespace words —
the same count `example_floor` uses): a **two**-word minimum would refuse 161 (0.22% of 73,204; 159
valid; 87 buildable); **three** words 414 (0.57%; 401 valid; 234 buildable); **four** words — the
smallest minimum that forbids a three-word definition at all, and therefore the smallest that
delivers the shape-A promise — **836 (1.14%; 817 valid; 483 of the 18,792 buildable, 2.57%)**;
**five** words 2,056 (2.81%; 1,341 valid; 777 buildable). With the four-word minimum on top of the
shared budget the whole rule refuses **4.64–4.99%** of the buildable base (872–938 senses), against
2.12–2.49% without it.

**Withdrawn, and recorded because it was briefly put to the owner.** The first pass of this document
offered a 120-character **maximum** on the definition as the remedy. It cannot be one: a maximum
forbids definitions longer than 120 characters and does nothing about a three-word definition beside
a 200-character example, which totals 220 characters and is admitted under all six maxima. It would
have cost 6.49–6.56% of the buildable base (1,964 senses refused by the cap alone) and delivered
nothing. Only a **minimum** touches the pair — which is why the example already carries one.

### 5.3 The guarantee, stated soundly

`min over d of (d + ex(d))` is **the largest total the band is guaranteed to carry at every
definition length** — soundness, not completeness. In all six bands the minimum is attained at the
first definition length where the example is empty (`ex = 0`), a card Test 2 refuses and ADR-0052
forbids sealing; so the shared budget does **not** promise that a real pair fits everywhere (R-09).
On Letter, for text whose wrapping behaves like the measured filler, a pair within `B` fits; the fit
gate remains the only absolute physical gate. `capacity.json` is evidence and carries no rule; the
constants are a stated choice in `lint.py`, cited beside the curve.

### 5.4 Where the rule lives, and the report contract

`lint.py` is the only deterministic home: it exports one function object and one constant table.
`render_duplex.py` imports `lint.py` by path (the pattern it already uses for `validate.py`), fills
`split_violations` from that object, and sets:

- `split.applied: true` on every deck it renders — with R-06 an error, a rendered deck always has a
  number, so the vacuous `applied: false` case no longer exists (R-11);
- `split.budget_chars: B` and `split.floors` in the rule's own units:
  `{"definition_chars": 1, "example_words": 4}` (not `definition_words`, which named a unit the rule
  does not use);
- `split.rule: "text_budget_v1"` so a report reader can tell which rule produced it.

The one-implementation test asserts **object identity** — `render.split_rule is lint.split_rule` —
not equality of constants, so a change inside the function cannot pass the test while changing the
gate. Importing `lint.py` registers `approval_hash`, which imports `ruamel.yaml` at module level;
that dependency is already the chain's (the seal runs in `.venv`), so it is accepted and recorded in
the slice's dependency note, with a test that an unimportable rule module produces a named message
rather than a traceback.

### 5.5 The order: the rule gates before the seal (R-02)

The draft sealed at step 3 and linted at step 4, so a rule failure arrived after the owner had
signed — a fresh sign-off and `--write --re-approve` per refused card, on 196 starter cards. The
per-deck order is now fixed everywhere a deck slice appears:

1. `vocab-fetch` → `disambiguate.py` → cards;
2. **`lint.py --allow-draft`** (unsealed deck) — run by **`vocab-draft`**, which today "never lints";
3. **sign-off (G3)** — the human sees only text that already passes the rule;
4. `validate.py` exit 0 → `approval_hash.py --write` (the seal);
5. **`vocab-review`** runs `validate.py` then `lint.py --strict` (G4); on a sealed deck it **must be
   silent**, and a rule line there is a defect.

- **Which skill runs it:** `vocab-draft` runs `lint.py --allow-draft` before each sign-off and never
  `--strict`; `vocab-review` keeps `--strict` as the G4 re-run. `vocab-draft`'s own negative
  constraint ("Draft never lints, renders or restyles", `SKILL.md:19`) is amended to "never renders
  or restyles; it lints before the seal, because the owner must not approve text the rule refuses".
- **Where the re-seal path sits:** a rule failure at G4 routes to `vocab-draft` for that card, which
  shows the new text (a new G3), then `validate.py` and `approval_hash.py --write --re-approve`,
  which re-stamps only the cards whose text changed (`approval_hash.py:292–293`, `:362–367`).
- **What a failure routes to:** a shorter gloss of the same sense (92 senses carry two), a human
  edit, or a different word — never smaller type, never truncation.
- **The loop the red team found:** a future re-measurement that moves a constant re-gates sealed
  decks at G4 without touching a seal. Under this order that surfaces at G4 as a defect on text that
  passed the old number, and its remedy is a new version and a new approval — named in §7.

### 5.6 On failure: text, never type

A failing card is **refused, not adjusted**. Routes in cost order: **a different word** (the only
route usually available, and the one the starter lists are chosen to make unnecessary); **another
gloss of the same sense** (92 of 73,204 — rare); **the human's own edit**, taken verbatim by
`vocab-draft` after the new text is shown.

**The human-edit licence reading (R-10).** The chain takes a human's rewritten definition verbatim
and keeps `definition_license: CC-BY-SA-4.0`. That is the same licence value a *Wiktionary-derived*
gloss carries, so the file cannot tell the two apart. **The reading this version adopts:** the
licence field records the source of the definition text, a human edit of a Wiktionary-derived gloss
is an edit of that text under the same licence and is carried by the seal over the new string — and
an **agent-authored** definition is refused not for its licence string but because the chain has no
category that produces definition text at all (v0.5.0 §5.6). The gap — no value that says
"human-authored" — is a schema change and is carried forward as `qitem` debt in slice 1's proof, not
closed here.

### 5.7 The six starter decks and the word list that does not exist

**The owner chose this version authors the words** (`qitem-20270101033702-683a998223e7d293`,
`seed-lists: "a"`): project-authored selections per band, no third-party list text copied,
`CC-BY-SA-4.0` with a REUSE annotation, locked only once all 196 resolve through the fetch chain and
pass the rule.

| deck | words | grid | `cards_per_page` | weeks | type scale |
|---|---|---|---|---|---|
| k-2 | 20 | 2x2 | 4 | 5 | extra-large |
| 3-5 | 24 | 2x3 | 6 | 4 | large |
| 6-8 | 32 | 2x4 | 8 | 4 | standard |
| 9-12 | 32 | 2x4 | 8 | 4 | standard |
| college | 40 | 2x5 | 10 | 4 | compact-medium |
| gre | 48 | 2x6 | 12 | 4 | compact |
| **total** | **196** | | | | |

- **The list is project-authored** — six named bands, one word per entry, a provenance header. The
  handoff's references (Dolch; NGSL/NAWL/Octanove "aligned") inform the band's register only. **A
  licence is read before any of them is used**, from the project's landing page or licence
  statement, recorded in `wordlists/README.md` with its date and verdict; a share-alike,
  non-commercial or unidentified list is not committed and not used as a source of text (R-14).
- **A word must resolve and comply at its band's layout.** `disambiguate.py` emits
  `grade_signal: none`, so the gloss does not vary by band; the band-scoped part of the check is the
  budget (R-15). A word that fails is **replaced at list-authoring time, never silently dropped**;
  if a band cannot reach its count, the count is a decision for the lead, not the seat.
- **Batch sign-off, in the order the chain has.** One paragraph in `vocab-draft`, scoped to starter
  decks. **Before the sign-off:** `lint.py --allow-draft` (so the batch is shown compliant, §5.5), and
  the deck is presented as one batch — the cards as text, per-card previews (`render_duplex.py
  --preview N`, the only render an unsealed deck permits), and every card's nine provenance fields
  **reachable from the presentation** by pointing at the deck file and the artefact that prints
  them. **After the seal:** `validate.py` exit 0 → `approval_hash.py --write` → a verify run, and only
  then the sheet and its `fit_report.json`. **At G4:** `lint.py --strict` on the **sealed** deck, and
  it must be silent. Plain `lint.py` is not a step in this sequence: on an unsealed deck it exits 1
  with one `cards[N].approval_hash: not approved` line per card, so a sequence that lints between
  `validate.py` and the seal stops at its second step. **Reachable is not transcribed**: a
  presentation that names no artefact has shown nothing, which is how slice 03's batch was signed off
  with no provenance attached. **The presentation is generated**: it is the stdout of
  `.venv/bin/python3 ~/.hacf/vocabcard-hacf/bin/present_deck.py <deck.yaml>` — the project venv, because
  the script's `ruamel` import exits 3 on system python and a bare interpreter would read as a false
  defect — never text composed by a seat; the `sha256` it prints is over `"\n".join(lines)` with no
  trailing newline; and the auditor re-runs the script over the committed deck and compares it, so a
  presentation that cannot be regenerated is a defect rather than a stylistic choice. The sheet cannot precede the seal; the renderer refuses an unapproved
  deck. Personal decks keep the weekly rounds.
- **What the budget does not say.** It expresses "this text fits the cell", not "this is k-2
  language". A 200-character k-2 gloss in two sentences passes. The deck READMEs say so.

### 5.8 The complete inventory (R-03)

The draft listed three skill files. **Seven** assert that no length rule exists, and a grep finds
all seven — but only if it carries both wordings: five say "no length rule" and two say "no length
budget". The second wording is what let `vocab-restyle` escape the first pass of this inventory,
which is R-03 recurring: the inventory was already found incomplete once, for three files and half
of a fourth.

| File | Line | Change |
|---|---|---|
| `vocab-core/SKILL.md` | `:180–183` ("The definition length is open, and the text budget is unassigned") | Replaced by the rule: the four tests, the constants table's home, `budget_unmeasured` as an error, and the exit codes |
| `vocab-core/SKILL.md` | §2 (`capacity.json` field-by-field) | The new per-row evidence key (`exact_min_paired_total`) documented beside the curve |
| `vocab-draft/SKILL.md` | `:19` ("Draft never lints, renders or restyles") | Amended to "never renders or restyles; it runs `lint.py --allow-draft` before each sign-off" |
| `vocab-draft/SKILL.md` | `:108–112` ("do not shorten a definition that looks long: no length rule exists") | Replaced: the rule exists; shorten the text, never the type; the routes of §5.6 |
| `vocab-draft/SKILL.md` | `:440` ("Never asks for a definition or example length. That budget is unassigned") | Replaced: it never asks, and quotes the linter's number |
| `vocab-fetch/SKILL.md` | `:334` | The same replacement — fetch does not ask, and never discards a word for its gloss length |
| `vocab-new/SKILL.md` | `:205` | The same replacement |
| `vocab-render/SKILL.md` | `:282–284` ("There is no length rule and no budget here") | Replaced: the rule gates before the renderer; the fit gate remains the physical gate; a card over the budget never arrives |
| `vocab-restyle/SKILL.md` | `:201` ("**There is no length budget and no per-field cap**, here or anywhere in the chain") | Replaced: **the rule exists**, in `lint.py`, and it gates a card's text before the renderer; the fit gate remains the only physical gate; `capacity.json`'s per-field maxima stay a secondary measurement that is never a budget (§2 of that file). Add that a restyle onto a pair the table never measured now makes `lint.py` refuse the deck (`budget_unmeasured`), so a restyle cites a measured pair or expects a refusal |
| `vocab-review/SKILL.md` | §G4 routing | The four **card-text** classes — `definition_sentences`, `definition_floor`, `example_floor`, `shared_budget` — routed to `vocab-draft`; `budget_unmeasured` routed to `vocab-restyle`, because it is a `print.block` class whose remedy is a measured grid or type scale, not text; "a rule line at G4 on a sealed deck is a defect" |

**Lines 196–199 of `vocab-restyle/SKILL.md` need nothing.** They are about `capacity.json`'s rows —
"Once a deck moves off its band's row, the row no longer describes that deck … let the preview and
the fit report answer instead" — and that remains true: the rows still describe only what was
measured. The rule's own consequence, a restyle onto an unmeasured pair being refused, is stated in
the `:201` replacement where it belongs, not worked back into a neighbouring sentence for symmetry.

`REUSE.toml` needs **one** new block (`wordlists/**`); `examples/**` is already annotated
`CC-BY-SA-4.0`.

### 5.9 Trade-off log — every finding, and its resolution

| # | Sev | Finding (abridged) | Resolution |
|---|---|---|---|
| R-01 | P0 | Shape A does not deliver the guarantee the owner approved; the remedy was buried | **Answered: A** (`qitem-20270101033638-0f54922a84088905`, `definition-floor: "a"`). A **four-word minimum** on the definition — the mirror of the example's floor, and the smallest minimum that forbids a three-word definition — cost in §5.2. The 120-character **cap** first offered as the remedy is withdrawn and recorded: a maximum cannot forbid a short definition beside a long example |
| R-02 | P0 | The rule fires after the seal (§5.9 of the draft), so it cannot gate what the owner approves | **Reordered** (§5.5): `lint --allow-draft` by `vocab-draft` before sign-off, seal after, `lint --strict` at G4 must be silent. Fixed in every deck slice and in both skill edits |
| R-03 | P1 | The inventory misses three files and half of a fourth | **Inventory, twice completed** in §5.8 — seven skills and ten edits, plus the `capacity.json` key; the second pass found `vocab-restyle:201`, which the first grep missed because it says "no length budget" rather than "no length rule" |
| R-04 | P1 | "Four tokens under `disambiguate.tokenize`" vs the window's `len(text.split())` | **Whitespace words** — the window's own count; the floor is not a new rule. Cost stated (260, not 252). Pinned by a parity test on a fixed table |
| R-05 | P1 | `tests/test_lint.py:64–81` builds k-2 on `2x2/large`; the measured k-2 pair is `2x2/extra-large`, so `budget_unmeasured` fires on three silence assertions | **Move the fixture** to `2x2 / extra-large` and re-run the suite; the slice's proof quotes the run. The compatibility note names the pair, not a claim |
| R-06 | P1 | 20 of 25 legal pairs get no text gate; US2 and "the rule gates before print" are true on five pairs only | **`budget_unmeasured` is an error (exit 1)** naming the five measured pairs; A4 stays a warning because the number does apply there. US2 and the metric restated |
| R-07 | P1 | The cited log prices a different rule (`DEFINITION_FLOOR_WORDS = 4`) | **Regenerate the evidence** with the shipped constant set, name the command and the parameter beside the table; the archived log stays as the older run |
| R-08 | P1 | The cost is stated against a base where 74% of senses cannot be a card | **Three denominators** in §5.2, in the proof and in the owner question, each with its predicate in re-runnable terms — including the 127 senses that have an `[{}]` examples list and are not buildable; 27–46× the physical floor for the shipped rule, not the draft's 13–15× |
| R-09 | P1 | "Fits at every definition length" is false: the minimum is attained with an empty example | **Soundness wording** (§5.3) plus the effective definition ceiling in §5.2. The metric names it |
| R-10 | P1 | The standard remedy (a human edit) contradicts the licence reading used to refuse an agent draft | **Reading stated** (§5.6); the missing `definition_license` value is a carry-forward, not a schema change here |
| R-11 | P2 | `split.floors` units, `split.applied` on an untabled layout, and the `ruamel` consequence | **Fixed contract** (§5.4): floors in the rule's units, `applied: true` always, dependency note plus a named import-failure message |
| R-12 | P2 | The shape row still carries the retracted retraction | **Queue note** appended to `qitem-20261231235447` recording that the retraction was itself retracted. No lore verb |
| R-13 | P2 | ADR-0050's *purpose* clause is falsified, not merely its cap clause | **One PROPOSED lore decision** naming the purpose clause, offered by resolve, approved by the person only |
| R-14 | P2 | The word list's licence lineage is named but never read | **Licence read first** for Dolch/NGSL/NAWL/Octanove from their licence statements, recorded in `wordlists/README.md`; no share-alike text committed |
| R-15 | P2 | "at its band" is a no-op — the gloss is band-independent | **Restated** (§5.7): resolve and comply at the band's measured layout; the band-scoped part is the budget |
| R-16 | P2 | The sentence counter misses a terminator before a closing quote | **Named limitation**, pinned by a test; the regex is not tightened, which would refuse legitimate text |
| R-17 | P2 | Three cited lore nodes are stale; ADR-0051/0052 are not in `lore_refs`; nothing is CANON | **`lore_refs` gains ADR-0052**; the staleness is stated in §2 and in the lore decision. Nothing here is binding lore |

### 5.10 Blast radius and execution checklist

- `hyper_ledger.py impact` over the edited paths → `[deck_linter, duplex_renderer, skill_chain]`;
  the wordlist and examples are `unmapped` and join the new `starter_decks` node, created by slice 2.
- Order: owner answers → slice 1 (rule) → slice 2 (list + skills) → slices 3–8 in band order, one at
  a time → `/hyper-audit` per slice.
- Every slice records its `hacf_touches` and pastes its `hacf_oracle` run before audit.
- **Slice 9 exists because a closed slice cannot be amended.** Slice 02's audited requirement 11 wrote
  the batch sign-off paragraph, and the sentence it shipped (`vocab-draft/SKILL.md:48–53`,
  `a0222b3`) presents a sheet the renderer refuses on an unsealed deck. The correction belongs in a
  successor, not in the record of what was audited: slice 9 rewrites that one paragraph to the order
  in §5.7. It depends on slices 2 and 3 and its subject is the skill paragraph, not a deck; the lead
  sequences it.
- **The inputs are archived.** `spec/archive/20261231_193405_release_0_6_0/` holds this mission's
  `Draft_PRD.md` and `RedTeam_Report_v0.6.0.md`; the `hacf_source` pointer above still names the
  pre-archive path. Build from this SPEC, not from the draft.

### 5.11 Test plan

`tests/test_lint.py`: a three-sentence definition fails; two pass; a trailing full stop passes; the
abbreviation and closing-quote cases pin the named limits; a **three-word** definition fails
`definition_min_words` and a four-word one passes, with `"A language."` pinned as passing
`definition_floor` and failing `definition_min_words`; a
whitespace-only definition fails `definition_floor`; a three-word example fails and a four-word one
passes; the **tokenizer-parity table** proves the floor's count equals the 4–18 window's count on
hyphen, apostrophe and punctuation cases; a pair at `B` passes and one character over fails naming
the band's maximum; the same pair under another layout is judged by that layout's number; a
**custom band on a measured pair** gets the number; a deck on an unmeasured pair fails exactly one
`budget_unmeasured` error and nothing else; an A4 deck gets `budget_page_unmeasured` as a warning;
the **fixture deck** on `2x2 / extra-large` lints clean.

`tests/test_render_duplex.py`: a card over the maximum makes `pass` false with the rule named;
`render.split_rule is lint.split_rule`; `split.floors` and `split.budget_chars` carry the rule's
units; case 16 (the split rule, gated in v0.4.0) is written; the never-truncate assertion at `:430`
stays green; an unimportable rule module yields a named message.

Proof runs (not unit tests): the densified curves and the refusal table reproduced on all three
denominators with §5.1's own sentence counter; a **one-card re-seal of a 48-card deck** built for
the purpose; one rendered deck per band with `fit_report.json` `pass: true`.

### 5.12 Owed paperwork and carry-forwards

- **`split.floors` does not disclose the owner's four-word definition minimum.** Slice 1 pins the
  report to `{"definition_chars": 1, "example_words": 4}`, so a reader of `fit_report.json` sees a
  one-character definition floor while the rule enforces four words — a contract gap the audit
  found and this mission does **not** fix. It is owed to a later slice: either the key set grows a
  `definition_words` entry beside `example_words`, or `split.floors` is replaced by the rule's own
  constant names. Named here so a reader of a report is not misled in the meantime.
- **The seal does not enforce the rule.** The audit measured `approval_hash.py --write` on a deck of
  four cards with two-word definitions and it **sealed all four, exit 0** — so the R-02 ordering is
  a discipline of the chain, not a property of the seal at the code level. This is the debt already
  carried by `qitem-20270101014346-49c08c983d3a8c94` (the seal does not validate before sealing);
  the measurement is now on that row. **Not fixed in this mission** — it is v1.0.0's line.
- **`definition_license` has no value that records a human-authored definition** (R-10). §5.6 states
  the reading this version adopts; the schema gap is carried forward in a `qitem` opened by slice 1,
  not closed here.

## 6. Negative Constraints

- **DO NOT** truncate, shorten, elide or silently drop a card's definition or example in any code
  path. A card that does not fit is refused.
- **DO NOT** change `print.type_scale`, the theme, the grid or the page size in response to a rule
  failure. The type is not the lever; the text is.
- **DO NOT** add a per-field character cap to `deck.schema.json`, or to the renderer and linter. The
  definition carries a **four-word minimum**, the owner's choice; a definition maximum is not the
  R-01 remedy and must not be built in its place.
- **DO NOT** derive the constants from `capacity.json` at run time, or present the measured curve as
  the rule.
- **DO NOT** present `budget_unmeasured` as a pass, or let a deck with no measured number print
  under a claim that the rule gated it.
- **DO NOT** run `lint.py --strict` anywhere but G4, or seal a card the rule refuses.
- **DO NOT** duplicate the constants: one table, in `lint.py`, imported by the renderer; the test
  asserts object identity.
- **DO NOT** let the renderer's `split` report state a floor in a unit the rule does not use.
- **DO NOT** change the deck schema version, add a text category, or let an agent author a
  definition in this version.
- **DO NOT** copy a third-party word list into the repository, or assert a licence that was not
  read; if a list's licence cannot be established, it is not used.
- **DO NOT** edit `missions/release-0.4.0/` or `missions/release-0.5.0/`, or any tagged release.
- **DO NOT** ask the owner what the number should be. The rule defines it and asks for approval of a
  shape whose cost is printed — which is what the R-01 question does.

## 7. Risks & Mitigation

| Risk | Mitigation |
|---|---|
| Shape A admits the pair the owner was told it prevents | The R-01 question is open and blocks the constants; both answers are implementable in slice 1 |
| 20 of 25 layouts cannot be linted at all | Deliberate (R-06): the error names the five measured pairs; the alternative is a rule that silently does not apply |
| The filler-based guarantee does not hold for unusual word shapes | Stated as a soundness bound (§5.3); the fit gate is unchanged and absolute; one real deck per band is rendered |
| The two-sentence counter refuses a legitimate gloss with abbreviations | The counting rule is specified, tested and pinned; both named limits are in the test suite |
| A starter word refuses at fetch, shrinking a deck | The list is locked only when all 196 resolve and comply; a refusal replaces the word, never silently; a short band is the lead's decision |
| The word list's provenance is contested | Project-authored selections; each named reference's licence read and recorded before use; no third-party text copied |
| A constant changes after approval and re-gates sealed decks | The rule now runs before the seal, so the defect surfaces at G4 with a named remedy (`--write --re-approve`); a re-measurement is a new version and a new approval |
| The renderer→linter import couples two modules | The pattern is the existing one; object identity is tested; the dependency and its failure message are recorded |
| Starter-deck batch approval weakens G3 | Scoped to starter decks, one added paragraph, the same validate and lint gates, and the proof quotes the owner's approval of a batch whose previews and provenance sit beside it |

## 8. Success Metrics

| Metric | Target |
|---|---|
| The rule ships with the owner's shape | Both answers are on their queue rows (`definition-floor: "a"`, `seed-lists: "a"`); `lint.py` carries the six measured maxima and the four-word definition minimum |
| The rule gates before print | A 3-sentence definition, a whitespace-only definition, a 3-word example, an over-`B` pair and an unmeasured layout each exit 1 from `lint.py` naming the rule |
| The rule gates before the seal | The deck slices' order is `lint --allow-draft` → sign-off → `validate` → seal → `lint --strict` silent; `vocab-draft`'s constraint amended |
| The renderer's split term can fail | A violating deck makes `fit_report.json` `pass: false`, with a test; `split.floors` is in the rule's units |
| No admitted card overflows on Letter | One rendered deck per band, `fit_report.json` `pass: true`, no card above its band's maximum |
| The maximum's cost is visible | The §5.2 table reproduced by the proof on all three denominators, from a named command and constant set |
| Six decks exist and are clean | 20/24/32/32/40/48 = 196 cards; `validate.py` exit 0 and `lint.py` exit 0 on each; every card sealed |
| The word list is committed and clean | 196 words in six bands; README states method, licence reads and dedupe; REUSE annotation present |
| Compatibility is honest | No schema change; the fixture's pair moved and the suite green; the five new error classes and the re-seal path documented and tested |
| The inventory is complete | A grep for "unassigned"/"no length rule" over `plugins/vocabcard/skills/*/SKILL.md` returns no sentence that the rule contradicts |

## Slices

<!-- BEGIN HACF GENERATED: slices -->
| id | slice | intent |
|---|---|---|
| OPR.0.6.0.1 | slices/01-text-budget-rule | Put the text-budget rule in lint.py — the four tests, the per-band constants keyed by (grid, type_scale) and the counting rules — make the renderer's split term fail from the same function object, and record the densified capacity evidence and the evidence run. |
| OPR.0.6.0.2 | slices/02-starter-deck-inputs | Author the six-band 196-word starter list the handoff cites but which does not exist, with every named reference's licence read and recorded before use, and close the seven skill files that still tell a human no length rule exists — including the order that puts the rule before the seal. |
| OPR.0.6.0.3 | slices/03-deck-k-2 | Build the k-2 starter deck: 20 words on a 2x2 grid at extra-large, 4 cards a page over 5 weeks, each card fetched and ranked, the deck shown for one batch sign-off, sealed, and silent under the text-budget rule. |
| OPR.0.6.0.4 | slices/04-deck-3-5 | Build the 3-5 starter deck: 24 words on a 2x3 grid at large, 6 cards a page over 4 weeks, each card fetched and ranked, the deck shown for one batch sign-off, sealed, and silent under the text-budget rule. |
| OPR.0.6.0.5 | slices/05-deck-6-8 | Build the 6-8 starter deck: 32 words on a 2x4 grid at standard, 8 cards a page over 4 weeks, each card fetched and ranked, the deck shown for one batch sign-off, sealed, and silent under the text-budget rule. |
| OPR.0.6.0.6 | slices/06-deck-9-12 | Build the 9-12 starter deck: 32 words on a 2x4 grid at standard, 8 cards a page over 4 weeks, each card fetched and ranked, the deck shown for one batch sign-off, sealed, and silent under the text-budget rule. |
| OPR.0.6.0.7 | slices/07-deck-college | Build the college starter deck: 40 words on a 2x5 grid at compact-medium, 10 cards a page over 4 weeks, each card fetched and ranked, the deck shown for one batch sign-off, sealed, and silent under the text-budget rule. |
| OPR.0.6.0.8 | slices/08-deck-gre | Build the gre starter deck: 48 words on a 2x6 grid at compact, 12 cards a page over 4 weeks, each card fetched and ranked, the deck shown for one batch sign-off, sealed, and silent under the text-budget rule. |
| OPR.0.6.0.9 | slices/09-batch-sign-off-order | Rewrite vocab-draft's starter-deck batch sign-off paragraph to the order the chain has: previews and reachable provenance before the sign-off, the sheet and its fit_report.json after the seal. |
<!-- END HACF GENERATED: slices -->

## Status

- compiled
