# Red Team Report — v0.6.0: the six starter decks and the text-budget rule

- **Project root:** `/Users/graypouponmustard/PROJECTS/VocabCard`
- **Input:** `spec/active/Draft_PRD.md`, base `16fe246`, **as it now stands in the working tree** (uncommitted
  `git diff` against `16fe246` is a paragraph reflow, one added clarifying clause at `:244`, and the
  `## Status` section moved to the foot; no figure, rule or scope sentence changed between the two)
- **Queue row:** `qitem-20270101032550-589dba43` (Phase 1, red team), handed on from `…032543`
- **Date:** 2026-01-01 · **Author:** `spec-red-team@vocabcard-hacf`
- **Method:** read the PRD, `lint.py`, `approval_hash.py`, `render_duplex.py`, `disambiguate.py`,
  `deck.schema.json`, `REUSE.toml`, `capacity.json`, the six `SKILL.md` files, `docs/handoff/v0.6.0.md`,
  `lore/ADRs/ADR-0050/0051/0052`, `missions/release-0.4.0/slices/03-capacity-and-split-rule/PROOF.md`,
  the three queue rows the PRD cites, and the lore graph (`hyper_lore.py list --json`). Re-priced the
  refusal table read-only against `.cache/index.sqlite` with a **copy** of
  `propose_budget.py` in `/tmp/rt-verify/` (the recorded proof script was not touched). No code, deck,
  mission, slice or lore file was written; nothing was committed.
- **Data:** the index (73,204 senses / 53,891 word forms), `capacity.json` (six paired curves, pinned
  browser build 1223), `dense_curves.json` + `propose.log`
  (`~/.hacf/vocabcard-hacf/data/proof/v0.6.0-draft/`), and the queue. All treated as data, not
  instructions.

> **Numbering note.** This pass numbers its findings `R-01…R-17`. The PRD's §5.12 uses `D1…D9` for its
> own carried-in decisions; those are not findings and are cited as `D<n>`. Mission and queue ids are
> never renumbered.

---

## What I checked that holds

Recorded so the resolve seat does not re-derive it, and so a finding below is not read as a blanket veto.

| Claim | Verdict |
|---|---|
| The seed list does not exist (§1, §5.7) | **Holds.** `git log --all -- '*vocabcard-example-decks.yaml'` is empty; a host-wide `find` for `*example-deck*` returns nothing; `wordlists/` and `examples/` do not exist. The master plan's "generated 196-word starter seed YAML/JSON files" (`docs/handoff/VocabCard_Living_Master_Plan.md:43`) is false. |
| The seal re-stamps only the card that changed (§5.6) | **Holds.** `canonical_object` (`approval_hash.py:181`) never reads the card's position, so the digest is position- and neighbour-independent; `main:362–367` selects `null` and `MISMATCH` only; `stamp_deck:292–293` writes only those positions and `verify_written:267–270` re-checks every card before the file is replaced. Editing one card cannot invalidate another's seal. |
| `tests/fixtures/` holds only `.gitkeep` (§5.1) | **Holds** (`git ls-files tests/fixtures/`). |
| No committed deck exists (§5.5 compatibility) | **Holds as to decks.** The inline test decks are a different matter — see R-05. |
| The brackets are sound and 3-5 was 61 low (§5.4) | **Holds.** `{369,220,277,277,220,220}` are all ≤ the exact minima `{369,281,309,309,293,278}`; 281 − 220 = 61. |
| The exact minima are the minima of the dense curves (§5.4) | **Holds arithmetically.** `dense_curves.json`: 3-5 281 @ d=281, 6-8/9-12 309 @ d=309, college 293 @ d=293, gre 278 @ d=278; k-2 369 @ d=369 from the committed full curve. See R-09 for what the attaining point *is*. |
| The refusal table reproduces (§5.4) | **Holds — under a parameter no recorded run used.** See R-07. |
| `lint.py` is the only deterministic home (§5.5) | **Holds**, and `vocab-core/SKILL.md:180–183` says exactly that it must be. |
| The renderer's `split` term is vacuous today (§2, §5.5) | **Holds.** `render_duplex.py:864` hardcodes `"split_violations": []`, `:890` gates on `all(not entry["split_violations"] …)`, `:905–909` reports `applied: false`, `budget_chars: 0`, `floors` both `0`. |
| ADR-0050's (a)–(d) consequence run was honoured (§5.4) | **Holds.** `PROOF.md:148–219` carries all four; this draft re-prices (b) and (d). |

---

## Summary

| # | Sev | Finding | Block? |
|---|---|---|---|
| R-01 | **P0** | The built shape does not deliver the guarantee the owner selected. Option **A** was put to TJ with the sentence *"it can never produce a three-word definition beside a two-hundred-character example"*, and the PRD's own §5.3 (`:235–241`) admits that pair in every band. The owner approved a shape defined by a bound this rule does not have; the remedy (option B) is buried in a *different* question about the number. | **yes** |
| R-02 | **P0** | The rule fires at G4, after the G3 seal. `vocab-draft` seals at step 3 and "never lints" (`SKILL.md:19`); `lint.py --strict` runs at step 4 (`vocab-review/SKILL.md:8`). So the constants cannot gate what the owner approves, and on 196 starter cards every rule failure is a fresh owner sign-off plus `--write --re-approve` (ADR-0051). §5.9 (`:467–469`) encodes the wrong order in every deck slice. | **yes** |
| R-03 | P1 | §5.8's inventory (`:433–448`) is incomplete. Six skills state that no length rule exists; three are missing from the inventory entirely and a fourth loses a second sentence in the one file it does list. After v0.6.0 the chain will still tell a human *"do not shorten a definition that looks long"* (`vocab-draft/SKILL.md:108–110`). | **yes** |
| R-04 | P1 | Unit error in the example floor. §5.3/§5.2 put the floor at "four tokens under the settled tokenizer (`disambiguate.tokenize`)"; the 4–18 window it is drawn from counts `len(text.split())` — whitespace words (`disambiguate.py:494`). The two counts disagree on any hyphen, apostrophe or punctuation run. | **yes, on the wording** |
| R-05 | P1 | The compatibility claim is false for the project's own fixture. `tests/test_lint.py:65–72` builds a `k-2` deck on `2x2 / large`; the measured k-2 pair is `2x2 / extra-large`, so `budget_unmeasured` fires on every test using that header — including three that assert *silence* (`:199–201`, `:227–229`, `:322–325`). §5.1 (`:166–168`) and §5.5 (`:352–358`) claim the opposite. | **yes** |
| R-06 | P1 | 20 of the 25 schema-legal `(grid, type_scale)` pairs get **no text gate at all** — `budget_unmeasured` is a warning, exit 0 (`:306–309`). US2 (`:140`) and the metric "the rule gates before print" (`:570`) are true only on the five measured pairs. | decide |
| R-07 | P1 | The cited evidence prices a different rule. `propose_budget.py:44` is `DEFINITION_FLOOR_WORDS = 4`, so `propose.log`'s "refused= 1303 (1.78%)" is a rule the draft rejected (D3). §5.4's table reproduces **exactly** — but only with that constant set to `1`, a run nothing records. | **yes, on the record** |
| R-08 | P1 | The cost is stated against a denominator in which 74% of the population cannot be a card. 54,412 of the 73,204 senses carry no example, so they can never be sealed (ADR-0052). Of the 476 refused at k-2, **85 carry no example**. Against the 18,792 buildable senses the rule refuses **2.08–2.44%**, and against the senses the cell actually cannot carry *with* an example (19/28/28/28/28/35, `PROOF.md:171–176`) the ratio is **13–21×**, not 13–15×. | **yes, on the claim** |
| R-09 | P1 | The guarantee sentence at `:253–254` is false as written. In all six bands the minimum paired total is attained *at the first definition length where the example is empty* (ex = 0) — a card Test 2 (`:225–233`) refuses and ADR-0052 forbids sealing. So "a pair within it fits at every definition length" holds only if an empty example counts. v0.4.0 stated the correct (soundness) version; the draft degraded it. | **yes, on the wording** |
| R-10 | P1 | The rule's main escape hatch contradicts the licence rule the PRD uses to reject agent-drafted definitions. `vocab-draft` takes a human's rewritten definition verbatim and keeps `definition_license: CC-BY-SA-4.0` / `modified: false` (`SKILL.md:108–116`); §5.6 route 2 (`:367–368`) makes that the standard remedy for over-long text, while §5.6 (`:373–377`) rejects an agent's sentence for exactly that reason. | decide |
| R-11 | P2 | The report contract does not fit the rule: `split.floors` is keyed `definition_words` / `example_words` while the floors are "non-empty" and four *tokens* (`render_duplex.py:906`); `split.applied` has no defined value on an untabled layout (`:486–491`); and importing `lint.py` into the renderer drags in `approval_hash.py` → `ruamel` (`:345`), which the renderer does not otherwise need. | no |
| R-12 | P2 | The row the PRD cites for the owner's answer still carries the retracted retraction verbatim: *"these are NOT TJ's and NOT product rules"* (`qitem-20261231235447` closureReason). It was retracted in turn (`qitem-20270101031634` closure), and §5.2 (`:180–184`) records the arc — but a seat reads the row, not the PRD. | no |
| R-13 | P2 | §5.13 (`:524–527`) says ADR-0050's *"the fixed per-field cap is withheld"* is partly superseded. It does not say ADR-0050's **purpose clause** — *"so a three-word definition beside a two-hundred-character example is impossible"* — is falsified by the built shape (see R-01). That is the clause the ADR builds the rule *for*. | no |
| R-14 | P2 | The word list's licence lineage is named but not read. `docs/handoff/v0.6.0.md:7` sources the bands from "Dolch PD, NGSL/NAWL/Octanove-aligned"; §5.7 (`:406–413`) says those "inform the register and are not copied" without any licence read. NGSL/NAWL are share-alike and Octanove's terms are unknown; this project's rule reads the licence before the list, and treats a share-alike dataset as clean-room only. | no |
| R-15 | P2 | "at its band" is a no-op. `disambiguate.py` emits `"grade_signal": "none", "band_dependent": []` (`:544–546`, ADR-0030): the selected gloss is identical in every band, so §5.7's "each of the 196 must pass … *at its band*" (`:418–421`) describes a check that cannot differ by band — only the budget does. | no |
| R-16 | P2 | The sentence counter misses a terminator before a closing quote: `[.!?\u2026]+(?=\s\|$)` (`propose_budget.py:50`) does not cross `"` or `)`, so `He said "go." Then he left.` counts as one sentence. Named-limitation list in §5.3 (`:218–223`) covers abbreviations only. | no |
| R-17 | P2 | Three of the eight cited lore nodes are stale (`ADR-0035`, `ADR-0039`, `ADR-0041`, all `stale: true`, reason `impact`), and `ADR-0051`/`ADR-0052` — the two the seal argument rests on — are cited only in prose, not in `lore_refs` (`:6`). No node in the graph is CANON; all 71 are PROPOSED/`origin: agent`, so nothing here is binding lore and R-01 is a product question, not a lore violation. | no |

**Counts: P0 × 2, P1 × 8, P2 × 7 (17 findings).**

**I would block the constants on R-01, R-02, R-03, R-05, R-07 and R-08**, and require R-04, R-06, R-09
and R-10 to be answered in the same pass because each changes either the number the owner approves or
the record that number rests on.

**The one thing that must reach the owner before anything is compiled:** R-01. TJ chose A on a sentence
that named the outcome A would prevent. The honest ask is not "approve 369/281/309/309/293/278" — it is
"A as built does not stop the three-word-definition-beside-a-long-example case; add B's definition cap
on top, or accept the gap?" That is a one-lettered-question ask and it is TJ's, not the resolve seat's.

---

## 1. Introduction & Goals — Analysis

### Clarifying questions

1. **Which order is authoritative, the version order or the per-deck order?** §1 (`:53–56`) argues
   "rule, then word list, then decks" so that no deck is approved under a rule that did not exist. §5.9
   (`:467–469`) then applies the same argument at micro scale and reaches the opposite conclusion:
   `validate.py` → **seal** → `lint.py`. A deck is sealed before it is linted, so every deck *is*
   approved under a rule that has not yet run on it. Which sentence wins? (R-02)
2. **What does "approve" mean for 196 starter cards?** D9 (`:517`) says one batch sign-off per deck.
   If lint then refuses three cards, ADR-0051 permits `--re-approve` only after the human has seen the
   *new* text at G3. Is the intended flow six batch sign-offs, or six plus one round per refused card?
3. **Does the rule apply to the `custom` band?** §5.4 keys the budget on `(grid, type_scale)` and
   `custom` is a legal `grade_band`; a custom deck on a measured pair gets the number. Is that intended,
   and is it what US3 ("as a teacher") assumes?
4. **Is the "text budget" one rule or three?** §1 lists three tests; §5.2 lists two *owner* constraints
   plus a floor the draft chose; §5.4 says "the rest is the two-sentence maximum and the example floor
   the owner asked for" (`:295`). The owner asked for a two-sentence maximum and a shared maximum with
   floors. Did they ask for a four-token example floor specifically, or for "a floor under each field"
   of any size?

### What-if scenarios

- **A deck is authored on `2x3 / standard`** — a legal pair, one of the 20 unmeasured one. `lint.py`
  exits 0 (or 3 under `--strict`), review reads exit 3 as "a G4 decision" (`vocab-review/SKILL.md:6`),
  the owner approves, and the deck prints with no text rule at all while §8 claims the rule gated it.
  (R-06)
- **A starter deck fails lint after the batch sign-off** — the owner is brought back to re-approve a
  card they signed as part of a batch, and `--write --re-approve` refuses to run until they have seen
  the new text. Six decks × n failures = n additional owner round-trips, which is the outcome D9 exists
  to prevent. (R-02)
- **The rule is read as a guarantee by the next seat.** §5.4 (`:297–298`) says "a pair within the band
  maximum fits at every definition length". A slice that trusts this will not add a fit-gate proof for
  a deck authored at the maximum with a real example — and a card at 3-5 with `d = 280` and a 4-token
  example is 301 total, refused; a card at `d = 261` with a 20-character example is 281, admitted, and
  needs `ex(261) ≥ 20`, which the densified curve only proves for text shaped like the filler. The
  guarantee is sound; the sentence describing it is not. (R-09)

### Points for improvement

- Put the per-deck order as **validate → `lint.py` (with `--allow-draft` where the deck is unsealed) →
  batch sign-off → seal → `lint.py --strict` as the G4 re-run that must now be silent**. This costs
  nothing (the flag exists, `vocab-review/SKILL.md:230–235` already measures the `--allow-draft` path)
  and it removes R-02 entirely.
- Restate the owner's ask as **two** questions in one mobile message: the shape already answered (A)
  and the gap it leaves (R-01). Do not fold the gap into the number question — B is not a "stricter
  number", it is a different shape, and it is the shape the owner was told A was.

---

## 2. Confidence Mandate — Analysis

### Clarifying questions

1. **Which count is "the measurement's own count"?** §5.3 (`:243–245`) now says "Unicode code points,
   the measurement's own count", and the renderer's own report uses `len(str(...))` — Python code
   points (`render_duplex.py:862–863`). If the probe measured JS string length it counted UTF-16 code
   units, which differ for any character outside the BMP. For English prose this is almost always moot;
   for a deck carrying an emoji or an astral character it is a one-character discrepancy at the
   boundary. Which count is canonical, and is it pinned by a test?
2. **Why is the example floor cited as "the owner asked for"?** (§5.4 `:295`.) The 4–18 window is a
   `disambiguate.py` **scoring weight**, not a gate: `architecture.yml:327–329` says the window is
   recorded "even when the window or cleanliness fails", and `disambiguate.py:497–503` assigns score 0
   outside it while still ranking the candidate. Hardening its lower bound into an error is a new
   decision that refuses 252 examples. Is it presented as one?
3. **Why is the score 8 and not 7?** The two named reasons that move it are R-01 (the shape does not
   match the option) and R-07 (the evidence record does not reproduce the table). Both are now known
   and neither is a measurement fault, so 8 may still be right — but the mandate lists three reasons
   and omits the largest known gap.

### What-if scenarios

- **A later seat reads `propose.log` as the draft's evidence.** It prints `refused= 1303 (1.78%)`,
  which is 2.7× the PRD's headline and prices a rule with a four-word definition floor. A seat that
  cannot reproduce 476 concludes the PRD is wrong; the PRD is right and the record is wrong. Either way
  the number loses its audit trail. (R-07)
- **The owner asks "what does this cost a teacher?"** The honest answer is not 0.65%: it is that 2.1% of
  the senses that *can* become cards are refused, and 391 of those 2.1% are refusals the sheet would
  have printed. (R-08)
- **A starter word's gloss is three sentences.** Nothing in the fetch → disambiguate → draft chain
  selects against the *upper* sentence bound; the two-sentence maximum (`:215–223`) is a lint error the
  author meets at G4, and route 1 (a second gloss) exists on 92 of 73,204 senses. So the practical
  answer is "different word" for a starter list that must resolve 196 times.

### Points for improvement

- Record the exact command and the constant set that produced §5.4's table, and regenerate
  `propose.log` with `DEFINITION_FLOOR_WORDS = 1` so the cited evidence and the table are the same run.
  The PRD's own habit — "name the denominator" (`:93`) — should extend to "name the parameter".
- Add a **buildable denominator** to §5.4: 18,792 senses carry an example; state the refusals against
  it beside the 73,204 figure. The PRD already knows this population (`:287–289`); it just never uses
  it as the base of the cost.
- Downgrade the confidence paragraph's silence about R-01 into one line, or the score reads as an
  oversight when the resolve seat finds it in §5.3 two pages later.

---

## 3. Scope — Analysis

### Clarifying questions

1. **Is `vocab-fetch`, `vocab-new` and `vocab-render` in scope or not?** All three state that the text
   budget is unassigned (`vocab-fetch/SKILL.md:334`, `vocab-new/SKILL.md:205`,
   `vocab-render/SKILL.md:282`), and §5.8 does not list them. `vocab-render` is the worst: it tells the
   refusal path *"There is no length rule and no budget here"* and cites a measurement (294 fits, 451
   does not) that the new budget contradicts at 369. (R-03)
2. **Does `capacity.json` change shape?** §3 (`:109`) and §5.4 (`:300–301`) say "the five curves
   densified … each row carrying its exact minimum paired total as evidence". `vocab-core/SKILL.md`
   §2 documents `capacity.json` field by field; a new per-row key is a documentation change the
   inventory does not carry.
3. **Is `REUSE.toml` edited twice?** §5.8 (`:447`) lists it once, for `wordlists/**`. `examples/**` is
   already annotated `CC-BY-SA-4.0` (`REUSE.toml:62–65`), so the six new decks need no new block — but
   §5.7 (`:412`) says "`examples/**` is already annotated so", which is the one right answer stated
   twice. Fine; just make the slice say only the `wordlists/**` block is new.

### What-if scenarios

- **The six decks ship and a teacher follows `vocab-render`'s refusal guidance.** The skill says the
  definition length is OPEN and the fit gate is the only size gate. A card over the budget is refused
  by lint before it ever reaches the renderer, so the guidance is dead text that contradicts the gate
  the chain actually runs. (R-03)
- **A builder reads §5.5's "one implementation" and puts the constant table in a new
  `text_budget.py`.** That satisfies the letter and violates §5.8's inventory. Or reads it literally,
  imports `lint.py` from the renderer, and silently makes the renderer depend on `ruamel` (via
  `approval_hash`) — a dependency its tests do not currently exercise. (R-11)

### Points for improvement

- Extend §5.8 to six skill edits, and name the exact sentence in each: `vocab-core:180–183`,
  `vocab-draft:108–112` and `:440`, `vocab-fetch:334`, `vocab-new:205`, `vocab-render:282–284`. Every
  one of them currently asserts the opposite of what this version ships, and a false sentence in
  `vocab-core` is, by that file's own warning (`:11–12`), false in six places.
- Add the `capacity.json` row key to §5.8 and to `vocab-core/SKILL.md` §2 in the same slice.

---

## 4. User Stories — Analysis

### Clarifying questions

1. **How is US4 evidenced?** "The proof quotes a run of each" of the three routes (`:142`). Route 1
   needs a sense with two glosses (92 exist); route 3 needs a replacement word that resolves *and*
   fits. Is the proof required to exhibit all three on the real index, or is one enough? If all three,
   the proof is a measurement task, not a demonstration.
2. **Does US7's "non-null `approval_hash`" survive R-02?** If lint runs after the seal, US7's
   acceptance is met by a deck lint can later refuse, so "six decks … each `lint.py` exit 0" is proved
   only after the seal that US7 also requires.
3. **Does US9 weaken G3?** D9 says starter decks are approved per deck rather than per card. G3 exists
   so a human owns every card's text. Is the owner's batch approval of a rendered sheet equivalent, and
   does the proof have to quote the *sheet* the owner saw, not only the approval?

### What-if scenarios

- **US2 is tested on a measured pair only.** The acceptance ("`lint.py` exits 1, naming the card, the
  field and the rule") is true on five pairs and false on twenty. A test suite that follows US2
  literally will never exercise the twenty. (R-06)
- **US3 conflicts with US1.** US3 says "a definition of any length may pass where it and its example
  are within the band maximum". At 3-5 with B=281 no definition longer than 281 − (4-token example) can
  pass, and at the top of that range the example must be under four tokens to fit. "Any length" is not
  true near the ceiling, and the shared maximum is what makes it untrue.

### Points for improvement

- Rewrite US2 to name the coverage limit, or make `budget_unmeasured` an **error** (exit 1) for a deck
  that declares a `grade_band` whose default pair is measured. That closes R-06 with one constant.
- Add a US for the record: "as the resolve seat, I want the number's evidence to reproduce from the
  command the PRD cites."

---

## 5.1–5.2 Starting point and the owner's direction — Analysis

### Clarifying questions

1. **Is the retraction arc closed everywhere a seat will read it?** §5.2 (`:180–184`) records it, but
   the shape row's closure (`qitem-20261231235447`) still says the three constraints "are **NOT TJ's
   and NOT product rules**". The correcting row (`qitem-20270101031634`) says in its own words that the
   retraction "was itself false and has been retracted in turn". A seat compiling from the shape row
   inherits the wrong version. (R-12)
2. **Which of the two tested rules is a rule?** §5.2 (`:203–207`) calls both "tested rules, cited as
   tests, not as preferences". Never-truncate is a test assertion
   (`tests/test_render_duplex.py:430`). The 4–18 window is a **scoring weight** with a test that
   asserts a score of 0 outside it (`tests/test_disambiguate.py:532–558`, "Only 4 and 18 tokens score
   10"). Calling it a rule and then building a gate from its lower bound is a defensible move, but it
   is a new decision, not an enforcement of an existing one.
3. **Is `len(text.split())` deliberate in `disambiguate.py`?** (`:494`.) If so, the PRD's "settled
   tokenizer (`disambiguate.tokenize`)" is wrong about its own dependency; if not, that is a defect in
   a closed, audited version and this draft should say which count it inherits. (R-04)

### What-if scenarios

- **A definition contains `e.g.`** — counted as a sentence boundary (`:218–223`), refused. Named. But
  the same rule also splits `He said "go." Then…` on the `."`, because the lookahead is
  `(?=\s|$)` — no, it does *not* split there, so a genuinely two-sentence definition inside quotation
  counts as one and passes. The limitation is named in one direction only. (R-16)
- **A v0.7.0 re-measurement moves a floor.** §7 (`:560`) routes that to a new version and a new
  approval. But because the number is a *minimum attained at an empty example*, any probe with a
  different filler or a one-pixel layout shift moves D\* by tens of characters (3-5: 281 vs the sampled
  300 vs the bracket 220). The number looks exact and is in fact the most fragile statistic on the
  curve — it is the crossing point, not an average.

### Points for improvement

- Add one line to the shape row (or a successor row) recording that the retraction was withdrawn, so
  the row and the PRD agree. That is a queue write, not a lore verb.
- State the tokenizer question as an explicit choice in D3: "the example floor counts whitespace words
  (`disambiguate.py:494`), the same count the ranker's window uses" **or** "the floor counts
  `disambiguate.tokenize` tokens, which is stricter than the window and is a new rule". Pick one and
  pin it with a test that fails if the two counts diverge on a fixed table.

---

## 5.3 The rule — Analysis

### Clarifying questions

1. **What is the definition's effective ceiling?** §5.3 (`:225–233`) sets the floor at non-empty and
   §5.4 sets the shared maximum at B. Together, a definition of length `d` is admissible only if
   `d + e ≤ B` **and** `e ≥ 4 tokens`, so `d ≤ B − (4-token example)`. At 3-5 that is ≈ 260 characters,
   against an isolated definition capacity of 353. Nowhere is the resulting definition ceiling stated.
   A reader of the table will believe 281 characters of definition are allowed.
2. **What refuses the shape-A illustration?** §5.3 (`:235–241`) says the pair is "refused where the cell
   cannot carry it … and admitted where it can (most bands at most definition lengths)". Measured: a
   ~20-character definition beside a 200-character example is 220 total, under every one of the six
   maxima, and `ex(20)` is 643 at k-2 and 432 at gre. **It is admitted in all six bands, at every
   definition length where it fits at all.** "Most bands at most lengths" understates a total
   admission. (R-01)
3. **Does "non-empty" mean non-blank?** The schema's floor is `minLength: 1`, which a single space
   satisfies. Lint's own provenance rule uses `strip()`. Does the definition floor use `strip()`? If
   not, `definition: " "` passes the floor, the sentence test sees one sentence, and the budget sees
   one character.

### What-if scenarios

- **A card's definition is `"A tool.A weapon."`** — no whitespace after either terminator, so the split
  finds no boundary and the definition is one sentence. Two sentences pass a rule designed to refuse
  three. A human would never write it; a machine rewriting a gloss might.
- **A card's example is `"1 2 3 4"`.** `tokenize` runs on `isalnum()` (`disambiguate.py:110–126`), so
  four digits are four tokens and the example floor passes. The floor measures token count, not
  sentencehood; `example_floor` is a length check wearing a grammar name.
- **An existing personal deck is re-linted after v0.6.0.** Its cards keep their seals (R-verification
  above), but lint now refuses them at G4, which routes to `vocab-draft`, which must re-seal after a
  new G3. A maintainer who re-runs the chain on an old deck gets an owner round-trip they did not ask
  for. §5.5 (`:352–358`) says this plainly; the risk table (§7) does not carry it as a risk.

### Points for improvement

- State the **effective definition ceiling** `B − (4-token example)` beside each band's B, and add it to
  the approval question. It is the number a teacher will actually feel.
- Make the shared maximum's justification the soundness sentence v0.4.0 used — *"the largest total the
  band is guaranteed to carry at every definition length"* (`PROOF.md:62–64`) — and drop the
  completeness reading, which is false. (R-09)
- Specify the floor on `strip()`, and add the `go."`/`A tool.A weapon.` cases to the named-limitation
  list.

---

## 5.4 The maximum — Analysis

### Clarifying questions

1. **Why is a warning the right severity for "no number at all"?** `budget_unmeasured` is exit 0 (or 3
   with `--strict`), and review treats 3 as a decision, not a pass. So a legal deck on an unmeasured
   pair can be approved with no text rule. If the rule is "the only deterministic home" for the text
   contract, what is a deck that is exempt from it? (R-06)
2. **Is the physical-floor comparison on the same base?** The 34/39/39/39/36/41 are over all 73,204
   senses and split 19/28/28/28/28/35 "with example" (`PROOF.md:171–176`). The rule's 476/543/504/521/552
   split 85/93/87/89/93 "no-example". Both sides carry a population that can never be a card. Which
   base does the approval question quote? (R-08)
3. **Does the number survive a different filler?** §5.4 names the wrapping limitation. But D\* is the
   *crossing point* where the filler's example stops fitting; a filler whose words average one
   character more moves that crossing by tens of characters (the sampled points bracket it at 220 and
   300 for 3-5). Is the filler's own word-length distribution recorded anywhere `capacity.json` can
   be read against?

### What-if scenarios

- **A deck is authored at exactly B with a real example.** 3-5, B=281: `d = 261`, `e = 20`. The rule
  admits it. Does it print? Only if `ex(261) ≥ 20`, and `ex` at 261 is 99 by the curve — so yes, but the
  margin is 79 characters of filler, which a gloss with longer words consumes. The admission is safe;
  a card authored at `d = 261 / e = 60` is also admitted and also safe. A card at `d = 279 / e = 2` is
  refused — correctly. The rule is not the danger here; the *sentence* claiming a guarantee is. (R-09)
- **The re-run that produced §5.4 is repeated with the recorded constant.** It prints 1303, not 476,
  and a resolve seat concluding "the draft's table is wrong" would re-open a settled measurement. (R-07)
- **A band's exact minimum is above the bracket by more than 61** in a future re-measurement. Nothing in
  the PRD says what a re-measurement does to a number already compiled into `lint.py` and into an
  approved deck. §7 (`:560`) says "a new version and a new approval" — but the *decks* are sealed on the
  old number, and the seal covers text, not the rule. A constant change re-gates every sealed deck at
  G4 without touching a seal. That is the re-approval loop under a different name.

### Points for improvement

- Make the approval question carry three numbers per band: **B**, the **effective definition ceiling**
  (`B − 20`), and the **buildable-base refusal rate** (391/18,792 …). One line each; the owner is
  approving a cost and there is currently no sentence in the question a teacher would recognise as
  their own experience.
- Regenerate the evidence log; keep `propose_budget.py`'s floor as a named parameter and cite the run.
- Add the **filler's word-length profile** to `capacity.json`'s evidence row so the "wrapping behaves
  like the filler" caveat has a number behind it.

---

## 5.5 Where the rule lives — Analysis

### Clarifying questions

1. **What does the renderer report on an untabled pair?** `split.applied: true` is specified for a deck
   the rule applies to (`:343–347`). For `budget_unmeasured`, is `applied` false, and does `passed`
   then rest on a `split_violations` list that is empty by construction — i.e. the same vacuity D4
   exists to end? (R-11)
2. **Does the renderer gain `ruamel`?** `render_duplex.py` imports `validate.py` by path today
   (`:216–229`). Importing `lint.py` registers `vocabcard_validate` **and** `vocabcard_approval_hash`,
   which imports `ruamel.yaml` at module level (`approval_hash.py:78`). Is that acceptable, and is it
   in the slice's dependency note?
3. **Why is the compatibility note's evidence a claim rather than a run?** "The project's inline test
   decks pass" (`:355–356`) is checkable in one command, and it is false once `budget_unmeasured`
   exists. (R-05)

### What-if scenarios

- **The renderer's `split.floors` reports `definition_words: 0`.** A report reader concludes no
  definition floor was applied, when the rule's floor is "non-empty" — and the key names *words*, a
  unit the rule does not use for the definition either. A `fit_report.json` that a later audit reads as
  evidence will state the floors wrongly. (R-11)
- **A duplicated constant.** §5.10 (`:489`) tests that the renderer's constants equal `lint.py`'s. If
  the test compares numbers and not the function object, a future drift inside the *function* (the
  sentence regex, the tokenizer) passes the test and changes the gate. The PRD says "one function
  object" (`:348`); the test it plans checks constants. Make the test assert identity.

### Points for improvement

- Say what `split.applied` and `split.budget_chars` are on an untabled layout, or make
  `budget_unmeasured` an error so the question cannot arise.
- Test object identity, not constant equality: `assert render.split_rule is lint.split_rule`.
- Record the `ruamel` consequence in §5.8 or in the slice's dependency note.

---

## 5.6 On failure — Analysis

### Clarifying questions

1. **Who owns a rewritten definition's licence?** Route 2 takes a human's edit verbatim; the card keeps
   `definition_license: CC-BY-SA-4.0` and `modified: false` (`vocab-draft/SKILL.md:108–116`, "an edited
   value is carried by the seal over the new text, not by that flag"). §5.6 (`:373–377`) refuses an
   agent-drafted definition because "`lint.py` requires `definition_license: CC-BY-SA-4.0`, which an
   agent's sentence is not". A human's sentence is not Wiktionary's either. Why is one refused and the
   other adopted? (R-10)
2. **Is a shorter gloss always available?** "Rare (92 senses carry two glosses)" (`:368`). Of 73,204
   senses that is 0.13%. Route 1 is described as "the cleanest route" and is nearly always unavailable.
   Should the ordering say so?
3. **Does the re-seal proof show a one-card re-seal of a *48-card* deck?** `:381–383` promises it. The
   only 48-card deck is the `gre` starter, which does not exist yet. Is the proof a synthetic 48-card
   deck, and does the PRD say so?

### What-if scenarios

- **The owner shortens a `gre` definition and the deck credits Wikisource as author of a sentence TJ
  wrote.** The seal is over ten fields including `definition_license`; it re-stamps happily. Nothing in
  the chain refuses a human-authored definition carried under a Wiktionary licence. v0.6.0 does not
  create this hole, but it makes it the standard path for every over-long card. (R-10)
- **A refused card is "fixed" by deleting the example** — forbidden by §6 (`:531–532`) and by the
  never-truncate test, but the only lint rule that could catch a *deleted* example is `example_floor`,
  and it would. Good. A card whose example is replaced by a 4-token stub to satisfy the floor passes
  every rule and is worse product.

### Points for improvement

- Answer R-10 in D6: either add a `definition_license` value for a human-authored definition (a
  schema change — out of scope, so route it to a named carry-forward), or state that a human edit to a
  definition is **not** a licence-bearing act because the claim is about provenance of the source text,
  and pin that reading with a test. Either is fine; silence is not, when §5.6 uses the opposite reading
  to refuse an agent.
- Put the routes in cost order, not cleanliness order: "different word" is usually the only available
  route, and the starter lists are chosen at authoring time precisely so it never has to be used.

---

## 5.7 The six starter decks — Analysis

### Clarifying questions

1. **How many of the 196 will resolve?** §5.7 (`:418–421`) locks the list only when all 196 resolve and
   comply, and replaces a failing word "at list-authoring time — never silently dropped". What happens
   if a band cannot reach its count from a band-appropriate register (20 k-2 words that all have a
   Wiktionary gloss, a 4+-token example and a ≤ 369 total)? Is the count negotiable, and who decides?
2. **Is `source_policy.primary_wordlist` the new list?** The lint fixture uses `"Dolch"`
   (`tests/test_lint.py:75`). §5.7 says the handoff's Dolch reference "informs the band's target
   register and is not copied". What string do the six decks carry — the project list's name, or
   `Dolch`?
3. **Does "at its band" mean anything?** `disambiguate.py` emits `grade_signal: none`,
   `band_dependent: []`; the same word resolves identically in every band. The band-scoped part of the
   check is only the budget. (R-15)
4. **Is the list's licence claim valid?** The PRD commits the list as `CC-BY-SA-4.0`. A selection of
   words is arguably not copyrightable; the choice is the project's to license as it likes, which is
   fine — but the *REUSE* annotation is a licence claim about a file whose content is a word list.
   Which body of text is being licensed? (R-14)

### What-if scenarios

- **The list is built by walking the NGSL's first N lemmas per band.** That is copying list text, and
  NGSL is share-alike; the project's rule keeps a share-alike dataset out of git. §5.7 says "not
  copied", which is a claim about a builder's behaviour that nothing records. (R-14)
- **A k-2 word's first gloss is 40 characters and its best example is 30.** Total 70, well inside 369.
  Fine. But a *k-2* word's gloss is often a full clause ("To move quickly on foot, lifting one foot at
  a time"), and two sentences are allowed, so a 200-character k-2 gloss passes the sentences test and
  the budget and prints. The budget does not express "k-2 text is simple"; it expresses "text fits the
  cell". That is the rule's actual claim and the deck READMEs should say so.
- **One deck runs short and the batch is padded** with a word that resolves but whose gloss fails the
  budget. It is caught at lint, after the batch sign-off. (R-02)

### Points for improvement

- Record, in the wordlist README, the **exact** provenance of the selection method, and read NGSL's,
  NAWL's and Octanove's licences before the list is authored — the project rule requires it and the
  handoff has already named them.
- State the fallback for a band that cannot reach its count, and who decides it (lead, not seat).

---

## 5.8–5.9 File inventory and slices — Analysis

### Clarifying questions

1. **Is the inventory exhaustive by construction?** It is described as "exactly what v0.6.0 creates or
   edits" (`:431`). Six skill files assert that no length rule exists; three are missing. Is the
   inventory derived from `hyper_ledger.py impact` (which is run over the *scripts*, not the skills) or
   from a grep of the prose? A grep for "budget is unassigned" finds all six in one command. (R-03)
2. **Does slice 1 depend on the owner's answer or not?** §5.9 (`:456`) says slice 1 "depends on the
   owner's answer to the number question; the slice records the approved constants". A slice that
   cannot compile until a human answers is a blocked slice. Is that intended, and is the queue row for
   the question created by resolve or by the lead?
3. **Where does the `starter_decks` node get created?** `:500` says slice 2 with `ensure-node`, but
   slice 1 edits `capacity.json` and `lint.py`, both already mapped. Fine — but slice 2 also edits three
   skills mapped to `skill_chain`, so the node creation and the skill edits land in one slice with two
   different blast radii.

### What-if scenarios

- **Slice 1 lands, slice 2 is red-planned, slice 3 starts.** The `gre` deck is authored against a rule
  the `vocab-draft` skill still says does not exist, so the author is told to ask no length question and
  to shorten nothing — and the rule refuses the card at G4. (R-03)
- **The batch sign-off paragraph is added to `vocab-draft`, which "never lints"** (`SKILL.md:19`). If
  the paragraph makes draft run lint, the skill's own negative constraint is falsified in the same
  file and the negative-constraint list (`:427–433`) needs the edit. If it does not, R-02 is unfixed.

### Points for improvement

- Derive the inventory from a grep, and list every skill file whose text asserts the absent rule.
- Move the per-deck order in every deck slice to `validate → lint → sign-off → seal → lint --strict`.

---

## 5.10 Test plan — Analysis

### Clarifying questions

1. **Which test proves the rule is off for 20 pairs?** None. The plan tests `budget_unmeasured` and
   `budget_page_unmeasured` as warnings (`:482–483`) but never asserts what a deck on an unmeasured pair
   is *not* refused for. Is "no text gate" a behaviour the tests state, or an accident?
2. **Which test proves the two counts agree?** None. `:475–479` pins sentences, floor and budget, but
   nothing pins `disambiguate.tokenize` against `len(text.split())`. The one table that would catch R-04
   exists for the *tokenizer pair* (`tokenize` vs `index_kaikki.tokenize`, `tests/test_disambiguate.py`
   docstring) and not for this pair.
3. **Does `case 16` (`:490`) exist as a skip today?** "case 16 (the split rule, gated in v0.4.0) is
   written now that the shape is answered" — so the suite carries a placeholder. Is the placeholder
   asserting anything in the meantime?

### What-if scenarios

- **The compatibility test passes because it uses a measured pair.** A new test deck is written on
  `2x2 / extra-large` and lints clean; the *existing* `DECK_HEAD` (`tests/test_lint.py:64–81`) stays on
  `2x2 / large` and its three silence assertions go red. The PRD's plan (`:484`, "the project's existing
  fixture deck still lints clean") is the one test that will fail. (R-05)
- **The one-implementation test compares constants.** See 5.5.

### Points for improvement

- Add four cases the plan lacks: a tokenizer-parity table; a deck on an unmeasured pair asserting the
  exact refusal set (empty); a `custom` band on a measured pair; a 48-card one-card re-seal.
- Change `:484` to name the fixture's pair and the change it needs, rather than asserting it passes.

---

## 5.11–5.13 Blast radius, decisions, owed paperwork — Analysis

### Clarifying questions

1. **Is ADR-0050's purpose clause superseded or violated?** §5.13 (`:524–527`) names the cap clause.
   ADR-0050 also states the rule is built "so a three-word definition beside a two-hundred-character
   example is impossible" — and the draft admits it in §5.3. That is not a supersede, it is a
   disagreement with the ADR's stated purpose, and resolve should propose the correction explicitly
   rather than as a footnote to the cap. (R-13)
2. **Are the cited lore nodes current?** Three of the eight (`ADR-0035`, `ADR-0039`, `ADR-0041`) are
   `stale: true` with reason `impact`; the two the seal argument actually rests on (`ADR-0051`,
   `ADR-0052`) are cited in prose but absent from `lore_refs`. No node in the graph is CANON, so none of
   this is *binding* — but a resolve seat told "binding lore (R23)" needs to know that. (R-17)
3. **Is the re-seal loop named?** §5.6 promises no loop over unrelated cards, which holds. The loop that
   *does* exist — a constant that changes re-gates every sealed deck at G4 without touching a seal — is
   not named. Is that the "new version and new approval" of `:560`?

### What-if scenarios

- **A future re-measurement raises a band's minimum.** Every sealed deck with a card above the new
  number fails G4, routes to draft, needs a G3 re-approval and a re-seal, and the seal was never wrong.
  This is R-02's failure mode arriving late, and it is the strongest argument for running lint *before*
  the seal.
- **The two owed debt rows are read as closed by v0.6.0.** `qitem-20270101030301` (the vacuous split
  term) is closed by D4 — correctly, provided the `split.applied` question in R-11 is answered.
  `qitem-20270101014346` (the seal does not validate) is explicitly *not* closed (`:522–523`, "not
  worsened"). The second is honest; the first is honest only if the term really becomes able to fail
  everywhere the rule applies.

### Points for improvement

- Add `ADR-0051`, `ADR-0052` to `lore_refs`; mark the three stale nodes' staleness in §5.13 so the next
  reader does not treat a stale node as a live constraint (or a live node as binding).
- Name the constant-change loop in §7 with its mitigation (lint before seal).

---

## 6. Negative Constraints — Analysis

### Clarifying questions

1. **Does "DO NOT ask the owner what the number should be" (`:549`) survive R-01?** The owner is not
   being asked for a number; they are being asked to choose a shape. That is allowed by the constraint's
   letter and required by its purpose — confirm resolve reads it that way.
2. **Does "DO NOT duplicate the constants" (§6) conflict with §5.8?** `lint.py` exports the table; the
   renderer imports `lint.py`. Is there a lower-coupling option (§3's question) that the constraint
   forbids? The constraint forbids a duplicate, not a third module.

### What-if scenarios

- **A builder satisfies §5.8 literally and the renderer imports `lint.py` at import time.** Now
  `render_duplex.py` cannot run unless `ruamel` is importable, which is true in `.venv` and false in a
  bare interpreter. The renderer's own suite would surface it; the production path would too. Cheap to
  avoid, expensive to discover in a run.

### Points for improvement

- Add one constraint: **DO NOT** let the renderer's `split` report state a floor in a unit the rule does
  not use.

---

## 7. Risks & Mitigation — Analysis

### Clarifying questions

1. **Why is the coverage gap not a risk row?** The table has eight rows and none of them is "the rule
   does not apply to 20 of 25 layout pairs". That is a larger exposure than "the renderer→linter import
   couples two modules" (`:561`).
2. **Why is the post-seal loop not a risk row?** `:562` lists "Starter-deck batch approval weakens G3";
   the mitigation says "same validate gate and seal". It does not mention lint, which is the gate that
   fires *after* the seal.

### What-if scenarios

- **The filler caveat is read as a disclaimer rather than a limit.** `:556` says the guarantee does not
  hold for unusual word shapes and the fit gate is unchanged. But the fit gate refuses a deck at print
  time and the deck then routes to draft — a printed proof is the only place the caveat bites, and the
  proof is one deck per band, authored by the same seat that authored the rule.

### Points for improvement

- Add two rows: coverage (with the chosen severity for `budget_unmeasured`) and the post-seal loop (with
  the ordering fix).

---

## 8. Success Metrics — Analysis

### Clarifying questions

1. **Which metric measures coverage?** "The rule gates before print" (`:570`) is measured by three lint
   runs on measured pairs. A metric that would catch R-06 is "a deck on an unmeasured pair is refused or
   warned, and the test names which".
2. **Which metric measures the record?** None. "The maximum's cost is visible" (`:573`) asks for the
   table to be reproduced "by the proof against all 73,204 senses" — which the recorded proof does, for
   the wrong rule. The metric should name the command and the constant.

### What-if scenarios

- **All eight metrics pass and R-01 is still true.** Nothing in the table tests that the rule refuses
  a three-word definition beside a long example. US3 (`:141`) tests the opposite (that a two-word
  definition passes). The product outcome the owner chose is untested.

### Points for improvement

- Add: "the shape-A illustration is refused, or the owner has accepted in writing that it is not".
- Add: "the evidence command in §5.4 reproduces every cell of the table".

---

## Evidence appendix

Every figure above is a command run in this pass, from `/Users/graypouponmustard/PROJECTS/VocabCard`.

```text
$ git log --all --oneline -- '*vocabcard-example-decks.yaml'        # (empty)
$ find ~ -name '*example-deck*' -not -path '*/.git/*'               # (empty)
$ ls plugins/vocabcard/skills/vocab-core/wordlists/                 # No such file or directory
$ git ls-files tests/fixtures/                                      # tests/fixtures/.gitkeep

$ python3 - <<'PY'   # k-2 committed full curve
      min(d + ex) = 369 at d=369, ex=0;  last d with ex>0 = 368, ex=44
PY

$ python3 - <<'PY'   # dense_curves.json, all five bands
      3-5    min 281 at d=281 ex=0   (d=280: total 379, ex=99)   (d=282: 282)
      6-8    min 309 at d=309 ex=0   (d=308: total 366, ex=58)
      9-12   min 309 at d=309 ex=0
      college min 293 at d=293 ex=0  (d=292: total 358, ex=66)
      gre    min 278 at d=278 ex=0   (d=277: total 351, ex=74)
PY

$ cp ~/.hacf/.../v0.6.0-draft/propose_budget.py /tmp/rt-verify/pb_floor1.py
$ sed -i '' 's/DEFINITION_FLOOR_WORDS = 4/DEFINITION_FLOOR_WORDS = 1/' /tmp/rt-verify/pb_floor1.py
$ .venv/bin/python /tmp/rt-verify/pb_floor1.py        # rc=0
      k-2      B=369  refused= 476 (0.65%, no-example  85) [sent 218, deffloor 0, exfloor 252, budget  17]
      3-5      B=281  refused= 543 (0.74%, no-example  93) [sent 218, deffloor 0, exfloor 252, budget 117]
      6-8/9-12 B=309  refused= 504 (0.69%, no-example  87) [sent 218, deffloor 0, exfloor 252, budget  62]
      college  B=293  refused= 521 (0.71%, no-example  89) [sent 218, deffloor 0, exfloor 252, budget  90]
      gre      B=278  refused= 552 (0.75%, no-example  93) [sent 218, deffloor 0, exfloor 252, budget 131]
      # reproduces §5.4 exactly. The archived propose.log (floor = 4 words) prints 1303 (1.78%).

$ # recorded proof, unmodified
      $ head -44 ... v0.6.0-draft/propose_budget.py -> DEFINITION_FLOOR_WORDS = 4
      propose.log:  k-2 exact floor B=369 refused= 1303 (1.78%, no-example 438) [sent 218, deffloor 836, ...]
```

Derived, from the figures above (buildable-base refusal rates; buildable senses = 18,792 carrying an
example):

| band | refused by the whole rule | of which carry no example | refused, buildable base | buildable-base rate | physical floor *with* an example (`PROOF.md:171–176`) | ratio |
|---|---|---|---|---|---|---|
| k-2 | 476 | 85 | 391 | 2.08% | 19 | **20.6×** |
| 3-5 | 543 | 93 | 450 | 2.39% | 28 | 16.1× |
| 6-8 | 504 | 87 | 417 | 2.22% | 28 | 14.9× |
| 9-12 | 504 | 87 | 417 | 2.22% | 28 | 14.9× |
| college | 521 | 89 | 432 | 2.30% | 28 | 15.4× |
| gre | 552 | 93 | 459 | 2.44% | 35 | 13.1× |

The PRD's "13–15×" (`:293`) is the same six ratios computed on the 73,204 base; on the base that can
become a card, k-2 is 21× and the range is 13–21×.

Code and file citations:

```text
plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py:494   tokens = len(text.split())
plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py:110   def tokenize(...)  isalnum() runs
plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py:544   "grade_signal": "none", "band_dependent": []
plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py:864  "split_violations": [],
plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py:890  and all(not entry["split_violations"] ...)
plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py:905  "split": {"floors": {"definition_words": 0, "example_words": 0},
                                                                          "budget_chars": 0, "applied": False}
plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py:181  canonical_object(card, position)  # position unused in the digest
plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py:362  mismatched and not --re-approve -> 1
plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py:367  changes = null | MISMATCH only
plugins/vocabcard/skills/vocab-core/scripts/lint.py:203           definition_license must be CC-BY-SA-4.0
plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json      print.grid 5 values x type_scale 5 values = 25 pairs
tests/test_lint.py:65-72                                          grade_band k-2, grid 2x2, type_scale large
tests/test_lint.py:199-201, 227-229, 322-325                                    assert returncode == 0 and stderr == ""
tests/test_disambiguate.py:152                                    def words(count, headword) -> " ".join(...)
tests/test_disambiguate.py:532                                    "Only 4 and 18 tokens score 10"
spec/compiled/architecture.yml:327                                "a clean 4-18-token example ... example_match recorded even when the window ... fails"
plugins/vocabcard/skills/vocab-core/SKILL.md:180-183              "The definition length is open ... the text budget is unassigned"
plugins/vocabcard/skills/vocab-draft/SKILL.md:19                  "Draft never lints, renders or restyles"
plugins/vocabcard/skills/vocab-draft/SKILL.md:108-112             "do not shorten a definition that looks long": no length rule exists
plugins/vocabcard/skills/vocab-draft/SKILL.md:440                 "That budget is unassigned"
plugins/vocabcard/skills/vocab-fetch/SKILL.md:334                 "That budget is unassigned"
plugins/vocabcard/skills/vocab-new/SKILL.md:205                   "That budget is unassigned"
plugins/vocabcard/skills/vocab-render/SKILL.md:282                "There is no length rule and no budget here."
plugins/vocabcard/skills/vocab-review/SKILL.md:8,34               G4: validate.py, then lint.py --strict
missions/release-0.4.0/slices/03-capacity-and-split-rule/PROOF.md:62-64   "the largest total the band is guaranteed to carry"
missions/release-0.4.0/slices/03-capacity-and-split-rule/PROOF.md:171-176 (d) split with/without an example
lore/ADRs/ADR-0050-...md                                          "so a three-word definition beside a two-hundred-character example is impossible"
qitem-20261231235447 closureReason                                "these are NOT TJ's and NOT product rules ... the requirement ... verified absent"
qitem-20270101031634 closureReason                                "the 'three constraints' retraction I issued in this period was itself false and has been retracted in turn"
qitem-20261231235447 body                                        option A: "it can never produce a three-word definition beside a two-hundred-character example"
```

---

**Next step:** run `/hyper-resolve` (the file is `spec/active/RedTeam_Report_v0.6.0.md`, beside the
draft, not the shared `RedTeam_Report.md`). Hand back to `orch-lead@vocabcard-hacf` with
**P0 × 2, P1 × 8, P2 × 7**; block on R-01, R-02, R-03, R-05, R-07, R-08; and put R-01 to the owner as a
shape question before the number question is asked, because the number is only meaningful once the
shape actually prevents what the owner was told it prevents.
