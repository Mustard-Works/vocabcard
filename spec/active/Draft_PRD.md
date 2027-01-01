---
intent: "v0.6.0 gives VocabCard its six starter grade-band decks and the text-budget rule that keeps their card text concise and printable: one shared per-band maximum in characters, a floor under each field, and the two-sentence definition maximum, all gated in lint.py."
hacf_schema: 1
hacf_type: SuperPRD
hacf_status: draft
lore_refs: [ADR-0011, ADR-0013, ADR-0035, ADR-0039, ADR-0041, ADR-0050, ADR-0051, STORY-0011]
---

# SuperPRD: v0.6.0 — the starter decks and the text-budget rule

## Intent

Give VocabCard its six starter grade-band decks and the text-budget rule that keeps their card
text concise and printable: one shared per-band maximum in characters, a floor under each field,
and the two-sentence definition maximum, all gated in `lint.py`.

## 1. Introduction & Goals

**Two things are owed, and they are one version because the second decides how the first is
written.**

**The problem the rule answers.** A k-2 mockup printed a `friend` definition of **513 characters /
95 words** at 20pt in a 4.25 × 5.28in cell; it ran into the colophon and was cut off mid-word
("…or in the ordi-"). The product already measures overflow (`render_duplex.py`'s fit gate) and
refuses it, but it has **no rule about how long a card's text may be**. The only remedies at print
time are a smaller font or a refusal, and the owner has said plainly which way they lean: shorten
the text, do not shrink the type. The same mockup shows the target: `river` — **19 words / 96
characters** — read comfortably in three lines.

**The problem the decks answer.** The handoff promises six starter decks, 196 words, "linting
clean". None exists. The wordlist file the handoff names as their source,
`plugins/vocabcard/skills/vocab-core/wordlists/vocabcard-example-decks.yaml`, **does not exist in
the repository at `db47e51`** — it is listed as "planned for v0.6.0" in `SPEC.md` §5.2 and as
already generated in `docs/handoff/VocabCard_Living_Master_Plan.md` (2026-12-30 entry), but `git
log --all -- '*vocabcard-example-decks.yaml'` is empty and no copy exists on this host. The six
decks therefore need their word list authored and committed as part of this version, not merely
read.

**The solution.** Three tests, in one place, in `lint.py`:

1. a **two-sentence maximum** on the definition (the owner's stated direction);
2. a **floor under each field** — the example carries the settled four-token floor, and neither
   field may be empty — so no card can lose a field;
3. one **shared maximum per band, in characters including spaces**, on `definition +
   example_sentence` together, derived from the measured six-band capacity table. A short
   definition may hand spare room to the example and the reverse. A fixed split and separate caps
   are **not** built.

It is a **text** rule, enforced before print; the fit gate stays the only physical gate. On
failure it routes to a shorter gloss of the same sense, a human edit, or a different word — never
to smaller type, never to silent truncation.

**Order.** The rule comes first and the decks after it. A deck approved before the rule would have
its text judged by a rule that did not exist when it was approved: any card that failed would need
a text edit and a re-seal, so the rule would arrive as rework on content already signed off. Rule,
then word list, then decks.

**Deliberate absence.** v0.6.0 adds no schema field (the deck schema stays v0.1.0), no new text
category, no agent-authored definition, no automatic truncation and no type scaling. It does not
touch the closed missions `release-0.4.0` or `release-0.5.0`.

## 2. Confidence Mandate

**Score: 8 of 10.** The measurement is done and reproducible: the six-band capacity table exists,
this pass densified its five sampled curves to every integer definition length in the same pinned
browser (`build 1223 · Google Chrome for Testing 148.0.7778.96`), and the proposed maxima are the
exact minima of the paired curves, priced against all 73,204 senses of the real index read-only.
The 8, not 10, is deliberate and has three named reasons:

- **The number is proposed, not approved.** The owner's direction is that *we* define the maximum.
  This draft defines it and puts it up for approval with what it refuses (§5.4); until the owner
  answers, the constants are a recommendation.
- **The word list does not exist.** The 196 words are a product judgement (which words belong in
  which band) that the handoff asserts but nothing in the repository contains. The draft plans the
  list's authoring and its licence position (§5.7); the selection itself is a build decision.
- **The definition floor is a judgement with a cost either way.** A word floor above one refuses
  legitimate concise definitions (`"A language."`, `"page"`, `"A weapon."`) — 159 senses at two
  words, 817 at four — so the draft sets the floor at non-empty and says what that does and does not
  prevent (§5.3). The illustrative pair in the shape-A question the owner approved — "a three-word
  definition beside a 200-character example" — is therefore admitted where the cell carries it; the
  draft states that plainly rather than claiming a rule it does not enforce.

**Facts that constrain the build and are recorded rather than assumed:**

- **The capacity table measures Letter, colour theme, and a filler passage.** `data/capacity.json`
  is `page_size: letter`, `theme: color`; the probes are a fixed English filler per field. The
  measured curve is the evidence; a card whose words wrap differently (long words, hyphenation)
  can differ from the filler at the same character count, so **the budget's guarantee is stated
  for text whose wrapping behaves like the measured filler, and the fit gate remains the only
  absolute physical gate.**
- **The index is 73,204 senses over 53,891 word forms**, 18,792 with a usable example and 54,412
  without; 37,687 pass the ranker's own definition-validity test (`disambiguate.validity_reason`).
  Every refusal figure in this draft is stated against whichever denominator it used.
- **The seal covers ten text-and-provenance fields** and re-seals only cards whose text changed
  (`approval_hash.py` writes only `null` and `MISMATCH` rows); a rule failure on one card cannot
  invalidate another card's seal.
- **`render_duplex.py`'s split term cannot fail today**: line 864 hardcodes `split_violations: []`
  and line 890 gates `passed` on `all(not entry["split_violations"] …)`. Debt row
  `qitem-20270101030301-c85129c4f066fc97` carries it; this version closes it.

## 3. Scope

### In scope — v0.6.0 only

| Path | Change |
|---|---|
| `plugins/vocabcard/skills/vocab-core/scripts/lint.py` | The three tests, the per-band constant table keyed by `(print.grid, print.type_scale)`, and the documented sentence/token/character counting |
| `plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py` | The `split` block applies the one rule implementation; `split_violations` is populated; the pass-gate term becomes able to fail |
| `plugins/vocabcard/skills/vocab-core/data/capacity.json` | The five sampled curves densified to every integer definition length, each row carrying its exact minimum paired total as evidence |
| `tests/test_lint.py`, `tests/test_render_duplex.py` | New cases for the rule, the counting limits, the compatibility set and the pass-gate term |
| `plugins/vocabcard/skills/vocab-core/wordlists/vocabcard-example-decks.yaml` | The 196-word, six-band starter list, project-authored, with a provenance header |
| `plugins/vocabcard/skills/vocab-core/wordlists/README.md` | What the list is, how it was chosen, the licence position, the cross-band dedupe |
| `plugins/vocabcard/skills/vocab-core/examples/<band>/deck.yaml` (six) | The six starter decks |
| `plugins/vocabcard/skills/vocab-core/examples/<band>/README.md` (six) | Per-deck source notes and remaining warnings |
| `plugins/vocabcard/skills/vocab-draft/SKILL.md` | One addition: the per-deck sign-off variant used for starter content (§5.7) |
| `plugins/vocabcard/skills/vocab-core/SKILL.md` | §7's "the definition length is open and the text budget is unassigned" is closed by citation to the rule |
| `plugins/vocabcard/skills/vocab-review/SKILL.md` | The rule's failures join the card-text class routed to `vocab-draft` |

### Out of scope

- **Any schema change.** The deck schema stays `0.1.0`. A per-band budget cannot be expressed in
  JSON Schema; it is a linter rule, and adding a numeric cap to the schema would misstate it.
- **An agent-authored definition.** The chain's three text categories are exhaustive (v0.5.0
  §5.6); adding a fourth needs a provenance source and a licence rule of its own.
- **Automatic truncation, type scaling, or dropping an example.** All three are refusals in this
  version.
- **A4 capacity rows.** The table is Letter-only; A4 is covered by the same editorial number plus a
  warning and the fit gate (§5.4). Measuring A4 is a follow-up, not this version.
- **A fixed split or separate caps as the shape.** Rejected by the owner when shape A was chosen;
  the separate definition maximum appears only as an option in the approval question (§5.4), not as
  the built shape.
- **v1.0.0 items**: CI, `README.md`, `CHANGELOG.md`, release tag, physical print verification.
- **Any edit to `missions/release-0.4.0/` or `missions/release-0.5.0/`**, both closed and tagged.

## 4. User Stories (Atomic)

| ID | User story | Acceptance criteria | Priority |
|---|---|---|---|
| US1 | As the owner, I want the maximum to be a number *we* derived from the measurement, so I can approve a cost I can see. | The draft proposes one maximum per measured layout, each the exact minimum of its paired curve; each is printed with the number of senses it refuses alone and as part of the whole rule; the proposal is one lettered question with a recommendation, a confidence and a one-line why. | P0 |
| US2 | As a deck author, I want an over-long card refused before anything is printed. | `lint.py` exits 1, naming the card, the field and the rule (`definition_sentences`, `example_floor`, or `shared_budget`); the same deck never reaches the renderer through the chain. | P0 |
| US3 | As a teacher, I want a short definition to be allowed and a collapsed field to be refused. | A two-word definition ("A language.") passes the definition floor; a card with an empty example fails `example_floor`; a definition of any length may pass where it and its example are within the band maximum. | P0 |
| US4 | As a user, I want a failure to shorten the text rather than the type or the sentence. | The refusal routes to a shorter gloss of the same sense, a human edit, or a different word, and the proof quotes a run of each; no code path changes `type_scale`, truncates a string, or empties a field. | P0 |
| US5 | As a maintainer, I want the renderer's split check to be able to fail. | `render_duplex.py` fills `split_violations` from the one rule function, sets `split.applied: true`, and a test proves a deck with a split violation fails the pass gate; the constants exist in exactly one place. | P0 |
| US6 | As an existing deck author, I want to know exactly what the new rule changes. | The compatibility note names the three new error classes, states that no committed deck exists, that the project's own test fixtures pass, and that a previously approved deck is re-sealable per changed card only. | P1 |
| US7 | As a self-study learner, I want six starter decks I can print immediately. | Six `examples/<band>/deck.yaml` files with 20/24/32/32/40/48 cards on the handoff's grids and weeks, each `validate.py` exit 0 and `lint.py` exit 0, each card carrying complete provenance and a non-null `approval_hash`. | P0 |
| US8 | As a maintainer, I want the starter words to be a committed, licence-clean list. | `wordlists/vocabcard-example-decks.yaml` holds exactly 196 words in six named bands; `wordlists/README.md` states the selection method and the licence position; no third-party list text is copied; every word's selected gloss satisfies the rule. | P0 |
| US9 | As the owner, I want to approve each starter deck as a deck, not 196 cards one at a time. | The per-deck sign-off variant is written into `vocab-draft` once; each deck's proof quotes the owner's approval of that deck and the `approval_hash.py --write` record that followed a `validate.py` exit 0. | P1 |
| US10 | As a reviewer, I want the rule's failure routed by evidence, not history. | `vocab-review` classifies a `definition_sentences`, `example_floor` or `shared_budget` line as card text and names `vocab-draft` as the owner; the routing table is in the skill and quoted in the proof. | P1 |

## 5. Technical Specifications

### 5.1 Starting point (measured)

- **Base:** `db47e51` (the v0.5.0 release commit) on `feature/v0.5.0`. Tags exist through `v0.5.0`.
- **Ledger:** 15 nodes. `hyper_ledger.py impact --files <lint.py, render_duplex.py, capacity.json,
  tests/test_lint.py, tests/test_render_duplex.py, the wordlist, an example deck>` returns
  `blast_radius: [deck_linter, duplex_renderer, skill_chain]` and `unmapped: [the wordlist, the
  example deck]`. The wordlists and examples are a **new node, `starter_decks`**, covering
  `plugins/vocabcard/skills/vocab-core/wordlists/**` and
  `plugins/vocabcard/skills/vocab-core/examples/**`.
- **The scripts as built:** `lint.py <deck> [--allow-draft] [--strict]` → 0 clean / 1 errors / 3
  warnings under `--strict` / 2 usage. `render_duplex.py <deck> --out DIR …` → 0 printed / 1 five
  causes / 2 usage. `approval_hash.py <deck> [--write] [--re-approve]` → 0 / 1 / 2.
- **The capacity table:** six band rows, five distinct `(grid, type_scale)` layout pairs
  (`2x4/standard` serves 6-8 and 9-12), Letter, colour theme, `k-2` full and five sampled.
- **No committed deck exists.** `tests/fixtures/` holds only `.gitkeep`; the test decks are inline
  and their text is short (`"A short meaning."` / `"A short example sentence."`), so the new rule
  does not move any existing test.

### 5.2 The owner's direction — quoted, and what it settles

> **Source — the owner's stated direction, quoted, not a settled decision.** TJ, in the operator
> terminal, session `3ebdde36`, **2026-12-31 15:47 PST / 2026-12-31T23:47:30.379Z**, verbatim:
>
> > "The definition of friend is much too long for the back of the card. You can see it's taking
> > up everything. We either need a concise definition or a smaller font. I lean towards a concise
> > definition of maximum two sentences and we should define the maximum number of words or
> > characters, including spaces"
>
> The three constraints drawn from that — a two-sentence maximum, a maximum word and character
> count including spaces, and concise-beats-smaller-font on overflow — are the owner's. On
> 2026-01-01 a retraction was issued against them in error, based on grepping the repository
> rather than reading the operator's session transcript, and that retraction was itself retracted.
> Both directions are recorded because the requirement has twice come close to being deleted.
>
> It is recorded as a **lean**: built to because it is what the owner wants and is sensible on its
> own merits, but not cited as a decision TJ made. If a later question needs it firmed up, that is
> a one-line ask, not a re-litigation.

**What that settles, and what it does not.**

- **Two sentences maximum per definition** — built (§5.3).
- **We define the maximum words or characters including spaces** — this draft defines it from the
  measured table and puts the number to the owner for approval (§5.4). The owner is not asked what
  the number is.
- **Concise definition outranks a smaller font** — the rule's route is to shorten the text; no code
  path in this version changes `type_scale` on overflow.
- **Not settled by these words:** the definition floor, which the owner's chosen shape A requires
  ("a floor under each field") but does not size; and whether the maximum is one shared number per
  band or one number for the whole product. This draft decides both and states the cost (§5.3,
  §5.4).

**Two tested rules, cited as tests, not as preferences:**

- the example's **4–18-token window** — `disambiguate.py` `EXAMPLE_TOKENS = (4, 18)`, asserted in
  `tests/test_disambiguate.py` case 11; its lower bound is the example floor;
- **never truncate silently** — asserted at `tests/test_render_duplex.py:430`.

### 5.3 The rule: three tests, one shape

The rule is shape **A** as the owner chose it: **one shared text budget per band with a floor
under each field.** It does **not** divide the budget by a fixed ratio and does **not** cap the
fields independently.

**Test 1 — the definition carries at most two sentences.** Deterministic counting, specified here
because a rule in prose is not a gate: split the definition on runs of `.`, `!`, `?` and `…` that
are followed by whitespace or the end of the text; every non-empty segment is one sentence; text
with no terminator is one sentence; a trailing terminator does not create an empty sentence. The
count is Unicode code points, the same as the measurement. **Named limitation:** an abbreviation
followed by whitespace ("e.g. a tool") is counted as a sentence boundary, so a legitimate
two-sentence gloss carrying two such abbreviations would be refused; the linter's test cases pin
the behaviour, and the route is a human edit. Measured: **218 of 73,204** senses exceed two
sentences (202 of the 37,687 valid ones) — 99.70% comply, reproducing the operator's independent
99.7%.

**Test 2 — a floor under each field.** The example carries at least **four tokens** under the
settled tokenizer (`disambiguate.tokenize`), the lower bound of the 4–18 window; a card whose
example is empty or shorter fails `example_floor`, and a card with no example at all is not printed
(the chain refuses to seal a placeholder, ADR-0052). The definition's floor is **non-empty** — the
schema's own one-character minimum — because every larger floor refuses real, concise definitions:
measured, a two-word floor refuses **159** senses the ranker considers valid (`"Happen."`,
`"page"`, `"Lucky."` — every one of them a one-word definition), and a four-word floor refuses
**817**, including `"A language."` and `"A weapon."`. A word floor that refuses "A language." works
against the concision the owner asked for, so the draft does not set one.

**What that means for the illustrative pair in the shape-A question.** "A three-word definition
beside a 200-character example" — the owner approved option A, whose text names this pair — is
**refused where the cell cannot carry it** (any pair above the band maximum) and **admitted where it
can** (most bands at most definition lengths). No deterministic length rule can tell "A language."
from "the thing that"; the shared maximum bounds the pair, the two-sentence rule bounds the top, and
the draft says this plainly instead of claiming a floor it does not enforce. A separate definition
maximum is offered as option B in §5.4 for the owner who wants the illustration enforced directly.

**Test 3 — the shared maximum.** For a card, `len(definition) + len(example_sentence) ≤ B`, where
`len` counts every character including spaces, and `B` is keyed by the deck's `(print.grid,
print.type_scale)` — the physical pair the table measured — not by `grade_band` alone. A short
definition may spend less and let the example spend more; the total is the only test.

### 5.4 The maximum: the number, its derivation, and what it refuses

**Derivation.** The paired curve measures, at each definition length `d`, the longest example
`ex(d)` that fits beside it. The largest total the cell carries at `d` is `d + ex(d)`, and the
band's **exact minimum** `min over d of (d + ex(d))` is the largest shared maximum that still
guarantees a pair within it fits at **every** definition length. The committed table sampled five
curves at 11 points, so its proof reported a *bracket* for those bands; this pass measured every
integer definition length from 12 to each band's isolated maximum in the same probe, renderer and
browser, and the exact minima are:

| band | layout | committed sample floor (bracket) | **exact minimum** | at `d` |
|---|---|---|---|---|
| k-2 | 2x2 `extra-large` | 369 (full curve) | **369** | 369 |
| 3-5 | 2x3 `large` | 220 | **281** | 281 |
| 6-8 | 2x4 `standard` | 277 | **309** | 309 |
| 9-12 | 2x4 `standard` | 277 | **309** | 309 |
| college | 2x5 `compact-medium` | 220 | **293** | 293 |
| gre | 2x6 `compact` | 220 | **278** | 278 |

The exact minimum is, in each of the five, the definition length at which the example stops
fitting: above it `ex = 0` and the total is `d`, which rises, so the curve's lowest total is that
`d`. The bracket was sound but coarse; at 3-5 it was **61 characters below** the true floor, and
using it would have refused cards the sheet prints.

**The proposed maximum, and what it refuses.** Read-only over all **73,204** senses (definition =
first gloss, example = first non-empty example text); "alone" is the `shared_budget` test by
itself, "whole rule" is the union with the two-sentence maximum and the example floor; "valid" is
the 37,687 senses that pass the ranker's definition-validity test.

| band | **proposed maximum (chars, spaces included)** | refused by the maximum alone | refused by the whole rule (of 73,204) | refused by the whole rule (of 37,687 valid) |
|---|---|---|---|---|
| k-2 | **369** | 17 | 476 (0.65%) | 452 (1.20%) |
| 3-5 | **281** | 117 | 543 (0.74%) | 511 (1.36%) |
| 6-8 | **309** | 62 | 504 (0.69%) | 476 (1.26%) |
| 9-12 | **309** | 62 | 504 (0.69%) | 476 (1.26%) |
| college | **293** | 90 | 521 (0.71%) | 493 (1.31%) |
| gre | **278** | 131 | 552 (0.75%) | 519 (1.38%) |

**The whole-rule components, band-independent:** the two-sentence maximum **218**; the example
floor **252** of the 18,792 senses that carry an example. The union is smaller than the sum because
a card can break more than one test.

**What cannot fit at all.** v0.4.0's consequence run measured, per band, how many senses overflow
the cell at full budget with no text rule: **34 / 39 / 39 / 39 / 36 / 41** (0.05–0.06%). The rule's
cost is therefore roughly **13–15×** the physical floor — not the 28× the rejected 240-character
candidate cost — and the maximum itself accounts for only 17–131 refusals; the rest is the
two-sentence maximum and the example floor the owner asked for.

**The guarantee, stated with its limit.** On Letter, where the table was measured, a pair within
the band maximum fits at every definition length **for text whose wrapping behaves like the
measured filler**. A card of unusually long words can wrap differently at the same character
count; the fit gate remains the only absolute physical gate. `data/capacity.json` is evidence and
carries no rule; the constants are a stated choice in `lint.py`, cited beside the curve.

**Page size and untabled layouts.** The maximum is an editorial number and is enforced on a deck on
either page size. Because the table is Letter-only, an A4 deck is also given a
`budget_page_unmeasured` **warning** (exit 0, or 3 under `--strict`): the number applies, but the
per-band *guarantee* was measured on Letter, so the fit gate governs the A4 page. A deck whose
`(grid, type_scale)` is not one of the five measured pairs is not given a number at all; it gets
`budget_unmeasured` as a **warning**. The six starter decks and every band default use a measured
pair, so neither warning fires on them.

**The approval question — one lettered ask, via the lead.**

- **A (recommended, confidence high):** approve the six maxima above. They are the exact measured
  minima, so the rule and the sheet do not disagree; the whole rule refuses 0.65–0.75% of the
  index, roughly 13–15× the 0.05% that cannot fit, and the maximum alone refuses 17–131.
- **B (stricter):** add a separate **definition-only** maximum — the operator's earlier 120
  characters / 20 words — on top of A. This enforces the shape-A question's illustrative pair
  ("a three-word definition beside a 200-character example") directly, and is the only option that
  bounds the definition whatever its example; it refuses a further **1,964** senses at 120
  characters (1,852 valid) or **2,744** at 20 words (2,623 valid) before any overlap with the other
  tests. It is a per-field cap, which shape A did not choose, so it is offered only as a deliberate
  addition.
- **C (simpler, tighter):** one shared maximum of **220** characters at every band. One number for
  the whole product; the whole rule then refuses **893** senses (515 of them by the maximum alone),
  over-refusing the roomy k-2 cell by design.

The question and these figures go to the owner through `orch-lead` (mobile: one lettered question,
recommended first, with the confidence and the one-line why). The answer is recorded on the queue
row and compiled into the mission; **no constant is written into `lint.py` until it is answered.**

### 5.5 Where the rule lives, and what happens to the renderer's dead check

**`lint.py` is the only deterministic home**, as the queue row requires: a rule in skill prose is
not a gate. It gains:

- the three tests, run per card, as **errors** (exit 1), with the existing `<json-path>: <message>`
  shape and a rule name in the message (`definition_sentences`, `example_floor`, `shared_budget`);
- the constant table keyed by `(grid, type_scale)`, in one place, exported for the renderer;
- the documented counting rules (sentence split, `len` including spaces, the settled tokenizer) in
  the module docstring and its rule table;
- no change to the provenance, licence, seal, ordering or page-fill rules already there.

**`render_duplex.py`'s split term becomes real.** The rule function and the constants live in
`lint.py`; the renderer imports `lint.py` by path (the pattern it already uses for `validate.py`)
and fills each card's `split_violations` from the same function object, sets `split.applied: true`
and records `split.floors`/`split.budget_chars`. The pass-gate term at line 890 then means what it
says and can fail. Debt row `qitem-20270101030301-c85129c4f066fc97` is closed with a test that a
deck carrying a split violation fails the pass gate. There is **one** implementation; a duplicated
constant in the renderer is a test failure. The named alternative — deleting the term — is rejected
because the report would then carry a `split` block that no check produced.

**Compatibility note.** The change makes `lint.py` stricter. There is no committed deck to break;
the project's inline test decks pass (their text is short); the three new error classes are the only
new ways for a deck to fail. The deck schema is **not** changed, so a deck that validates today
still validates; what changes is that an over-long deck now fails lint rather than reaching the
renderer. A deck already sealed with over-long text is not auto-edited: lint refuses it, and the
route is `vocab-draft` for that card, with `--write --re-approve` re-stamping only the cards whose
text changed.

### 5.6 On failure: shorten the text, never the type, never silently

A card that fails the rule is **refused, not adjusted**. The routes, in order, all of which change
text rather than type:

1. **Another gloss of the same sense.** `fetch_word.py`'s document carries the sense's full
   `glosses` list; `definition.text` is `glosses[0]`. A shorter gloss of the *same sense* is
   transcription, keeps the same source, URL and licence, and needs only the seal re-made. This is
   rare (92 senses carry two glosses) but it is the cleanest route.
2. **The human's own edit**, taken verbatim by `vocab-draft` after the new text is shown — the
   chain's existing edit path.
3. **A different word**, chosen at list-authoring time for starter decks, or by the user for a
   personal deck.

**Not built, and named:** an **agent-drafted definition**. The chain writes text in exactly three
categories (v0.5.0 §5.6); a drafted definition would need a definition-side source and licence rule
(`lint.py` requires `definition_license: CC-BY-SA-4.0`, which an agent's sentence is not) — its own
version, not this one. **Never built:** truncation, type scaling, silent example removal.

**The seal interaction.** A text edit invalidates that card's hash and no other. `approval_hash.py
--write` stamps `null` and, with `--re-approve`, mismatched cards only; a deck of 48 cards with one
shortened definition re-stamps one card. The rule can therefore not create a re-approval loop over
unrelated cards, and the proof shows a one-card re-seal. The existing seal debt (the seal does not
validate; row `qitem-20270101014346-49c08c983d3a8c94`) stays owed and is not worsened: the rule is
the linter's, and the linter is what the chain runs before the seal.

### 5.7 The six starter decks — including the word list that does not exist

**The decks** (counts and grids fixed by `docs/handoff/v0.6.0.md`; each divides exactly by its
week, so no `page_fill` warning fires):

| deck | words | grid | `cards_per_page` | weeks | type scale |
|---|---|---|---|---|---|
| k-2 | 20 | 2x2 | 4 | 5 | extra-large |
| 3-5 | 24 | 2x3 | 6 | 4 | large |
| 6-8 | 32 | 2x4 | 8 | 4 | standard |
| 9-12 | 32 | 2x4 | 8 | 4 | standard |
| college | 40 | 2x5 | 10 | 4 | compact-medium |
| gre | 48 | 2x6 | 12 | 4 | compact |
| **total** | **196** | | | | |

**The word list is authored here.** The file the handoff names does not exist (§1). Slice 2 creates
`wordlists/vocabcard-example-decks.yaml` — six named bands, the counts above, one word per entry,
with a provenance header — and `wordlists/README.md` stating the selection method and the licence
position:

- the lists are **project-authored selections**, chosen for the band's register; the words are
  common English and the list carries no third-party list's text;
- the handoff's references (Dolch for the lower bands; NGSL/NAWL/Octanove "aligned" for the upper
  ones) inform the band's target register and are **not copied**; if any third-party list text is
  ever committed, its licence is **read first** and, if it cannot be established, the list stays the
  project's own;
- the list is `CC-BY-SA-4.0` with a REUSE annotation, matching the deck data it feeds
  (`examples/**` is already annotated so), and never MIT;
- **cross-band duplicates are deduplicated**: a word appears in exactly one band. The three the
  handoff names (`empirical`, `cogent`, `corroborate`) are assigned once, and the README records
  where.

**A word must resolve before the list is locked.** Each of the 196 must pass `fetch_word.py` +
`disambiguate.py` at its band (validity, content floor) *and* produce a card whose text satisfies
the rule. A word that fails is replaced at list-authoring time — never silently dropped — so the
lists are locked only when all 196 resolve to compliant cards.

**Approval of starter content.** The owner cannot reasonably sign 196 cards one at a time, and
`vocab-draft`'s weekly round is the wrong shape for eight weeks of pre-built content. Slice 2 adds
one paragraph to `vocab-draft`: for **starter decks only**, a deck is presented as one batch (every
card with its nine provenance fields, and the rendered sheet), signed off once, and sealed by the
same rule — `validate.py` must have run and exited 0, then `approval_hash.py --write`. The per-deck
proof quotes the owner's approval and the seal's stderr. Personal decks keep the weekly rounds
unchanged.

### 5.8 File inventory (exactly what v0.6.0 creates or edits)

| Path | New/Edit |
|---|---|
| `plugins/vocabcard/skills/vocab-core/scripts/lint.py` | Edit |
| `plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py` | Edit |
| `plugins/vocabcard/skills/vocab-core/data/capacity.json` | Edit (five curves densified; exact minima recorded as evidence) |
| `tests/test_lint.py` | Edit |
| `tests/test_render_duplex.py` | Edit |
| `plugins/vocabcard/skills/vocab-core/SKILL.md` | Edit (§7 seam closed) |
| `plugins/vocabcard/skills/vocab-review/SKILL.md` | Edit (routing) |
| `plugins/vocabcard/skills/vocab-draft/SKILL.md` | Edit (starter-deck batch sign-off) |
| `plugins/vocabcard/skills/vocab-core/wordlists/vocabcard-example-decks.yaml` | New |
| `plugins/vocabcard/skills/vocab-core/wordlists/README.md` | New |
| `plugins/vocabcard/skills/vocab-core/examples/{k-2,3-5,6-8,9-12,college,gre}/deck.yaml` | New ×6 |
| `plugins/vocabcard/skills/vocab-core/examples/{…}/README.md` | New ×6 |
| `REUSE.toml` | Edit (`wordlists/**` annotated CC-BY-SA-4.0) |
| `spec/compiled/architecture.yml` | Written by `hyper_ledger.py` only: node `starter_decks`; `deck_linter` and `duplex_renderer` marked | 

### 5.9 Order and slices

The rule blocks the list; the list blocks the decks.

1. **`01-text-budget-rule`** — the three tests in `lint.py`, the constants, the renderer's real
   split term, the densified capacity evidence, the tests and the compatibility note. **Depends on
   the owner's answer to the number question**; the slice records the approved constants.
2. **`02-starter-deck-inputs`** — the 196-word list + README + REUSE annotation, the `vocab-draft`
   batch-sign-off paragraph, the `vocab-core` §7 and `vocab-review` routing edits. **Depends on
   slice 1** (the list is validated against the rule).
3. **`03-deck-k-2`** — 20 words, 5 weeks, 2x2.
4. **`04-deck-3-5`** — 24 words, 4 weeks, 2x3.
5. **`05-deck-6-8`** — 32 words, 4 weeks, 2x4.
6. **`06-deck-9-12`** — 32 words, 4 weeks, 2x4.
7. **`07-deck-college`** — 40 words, 4 weeks, 2x5.
8. **`08-deck-gre`** — 48 words, 4 weeks, 2x6.

Each deck slice: fetch → disambiguate → draft (batch sign-off) → `validate.py` exit 0 → seal →
`lint.py` exit 0 → README → proof. One deck per slice keeps the ledger's single-writer rule and
gives each deck its own approval record.

### 5.10 Test plan

`tests/test_lint.py` (new cases):

- a three-sentence definition fails `definition_sentences`; a two-sentence one passes; a
  one-sentence one with a trailing full stop passes; the abbreviation case pins the named
  limitation;
- a two-word definition passes (the floor is non-empty); an empty definition is already a schema
  error; a three-token example fails `example_floor`; a four-token example passes;
- a pair at the band maximum passes, one character over fails `shared_budget` naming the band's
  maximum; the same pair under a different `(grid, type_scale)` is judged by that pair's number;
- a `custom` deck on a measured pair gets the number; on an untabled pair it gets the
  `budget_unmeasured` warning and no error; an A4 deck gets `budget_page_unmeasured`;
- the project's existing fixture deck still lints clean.

`tests/test_render_duplex.py` (new/edited cases):

- the split block applies and a card over the maximum makes `pass` false with the rule named;
- the constants are identical to `lint.py`'s (one implementation);
- case 16 (the split rule, gated in v0.4.0) is written now that the shape is answered;
- the never-truncate assertion at :430 stays green.

Proof runs (not unit tests): the densified curves, the refusal counts, and one rendered deck per
band with `fit_report.json` `pass: true`.

### 5.11 Blast radius and execution checklist

- `hyper_ledger.py impact --files <the edited paths>` → `[deck_linter, duplex_renderer,
  skill_chain]`; the wordlist and examples are `unmapped` and join the new `starter_decks` node
  (slice 2 creates it with `ensure-node`).
- Execution order: measure (done in this draft) → owner approves the number → slice 1 → slice 2 →
  slices 3–8 in band order → `/hyper-audit` per slice.
- Every slice records its `hacf_touches` and runs its `hacf_oracle` before audit.

### 5.12 Decisions carried in, and their reasons

| # | Decision | Reason |
|---|---|---|
| D1 | The maximum is the exact minimum of the paired curve, per measured layout | It is the largest number the table proves at every definition length; a higher number admits pairs the sheet cannot print, a lower one refuses text the sheet carries |
| D2 | The constants live in `lint.py`, keyed by `(grid, type_scale)` | One deterministic home; the physical pair is what the table measured; 6-8 and 9-12 share one row |
| D3 | The definition floor is non-empty; the example floor is four tokens | Every larger definition floor refuses real concise definitions; four tokens is the settled window's lower bound |
| D4 | The renderer's `split_violations` is populated from the same function; the term stays | A check that cannot fail is worse than no check; deleting it would let the report imply a rule it never applied |
| D5 | The rule is enforced on Letter and A4, with A4 warned | The number is editorial; the guarantee is Letter-only because that is what was measured; the fit gate stays physical |
| D6 | Failure routes to a shorter gloss, a human edit, or a different word; no agent-authored definition | Keeps the three text categories and the definition licence rule intact |
| D7 | The word list is authored, project-owned, and CC-BY-SA-4.0 | The cited file does not exist; no third-party list text is copied without a licence read |
| D8 | Rule → list → decks | A deck approved before the rule would be reworked and re-sealed after it |
| D9 | Starter decks are approved per deck, via one added paragraph in `vocab-draft` | 196 per-card sign-offs are not a gate a person can hold; the weekly rounds stay for personal decks |

### 5.13 Owed paperwork and carry-forwards

- The number question is a queue row to the owner through the lead; the mission records the answer.
- The seal's failure to validate (`qitem-20270101014346-49c08c983d3a8c94`) stays owed: v0.6.0 makes
  the linter stricter, not the seal.
- ADR-0050's "the fixed per-field cap is withheld" is **partly superseded** by the owner's stated
  direction: a maximum now exists, and it is the shared per-band one; a *separate* definition cap
  is only option B and is not built unless the owner chooses it. The resolve seat proposes the lore
  correction; no seat approves it.

## 6. Negative Constraints

- **DO NOT** truncate, shorten, elide or silently drop a card's definition or example in any code
  path. A card that does not fit is refused.
- **DO NOT** change `print.type_scale`, the theme, the grid or the page size in response to a rule
  failure. The type is not the lever; the text is.
- **DO NOT** add a per-field character cap to `deck.schema.json`, or a per-field maximum to the
  renderer and linter, for the built shape. The maximum is the shared per-band one; a separate
  definition maximum is option B and is built only if the owner chooses it.
- **DO NOT** derive the constants from `capacity.json` at run time, or present the measured curve
  as the rule. The curve is evidence; the constants are a stated choice cited beside it.
- **DO NOT** add `definition_capacity_chars` and `example_capacity_chars` into a budget; they
  measure one field with the other absent.
- **DO NOT** write the rule into skill prose as if prose were a gate; the gate is `lint.py`.
- **DO NOT** duplicate the constants: one table, in `lint.py`, imported by the renderer.
- **DO NOT** change the deck schema version, add a text category, or let an agent author a
  definition in this version.
- **DO NOT** copy a third-party word list into the repository, or assert a licence that was not
  read; if a list's licence cannot be established, it is not used.
- **DO NOT** edit `missions/release-0.4.0/` or `missions/release-0.5.0/`, or any tagged release.
- **DO NOT** ask the owner what the number should be. The draft defines it and asks for approval of
  a number with its cost attached.

## 7. Risks & Mitigation

| Risk | Mitigation |
|---|---|
| The filler-based guarantee does not hold for unusual word shapes | The draft states the limit; the fit gate is unchanged and remains the only absolute gate; the proof renders one real deck per band |
| The two-sentence counter refuses a legitimate gloss with abbreviations | The counting rule is specified, tested and pinned; the false-refusal case is named; the route is a human edit |
| A starter word refuses at fetch, shrinking a deck below its count | The list is locked only when all 196 resolve and comply; a refusal replaces the word at authoring time, never silently |
| The word list's provenance is contested | Project-authored selections, no third-party text copied, licence read first if that changes; README records the position |
| The constants change after approval (a re-measurement moves a floor) | The numbers proposed are exact minima of dense curves, not brackets; a future re-measurement is a new version and a new approval |
| The renderer→linter import couples two modules | The pattern already exists (`render_duplex.py` imports `validate.py`); one function object, one constant table, tested |
| Starter-deck batch approval weakens G3 | It is one added paragraph, scoped to starter decks, with the same validate gate and seal; personal decks keep weekly rounds; the proof quotes the owner's approval |
| The rule over-refuses at a band whose floor is unexpectedly low (gre 278) | The cost is printed per band in the approval question; the owner can approve A or tighten with B or C. A *looser* maximum is not offered, because any number above a band's exact minimum admits cards the sheet cannot print |

## 8. Success Metrics

| Metric | Target |
|---|---|
| The rule ships with an approved number | The owner's answer is on the queue row; `lint.py` carries the approved constants |
| The rule gates before print | A 3-sentence definition, a 3-token example and an over-maximum pair each exit 1 from `lint.py` naming the rule |
| The renderer's split term can fail | A split-violating deck makes `fit_report.json` `pass: false`, with a test |
| No admitted card overflows on Letter | One rendered deck per band, `fit_report.json` `pass: true`; no card above its band's maximum |
| The maximum's cost is visible | The refusal table in §5.4 is reproduced by the proof against all 73,204 senses |
| Six decks exist and are clean | 20/24/32/32/40/48 cards = 196; `validate.py` exit 0 and `lint.py` exit 0 on each; every card sealed |
| The word list is committed and clean | 196 words in six bands; README states method and licence; REUSE annotation present |
| Compatibility is honest | No schema change; no existing test broken; the three new error classes and the re-seal path documented and tested |

## Status

- draft

## Source material

- `docs/handoff/v0.6.0.md`; `docs/handoff/VocabCard_Living_Master_Plan.md`; `SPEC.md` §3, §5.2
- `docs/handoff/` v0.4.0 and v0.5.0 briefs (the capacity and chain contracts this version extends)
- `plugins/vocabcard/skills/vocab-core/data/capacity.json` (six measured rows)
- `missions/release-0.4.0/slices/03-capacity-and-split-rule/SPEC.md` and `PROOF.md` (the paired
  curve, the minimum paired total, the consequence run's (a)–(d), the physical floor)
- `missions/release-0.4.0/NOTES.md` (the 240-character candidate, the 28× vs 0.05% gap, the `friend`
  figure, the definition-open / window-settled statement)
- `plugins/vocabcard/skills/vocab-core/scripts/{lint.py,render_duplex.py,approval_hash.py,disambiguate.py,fetch_word.py}`
- `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json`; `tests/test_lint.py`,
  `tests/test_render_duplex.py`, `tests/test_disambiguate.py`
- `plugins/vocabcard/skills/{vocab-core,vocab-draft,vocab-review}/SKILL.md`
- `lore/ADRs/ADR-0011,0013,0035,0039,0041,0050,0051`; `lore/STORIES/STORY-0011`
- The queue rows `qitem-20261231235447-9dd3070328573fd5` (shape A, answered), `qitem-20261231234759-69f8215d3829ebef`
  (the superseded single cap), `qitem-20270101030301-c85129c4f066fc97` (the vacuous split term),
  `qitem-20270101014346-49c08c983d3a8c94` (the seal does not validate)
- The owner's quoted direction (§5.2), operator session `3ebdde36`
- Measurement scripts (outside the repository, as this project's proof scripts are):
  `~/.hacf/vocabcard-hacf/data/proof/v0.6.0-draft/densify_curves.py` (exact minima, dense curves,
  pinned browser build 1223) and `propose_budget.py` (refusal counts over 73,204 senses, read-only
  `.cache/index.sqlite`)
