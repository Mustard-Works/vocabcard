# Red Team Report — v0.5.0: the seven-skill chain

- **Feature:** v0.5.0 — seven `SKILL.md` files driving the audited scripts from intake to duplex PDF
- **Inputs attacked:** `spec/active/Draft_PRD.md` (377 lines, draft), `docs/handoff/v0.5.0.md`, and the
  shipped CLIs the chain calls: `fetch_word.py`, `disambiguate.py`, `validate.py`, `lint.py`,
  `approval_hash.py`, `render_duplex.py`; `deck.schema.json`; the staged `.cache/index.sqlite`
- **Base commit:** `26d343e` (`docs: v0.5.0 Draft PRD (Phase 1 architect)`)
- **Date:** 2026-01-01 · **Author:** `spec-red-team@vocabcard-hacf`
- **Method:** read the PRD against each script's source (not its `--help`), then ran the shipped scripts on
  probe decks built in `/tmp` to measure the claims that decide the routing: the seal's re-approval path,
  the fit-review warning path, and whether a no-example card can be represented at all. No code was written,
  no mission or slice was edited, no lore verb was run, nothing was committed. `spec/archive/` and
  `tests/candidate_outputs/` were not read.

> **Numbering note.** These `R-nn` are v0.5.0 findings in a separate file. No number here refers to the
> v0.3.0 pass-2 report or the v0.4.0 renderer report, which keep their own numbering.

## Summary

| # | Severity | Finding | Block? |
|---|---|---|---|
| R-01 | **P0** | The chain cannot re-seal a card after any edit. `approval_hash.py --write` — the only invocation the PRD gives — exits 1 on a mismatch and stamps nothing (measured); `--re-approve` is the only escape and §5.3/§5.4/§5.7 never name it. Every fit failure (G5) and every routed text fix lands in this dead loop. | **yes** |
| R-02 | **P0** | A resolved word with no example has no representable card. `example_sentence: ''` fails `validate.py` (measured); the `needs_agent_draft` marker the PRD relies on is rejected as an additional property (measured); no `example_source` value means "none". So `vocab-draft` cannot learn which cards need a drafted example from the deck, and the marker cannot travel in it. | **yes** |
| R-03 | P1 | The intake's six answers cannot produce the required header: 7 of its 12 required values (`title`, `description`, `cards_per_page`, `primary_wordlist`, `license`, `dictionary_source`, `allow_agent_draft_examples`) are never asked. The last gates `vocab-draft`'s only text-authoring path, so its unstated default decides whether a no-example card can ever be completed. | decide |
| R-04 | P1 | G2's refused branch names an artefact that does not exist on refusal (the rank document), and offers a remedy (`--allow-flagged <index>`) whose index no artefact supplies. Two refusal classes with different remedies are collapsed into one route, and `disambiguate.py` exit 2 is unrouted. | decide |
| R-05 | P1 | `vocab-review` cannot route by ownership: nothing distinguishes a transcription error from a human edit, and the PRD says so ("fetch's transcription **or** draft's edit"). The rule at §5.5:252 is unimplementable from the artefacts the chain holds. | decide |
| R-06 | P1 | `render_duplex.py` exit 1 is five conditions; §5.4/§5.7 name three, and four of the five write no `fit_report.json` — which is the artefact the skill is told to quote. A print-block refusal (restyle) is routed to a skill that owns no print field. | decide |
| R-07 | P1 | The routing table puts "ordering" and "page fill" under `lint.py` exit 1. Both are warnings (measured), and the exit-3 row omits the third warning (`n_ascending`). A builder implements a branch that never fires and misses the one that does. | decide |
| R-08 | P1 | `lint.py --strict` exits 3 on every deck whose card count is not a multiple of `cards_per_page` — measured on the PRD's own 3-word k-2 walk — so §5.10 check 6's review step cannot pass as written, and the G4 acceptance it would need has no record. | decide |
| R-09 | P1 | US-009 and §5.6 say no skill authors text; §5.4 gives `vocab-draft` a synthetic-example writer. One of the version's central invariants is false by design, and its check-6 walk can include a card that violates it. | decide |
| R-10 | P2 | `approval_hash.py` prints the state **before** writing, so a successful `--re-approve` still prints `MISMATCH` on stdout and exits 0 (measured); and the two scripts name cards differently (`cards[0]` vs `card 1`). The skill that must parse this has no stated pattern or stream. | no |
| R-11 | P2 | "Copied field-for-field from the fetch document" is false: the fetch candidate has `definition.*` / `example.*` and no `provenance` object, so all nine deck fields are a rename and a re-nest. The mapping is mechanical but stated nowhere, in the one place US-009 depends on transcription. | no |
| R-12 | P2 | `vocab-core`'s handoff is described three ways: the chain table says it hands to "any" (§1:28), check 2 says it names none (§5.10:317), and US-008 says "each body names its next skill" (§4:120). | no |
| R-13 | P2 | §5.9 is genuinely the only budget mention in the document (verified), but the pipeline already filters examples by length at index-build time (4–15 words in the staged index) while dump examples run to 113 tokens. The seam is clean on paper, not in the product. | no |

**Counts: P0 × 2, P1 × 7, P2 × 4 (13 findings).**
**I would block on R-01 and R-02.** They are the two handshakes the lead named: the seal cannot be re-made,
and the no-example marker cannot be carried. Both are measured, not argued. R-03, R-04, R-06, R-07 and R-08
change the routing table this version exists to write, and are cheap now.

---

## R-01 — P0 — No edit can ever be re-sealed with the invocation the PRD gives

**Claim under attack.** §5.3:175 (step 3) — *"at the end of the last round, `approval_hash.py --write`"* —
and §5.4:218–220 — *"It seals **once**, after the final round: `approval_hash.py --write` stamps every null
card"*. §5.7:281 routes an `approval_hash.py` exit 1 to *"`vocab-draft`: a human re-approves the changed
card"*. Nowhere in the PRD does `--re-approve` appear.

**Measured**, on a real 3-card k-2 deck (validated clean, then sealed, then one definition edited):

| step | command | result |
|---|---|---|
| seal a fresh deck | `approval_hash.py deck.yaml --write` | exit **0**, three `stamped` lines on stderr |
| edit one definition, then review | `lint.py deck.yaml --strict` | exit **1** — `cards[0].approval_hash: does not match the card text (hash_mismatch)` |
| the PRD's seal, after the edit | `approval_hash.py deck.yaml --write` | exit **1** — `card 1: … MISMATCH`, **nothing written** |
| the invocation the PRD never names | `approval_hash.py deck.yaml --write --re-approve` | exit **0** — `card 1: re-approved <old> -> <new>` |

The code says exactly this: `approval_hash.py:363–364` returns 1 on any `MISMATCH` unless `--re-approve` was
passed, and `:367` builds the change list only after that point, so a null-stamp run can never clear a
mismatch. `--re-approve` without `--write` is a usage error (`:341–343`), so the flag only works in
combination — and the combination appears in no section of the PRD.

**Why it blocks.** The version's own routing sends work back to `vocab-draft` for a text change, twice:
G5 (PRD:249, §5.4:231–232) — a fit failure means the *definition* is too long, and the renderer will not
shrink it, so draft must shorten text; and §5.7:281 for a mismatch. In both cases draft edits a sealed card,
and then every documented path runs `--write`, which fails. §5.7:281 then routes *that* failure back to
draft, where the human "re-approves" by agreeing in conversation — which changes no byte, so the next
`--write` fails identically. The chain is a loop with a correct message and no exit. It is the single most
likely failure to meet in practice (a k-2 definition that will not fit is the normal case), which makes it
P0 even though the fix is one flag.

**What would fix it.** State both invocations and where they apply: the first seal is
`approval_hash.py --write`; a seal after any round that edited a previously sealed card is
`approval_hash.py --write --re-approve`, run only after G3's explicit sign-off on the *new* text. Add the
`--re-approve` invocation to §5.3 step 3, §5.4's draft contract, and the §5.7 exit-1 row, and say plainly that
the flag re-stamps without asking, so the gate is G3 and the skill must not run it before the human has seen
the changed card.

---

## R-02 — P0 — A card with no example cannot be represented between fetch and draft

**Claim under attack.** §5.4:199–202 — *"**resolved** — build the card: `definition` from
`selected.definition`, `example_sentence` from the candidate's example text (`needs_agent_draft: true` when
there is none)…"* — and §5.4:174–175, where `vocab-draft` *"write[s] agent-draft examples where the fallback
left none"*.

**Measured**, with decks built for the probe:

- `example_sentence: ''` → `validate.py` exit **1**: `cards[0].example_sentence: '' should be non-empty`.
- the same card carrying the fetch document's marker → `validate.py` exit **1**:
  `cards[0]: Additional properties are not allowed ('needs_agent_draft' was unexpected)`.
- `lint.py --allow-draft` on that card: exit **0** with only
  `warning: cards[0].provenance.example_source: agent_draft, not yet approved` — lint never checks that a
  card's text is non-empty, so a placeholder card sails past lint and is stopped only by `validate.py`.

Three facts collide here:

1. `needs_agent_draft` is a **fetch-document** field (`fetch_word.py:265`), and the deck card rejects it
   (`deck.schema.json:100–101`, `additionalProperties: false`). So the marker cannot travel in the deck.
2. The deck card requires a **non-empty** `example_sentence` (schema:139–143) and an `example_source` from a
   four-value enum with no "none" member (schema:184–188), plus a non-empty `example_license` (schema:193–197).
3. `vocab-fetch` writes the deck **once at the end** (§5.4:208–211) and `vocab-draft` runs afterwards
   (§5.3:174–175), so the deck must exist in the intermediate state.

There is therefore no schema-valid card for "resolved word, no example", and no field `vocab-draft` can read
to tell which cards need a drafted sentence. The PRD's parenthetical names a flag that dies at the moment the
deck is written.

**Why it blocks.** The chain's third step is defined by *where the fallback left none*, and the one artefact
that carries that fact is the deck. Without a stated convention, every builder invents one — and §6:344
("DO NOT put a decision in prose that a script already makes") and US-009 are the reason this version exists.
The only workable convention is visible in the measurements: write the card with `example_sentence: ""`,
`example_source: agent_draft`, `example_id: null`, `example_license` = the deck's `source_policy.license`,
drop the flag, and accept that the deck is schema-invalid until draft fills the sentence — the same
"not admissible to validate/lint" state §5.3:169–170 already allows for a header-only deck. That is a
coherent design; it is simply not in the document.

**What would fix it.** Specify the placeholder in §5.4's fetch contract (the four field values above), say
that a deck in this state is deliberately schema-invalid and that `validate.py` will name it until draft
fills it, and give `vocab-draft` the rule for finding those cards (`example_source: agent_draft` **and** an
empty `example_sentence`). If a placeholder text is preferred instead, it must be a named constant from the
product, not prose a skill composes — and it would be the first card text a script did not produce.

---

## R-03 — P1 — Six intake answers cannot produce the schema's header

**Claim under attack.** US-001 (PRD:113) — *"`vocab-new` asks six questions (band, words, page size, grid,
theme, type scale), writes a deck header and `words.txt`"* — and §5.4:191–192, *"It writes the deck header
exactly as the schema requires"*.

**Measured** against `deck.schema.json:8–15`, `:31–63` and `:65–93`: the header is twelve required values.

| header value | asked at intake? |
|---|---|
| `grade_band` | yes |
| `print.page_size`, `print.grid`, `print.type_scale`, `print.theme` | yes (four) |
| `title` | **no** |
| `description` | **no** |
| `print.cards_per_page` | **no** |
| `source_policy.primary_wordlist` | **no** |
| `source_policy.license` | **no** |
| `source_policy.dictionary_source` | **no** |
| `source_policy.allow_agent_draft_examples` | **no** |

Seven values are left to be invented. Two of them are load-bearing: `cards_per_page` sets `vocab-fetch`'s
week arithmetic (§5.4:208) and must be ≤ the grid's capacity (schema:5, invariant 2), and
`allow_agent_draft_examples` gates the only path by which `vocab-draft` may write a synthetic example
(§5.4:216–217). If it defaults to `false`, a card with no example (R-02) can never be completed, so the deck
can never be sealed — a whole chain stopping on a default no one chose. `source_policy.license` becomes every
`agent_draft` example's `example_license` (§5.4:217–218) and is enforced by `lint.py:215`, so a wrong guess is
not cosmetic.

**Why it matters.** US-001 is P0, and its acceptance is unachievable as written: no six answers produce a
schema-valid header. The builder will fill the gap by inference — the one thing the version forbids — and the
two inferences above change what the product does. `title` also happens to be the value v0.4.0's colophon
prints (the audited R-04 fix), so a default like "k-2" makes every deck's sheet indistinguishable.

**What would fix it.** Either add the answers (title; `cards_per_page`, defaulted to the grid's capacity and
stated; the four policy values with stated defaults for a Wiktionary-sourced deck and one real permission
question for agent-draft examples), or write a short "header defaults" table in §5.4 with the exact value
`vocab-new` writes for each of the seven. Either is one table; the silence is what a builder fills with taste.

---

## R-04 — P1 — G2 names a rank document that the refusal never produces, and an override whose index nothing supplies

**Claim under attack.** §5.4:203–205 — *"**refused** (exit 1, `Refusal`) — record the word, the rank
document's `excluded` reasons, and the document path; ask the human for a decision (drop it, or re-run
allowing one content-flagged candidate by index)"* — and §5.5:253–254 — *"The artefact that travels back is
the script's own output: the rank document for G2"*.

**Measured** in `disambiguate.py`:

- On refusal the script raises before it writes anything (`:486 raise Refusal(refusal_line(...))`), so the
  process emits **one stderr line** and exits 1 (`:665–667`). There is no rank document, and therefore no
  `excluded` list, on the refusal path. The rank document exists only when the ranker succeeds.
- There are **two distinct refusal classes with different remedies**, and they are two different messages
  (`refusal_line`, `:604–632`): a *validity* refusal — `no candidate carries a definition (form_of 2, stub 1);
  this entry is out of scope for a base-form common-word list` — where no override can help, because
  `eligible` respects `validity_eligible` (`:454–456`, `:480–484`); and a *content* refusal —
  `no candidate carries an unflagged definition (content:sexual 1); … out of scope for a school-band deck` —
  where `--allow-flagged <index>` is the remedy.
- The refusal names **counts, never indices** (`:613–617`, `:626–628`). `--allow-flagged` takes a candidate
  index (`:648–655`) and refuses anything that is out of range or was not content-flagged with a **UsageError,
  exit 2** (`:596–599`). §5.7's routing table has no row for `disambiguate.py` exit 2 at all (`:277` is its
  only disambiguate row).

So the human is asked to name an index that (a) no refusal line gives, (b) the fetch document does not
annotate — content flags are computed inside `disambiguate.py` from `data/content_flags.txt`, not carried in
the fetch candidate — and (c) the skill may not recompute without re-implementing the script's check
(§6:346). The only sanctioned procedure left is to guess and retry on exit 2.

**Why it matters.** G2 is one of the three human gates, and the owner's settled content rule (§1:56–57: *"an
override exists only per candidate index, per deck, by the human"*) is exactly the decision this branch is
supposed to expose. As written, G2's override is unusable and the gate has one option, drop.

**What would fix it.** In v0.5.0's scope (no script change): have `vocab-fetch` show the human the **fetch
document's candidate list with indices**, ask which candidate to force through, then run
`disambiguate.py --allow-flagged <chosen>`; state that an exit 2 means the chosen index was not content-flagged
and re-ask; and state that a *validity* refusal has no override — the word is dropped. Correct §5.4:203 and
§5.5:254 to say the travelling artefact is **the refusal line plus the fetch candidate list**, not the rank
document. If the index should come from the script instead, that is a `disambiguate.py` change and therefore
out of this version — say so.

---

## R-05 — P1 — Review's "ownership" routing cannot be decided from any artefact the chain holds

**Claim under attack.** §5.5:252 — *"A gate failure always re-enters the skill that owns the artefact — never
the one that noticed"* — with §5.4:222–223 (*"routes by path (a schema error in a card is `vocab-fetch`'s
transcription **or** `vocab-draft`'s edit)"*) and §5.7:278 (*"`vocab-fetch` if a card was never complete;
`vocab-draft` if an edit broke it"*).

**Measured.** The rule needs a fact no artefact carries: *was this card field transcribed or edited?*

- The deck is the only record, and both acts write the same field the same way.
- The seal cannot tell them apart either: `approval_hash.py` hashes whatever text is present, so a
  transcription error in `provenance.definition_url` and a human edit to the same field produce the same
  `MISMATCH` — measured above, R-01's table row 2.
- No skill records its edits, and §3:106–107 forbids a new file format (*"The chain adds no `.json`/`.yaml`
  shape of its own"*), so it could not record them if it wanted to.

The PRD itself concedes the ambiguity with "or" (§5.4:223). What remains is a decision the skill makes by
judgement — which §6:344 forbids in the abstract and US-009 forbids for card text.

**Why it matters.** This is the lead's first question in its sharpest form: the routing table names a *rule*
("the owner of the artefact") and supplies no *evidence* to apply it. A builder will implement a heuristic
(path prefix → skill) and it will be wrong whenever a human edits a provenance-adjacent field or fetch
transcribes a text field. The consequence is a misroute, and a misroute in this chain means a round of human
work in the wrong skill.

**What would fix it.** Route by **field class, not by history**: every `cards[i].provenance.*` error is
`vocab-fetch`'s (fetch is the only skill that writes provenance); every `cards[i]` text error
(`word`, `part_of_speech`, `definition`, `example_sentence`, `example_hash`) is `vocab-draft`'s (draft owns
the text after G3); and say that a card error whose cause cannot be attributed goes to draft, because draft is
where a human can see and fix it. That is decidable from the path alone, which is all `vocab-review` has.

---

## R-06 — P1 — Render's exit 1 is five conditions, not three, and four of them write no report to quote

**Claim under attack.** §5.7:282 — *"`render_duplex.py` exit 1 | Fit failure, missing font, no browser |
`vocab-draft` (fit) or the operator (font/browser)"* — and §5.4:231–232 — *"On **1** it quotes the failing
cards from `fit_report.json` (`n`, `overflow_px`) and returns to `vocab-draft`"*.

**Measured** in `render_duplex.py`, exit 1 is raised by:

| condition | where | `fit_report.json` written? |
|---|---|---|
| a card whose `approval_hash` is null | `:1088–1089` (`require_approved`) | **no** — it refuses before `out_dir.mkdir` (`:1104`) |
| a print block that cannot be laid out — including `cards_per_page` above the grid's capacity | `:264–283` (`read_layout`) | **no** |
| no Chromium resolvable | `:1111` (`resolve_browser`) | **no** |
| a face that did not load | run_print's `check_fonts` | **no** |
| the fit report's `pass: false` | `:1011` | yes |

Only the last is the branch §5.4:231 describes. For the other four, "it quotes the failing cards from
`fit_report.json`" has no file to read, and the routing table's three entries do not name the unapproved-card
refusal or the print-block refusal at all. The print-block one is reachable from the chain's own
`vocab-restyle`: changing `grid` to `2x2` while `cards_per_page` is 8 is exactly `:279–283`, and §5.7:282 would
route it to `vocab-draft`, which owns no `print` field — while `vocab-restyle` (§5.4:235), the skill that made
the change, is never named as a re-entry point for a render refusal.

**Why it matters.** A skill's instruction is only as good as the artefact it reads. The one the PRD names is
absent in four of five cases, and the misroute sends a print-block error to a skill that cannot fix it. Note
also that `:1104–1109` writes `<deck>.html` **before** the dark refusal raises, so a refused dark run does
leave a file on disk; the skill's exit-2 message should say what exists.

**What would fix it.** Give each exit-1 cause its own line and its artefact: unapproved card → `vocab-draft`
(the message names the card `n`); print block → `vocab-restyle`; font/browser → the operator; fit → `vocab-draft`
with `fit_report.json`. State that `vocab-render` may read the report **only** when it exists, and that the
stderr line is the artefact otherwise. Add `--preview` to the exit list: it exits 0 on an overflow by design
(`:1025`, `:1052`), so restyle's preview never gates.

---

## R-07 — P1 — Two of the three lint warnings are filed under exit 1

**Claim under attack.** §5.4:224–225 — *"distinguishes **exit 1** (errors: provenance, licence, seal,
ordering, page fill) from **exit 3** (warnings only: an unapproved `agent_draft` example, a week's cards not
filling its sheet)"* — repeated in §5.7:279–280 (*"`lint.py` exit 1 | Provenance, licence, seal, ordering or
page fill"*).

**Measured** in `lint.py`: "ordering" and "page fill" are **warnings and cannot produce exit 1**.

- `n` ordering: `lint.py:302–308` appends `{n} does not ascend after {previous} (n_ascending)` to `warnings`.
- page fill: `lint.py:241–264` builds `page_fill_warnings`, appended at `:317`.
- exit codes: `:358–361` — exit 1 only `if errors`; warnings alone give 0, or 3 under `--strict`.

So the exit-1 row lists two conditions that live in the other row, and the exit-3 row (which is otherwise
right) omits the third warning, `n_ascending`. The three warnings are, in fact: an unapproved `agent_draft`
example (`:310–316`), `n` not ascending, and a week's page fill.

**Why it matters.** This table is the routing contract — the thing this version writes. A builder reading
§5.7 implements an exit-1 branch for ordering and page fill that can never fire, and an exit-3 branch that
will silently mishandle `n_ascending` (the most likely warning after a manual renumber). The mistake is
invisible in testing because exit 3 is a warning path.

**What would fix it.** Move "ordering" and "page fill" to the exit-3 row, add `n_ascending` to it, and leave
exit 1 as exactly: provenance, licence, seal (`not approved` or `hash_mismatch`), duplicate `n`, and a
document that will not load.

---

## R-08 — P1 — Exit 3 is the chain's normal terminal state, the acceptance it needs is unrecorded, and check 6 trips it

**Claim under attack.** §5.5 G4 (PRD:248) — *"A fix re-enters `vocab-draft`; an acceptance re-runs review
without `--strict`"* — and §5.10 check 6 (PRD:321) — *"A three-word `k-2` deck through
`new → fetch → draft → review → render` on the real index, recorded in the proof"*.

**Measured** on the PRD's own specimen — a 3-card k-2 deck, `cards_per_page: 4`, validated clean and sealed:

```text
$ lint.py deck.yaml --strict
warning: week 1: 3 cards leave 1 empty slot(s) at cards_per_page=4 (page_fill)
exit 3
```

This is by construction, not an edge case. `vocab-fetch` assigns `week = floor((i-1)/cards_per_page)+1`
(§5.4:208), so every week holds exactly `cards_per_page` cards **except the last**, which holds
`N − k·cards_per_page`. Any deck whose card count is not an exact multiple — which is most decks, and
certainly a 3-word walk — ends review at exit 3.

Two consequences:

1. **Check 6 cannot pass as written.** The walk's review step exits 3; the PRD's metric row "The walk | A
   3-word k-2 deck reaches a PDF with `pass: true`" (§8:375) does not mention a G4 acceptance, and a proof
   that quietly accepts a warning is not the walk the document describes.
2. **"Record the acceptance" records nothing.** Re-running `lint.py` without `--strict` prints the same
   warning and exits 0. No file, no flag, no state changes. And because `vocab-restyle` re-enters review
   (§5.4:238), the acceptance is re-asked on every restyle — the chain cannot remember a decision it asked
   the human to make.

**Why it matters.** This is a gate that fires on the ordinary case, whose prescribed remedy ("fix") means
changing the card count, and whose alternative ("accept") leaves no trace. The user learns that the warning
is noise, which is exactly how a real gate stops being read.

**What would fix it.** Pick one: (a) make the partial last sheet an acknowledged normal state — e.g. lint
warns only when a *non-final* week is short, and §5.4's week arithmetic says so; or (b) keep the warning and
have the proof record the acceptance in the artefact that already exists (the proof's transcript of the review
output), with check 6 saying "review exits 3, accepted at G4, re-run without `--strict`, recorded in the
proof". Either way, §8:375's walk must state which.

---

## R-09 — P1 — The version's central invariant is false by design: one skill authors text

**Claim under attack.** US-009 (PRD:121) — *"Every card text, licence, sense and layout value on the path
comes from a script's output; the only YAML a skill writes is transcription, verified afterwards by
`validate.py`, `lint.py` and the seal"* — and §5.6:258–259 — *"The chain writes exactly three things as text:
the deck header, `words.txt`, and card fields transcribed from a script's JSON."*

**Measured.** §5.4:216–218 gives `vocab-draft` a text author: *"it … writes an agent-draft example only where
`needs_agent_draft` is true … such a sentence is `example_source: agent_draft`, `example_id: null`, and its
`example_license` is the deck's own `source_policy.license`."* A synthetic example sentence is authored
prose. It is not a script's output and it is not transcription. It is a **fourth** written text, and the
`agent_draft` enum value exists precisely to mark it as invented.

The acceptance then breaks in the other direction: §5.10 check 6's walk may include such a card (any word
whose fallback left no example), and the proof would show card text that US-009 says cannot exist.

**Why it matters.** The invariant is what stops a skill improvising definitions — the failure mode the whole
version is designed against. If it is stated absolutely and then broken by the design, the next reader
cannot tell which is authoritative, and the "no skill authors text" rule loses its force exactly where it
matters most (the sentence on the back of the card).

**What would fix it.** Restate US-009 and §5.6 to exactly three categories: (1) transcription, (2) the
header, (3) **one agent-authored sentence per card, only where the fallback left none, always marked
`example_source: agent_draft`, and always a G3 human sign-off**. Keep the absolute prohibition for
definitions and for any sense or layout value. Add the agent-draft case to check 6's expected record.

---

## R-10 — P2 — The seal's output is easy to misread, and the two scripts number cards differently

**Claim under attack.** §5.4:219–220 and §5.7:281, both of which expect the skill to *know* the seal's state
from the script's output.

**Measured.**

- `approval_hash.py` prints, per card, the state **found before anything is written**
  (`:38–41`, `:360–361`). A successful re-seal therefore prints `card 1: <new-hex> MISMATCH` on stdout and
  `card 1: re-approved <old> -> <new>` on stderr, then exits **0** — measured. A skill that scans stdout for
  `MISMATCH` reads a success as a failure; a skill that scans stderr finds nothing on a clean first seal
  (the `stamped` lines only appear with `--write`).
- The two scripts name the same card differently: `validate.py`/`lint.py` paths are 0-based
  (`cards[0].approval_hash`), while `approval_hash.py` says `card 1` (1-based, `:43–45`). §5.4:222 says
  review reports paths verbatim, so a report will contain both spellings for one card.

**Why it matters.** The chain's "transcribe, never interpret" rule depends on the skill reading output
correctly, and the one status word a human will see in a failed re-seal is the same word a successful one
prints.

**What would fix it.** State the parsing contract in the draft contract: read the **exit code** for the
verdict; read stderr's `stamped`/`re-approved` lines for what changed; never treat stdout's status word as
the result. And say that `cards[i]` is the 0-based path while `card N` is the 1-based position, so the skill
translates (`i + 1`) when it reports to the human.

---

## R-11 — P2 — "Copied field-for-field" is not what the fetch document contains

**Claim under attack.** US-002 (PRD:114) — *"copying `definition.*` and `example.*` from the rank document's
`selected` candidate"* — and §5.4:200–202 / §5.6:264–266 — *"the nine provenance fields copied
field-for-field from the fetch document"*.

**Measured.** The fetch candidate has no `provenance` object and no field named `definition_source`; it has
`definition: {text, source, dump_date, url, license, attribution}` and
`example: {text, source, id, license, attribution, modified, modifications}` or `null`
(`fetch_word.py:245–266`). The deck's nine provenance fields are a **rename and a re-nest**:

| deck `provenance` | fetch source |
|---|---|
| `definition_source` / `_dump_date` / `_url` / `_license` | `candidate.definition.source` / `.dump_date` / `.url` / `.license` |
| `example_source` / `example_id` / `example_license` | `candidate.example.source` / `.id` / `.license` |
| `modified` / `modifications` | `candidate.example.modified` / `.modifications` (pinned to `false`/`""` by §5.4:201–202) |

The mapping is mechanical — prefix the object — which is why it is a P2 and not worse. But it is the one
transcription the version's US-009 claim rests on, it drops `attribution`, and the PRD's phrase describes a
copy that cannot be performed literally.

**What would fix it.** Replace "field-for-field" with the nine-row table above (or its rule: `definition.*`
→ `definition_*`, `example.*` → `example_*`, `modified`/`modifications` from the example record). One table,
and the builder no longer infers the shape of a card from two documents.

---

## R-12 — P2 — `vocab-core`'s handoff is described three ways

**Claim under attack.** Three sentences:

- §1:28 (chain table) — `vocab-core` *"Hands to: **any**"*.
- §5.10:317 (check 2) — *"`vocab-core` names **none** and says it is not a step"*.
- US-008 (PRD:120) — *"each body names its next skill"* — which, read plainly, includes `vocab-core`.

**Measured.** These cannot all be true, and check 1 in the same table asserts each file's frontmatter is
well-formed while check 2 asserts the opposite handoff rule for one file. The intent is clear ("a reference,
never invoked", §5.4:183), but the table row "any" is the one a reader sees first.

**Why it matters.** It is a one-word contradiction in the version's acceptance table — cheap to fix, and
cheap for a builder to resolve the wrong way (giving `vocab-core` a successor, or omitting the statement
that it is not a step).

**What would fix it.** Make §1:28 say *"the user's choice"*, and make US-008 say *"each of the six step
skills names exactly one successor; `vocab-core` names none and says why"*.

---

## R-13 — P2 — The budget seam is clean on paper and not in the pipeline

**Claim under attack.** §5.9:295–296 — *"A shared definition/example length budget for cards was raised by
the owner and has not been given a version. This section is the only place in this plan that mentions it."*
— and §5.9:303–304, *"No other section of this plan references it."*

**Measured.** The document's claim holds. A full sweep for length language finds five hits, and every one is
the section itself or the refusal that it is not a length gate:

| line | text | classification |
|---|---|---|
| 147, 306 | the ranker's `EXAMPLE_TOKENS = (4, 18)` window | scoring, named as not a filter; §5.9:306 says it stays |
| 149 | "a card whose example is longer still ranks and still prints if it fits" | explicit no-gate statement |
| 232, 287 | "cannot shorten a definition by shrinking type" | a refusal about type, not length |

So the two-way seam is intact: no section implies a limit, and deleting §5.9 leaves nothing behind. That part
is well done.

What is not clean is the pipeline underneath it. The plan says no length rule exists, but
`index_kaikki.py` filters examples by word count at build time (`--min-example-words` /
`--max-example-words`, `:1098`, `:1129`), and the staged index records `max_example_words: 15` — measured: all
433,137 supplement examples are ≤ 15 tokens. Wiktionary's own examples are **not** filtered: 25,641 dump
example strings run to 113 tokens, 1,612 of them inside the ranker's 16–18 band. So the product already has
an example-length budget that applies to two of its three example sources, and the plan does not know about
it.

**Why it matters.** If the owner later assigns a "definition/example length budget", the example half will be
written into `lint.py` while an index-build filter of a different number is already dropping sentences before
the linter ever sees them — two budgets, one invisible. The seam's discipline is right; the inventory it is
drawn on is incomplete.

**What would fix it.** Add one sentence to §5.9's "unrelated" paragraph: the index build already bounds
supplement examples to 4–15 words from index metadata, dump examples are unbounded (max 113 in the staged
index), and any future budget must say which of the three sources it governs. It changes no constant and
keeps the decision unassigned.

---

## Positive verifications (not findings)

1. **§5.1's exit-code table is correct** — checked against each script's `main`, not its `--help`:
   `fetch_word.py` 0 (including `found: false`), 1, 2 (`:357–365`); `disambiguate.py` 0/1/2
   (`:665–673`); `validate.py` 0/1 and argparse's 2; `lint.py` 0/1/3/2 (`:358–361`); `approval_hash.py`
   0/1/2 (`:328–377`); `render_duplex.py` 0/1/2 (`:1011`, `:1041–1052`, `:1136–1143`). The errors are in how
   §5.4/§5.7 *interpret* the codes (R-06, R-07), not in the table.
2. **The licence strings the chain will transcribe are lint-clean.** The staged index's `sources` rows carry
   `CC-BY-SA-4.0` (kaikki), `CC0-1.0` (tatoeba) and `CC-BY-4.0` (oewn) — the exact SPDX forms
   `lint.py:95–101` requires, compared case- and whitespace-insensitively (`:160–164`). A deck built from this
   index does not trip the licence rule.
3. **`--allow-flagged` really is per candidate index and repeatable** (`:648–655`), and the refusal really
   does precede any output — the mechanism exists; only its inputs are unreachable (R-04).
4. **`--preview` exits 0 on an overflow by design** (`render_duplex.py:1025`, `:1052`), so `vocab-restyle`'s
   preview never stops the chain, and the full render's fit gate is the only gate. That matches §5.4:237.
5. **The dark refusal is exit 2 with one line**, and the renderer writes `<deck>.html` before refusing
   (`:1104–1109`) — so "screen-only" still leaves a viewable artefact, as §1:52–53 intends.
6. **`fetch_word.py`'s `found: false` is exit 0 with a well-formed document** (`:319`, `:370–373`), so
   `vocab-fetch` can distinguish "not found" from "refused" without parsing stderr — provided it checks
   `found` before calling the ranker, which `disambiguate.py:343–344` enforces by refusing a `found: false`
   document.
7. **The example window is real and reachable.** `EXAMPLE_TOKENS = (4, 18)` (`disambiguate.py:51`) is applied
   to examples the index actually holds: 1,612 dump examples fall inside 16–18 tokens, 877 exceed 18, and the
   maximum is 113. §5.1:147–149's "scoring, not a filter" is accurate.
8. **`validate.py` owns exactly the shape and the four invariants**, and both the seal and the linter load it
   through one shared loader function (`approval_hash.py:147–149`, `lint.py:144–149`), so §2:77's "the frozen
   deck schema and its four invariants" has one implementation, not three.
9. **The ledger claim is honest**: 14 nodes, and `impact` over the seven `SKILL.md` paths returns
   `nodes: []` with all seven unmapped — the chain adds one node and edits none.

---

## What I would block on

**Block: R-01 and R-02.** Both are handshakes the PRD treats as solved and both are measured to fail.
R-01 means the chain cannot complete its second pass through draft, and the fit gate — the product's most
common failure — routes straight into it. R-02 means the deck cannot represent the state that step 2 is
supposed to hand to step 3, so `vocab-draft`'s central act ("write an agent-draft example where the fallback
left none") has no trigger it can read. Neither needs a script change; both need a paragraph in the PRD.

**Resolve in the same pass:** R-03 (the header values are the input to everything downstream),
R-04 and R-05 (they are the routing contract, which is what this version ships), R-06 and R-07 (the same
table, and both are one edit), and R-08 (the version's only end-to-end proof trips it).

**Do not block on:** R-09–R-13. Each is a sentence or a table; R-13's seam is otherwise well drawn.

---

## Reproduction

```text
# the probe decks and every measurement above
/tmp/vc5/deck.yaml          # 3 cards, k-2, 2x2, cards_per_page 4, all hashes null
/tmp/vc5/noexample.yaml     # one card, example_sentence: ''
/tmp/vc5/flagged.yaml       # the same card carrying needs_agent_draft

P=/Users/graypouponmustard/PROJECTS/VocabCard/.venv/bin/python
S=/Users/graypouponmustard/PROJECTS/VocabCard/plugins/vocabcard/skills/vocab-core/scripts

$P $S/validate.py /tmp/vc5/deck.yaml                       # rc 0
$P $S/approval_hash.py /tmp/vc5/deck.yaml --write          # rc 0, three stamps
$P $S/lint.py /tmp/vc5/deck.yaml --strict                  # rc 3, page_fill   (R-08)
# edit one definition, then:
$P $S/lint.py /tmp/vc5/deck.yaml --strict                  # rc 1, hash_mismatch
$P $S/approval_hash.py /tmp/vc5/deck.yaml --write          # rc 1, nothing written (R-01)
$P $S/approval_hash.py /tmp/vc5/deck.yaml --write --re-approve   # rc 0 (R-01, R-10)
$P $S/validate.py /tmp/vc5/noexample.yaml                  # rc 1, example_sentence ''     (R-02)
$P $S/validate.py /tmp/vc5/flagged.yaml                    # rc 1, additionalProperties    (R-02)
$P $S/lint.py /tmp/vc5/noexample.yaml --allow-draft        # rc 0, warnings only            (R-02)

python3 - <<'PY'   # the index's licence strings and example lengths (R-13, positive 2)
import sqlite3, json, re
c = sqlite3.connect('file:.cache/index.sqlite?mode=ro', uri=True)
print(list(c.execute("select source, license from sources")))
rows = c.execute("select examples_json from senses").fetchall()
PY

python3 .agents/scripts/hyper_ledger.py show
python3 .agents/scripts/hyper_ledger.py impact --files <the seven SKILL.md paths>
```

## Limits of this pass

- **The seven `SKILL.md` files do not exist yet**, so this attacks the contract, not a chain. Every routing
  finding is a prediction about prose that will be written.
- **The probe deck is mine**, built to the schema and lint's rules, not a v0.6.0 starter deck. It is a
  three-card k-2 deck because §5.10 check 6 specifies exactly that, and its page-fill warning is the point of
  R-08 rather than an artefact of my construction.
- **I did not run a full render.** The renderer's exit-1 causes are read from `main`, `render`,
  `read_layout`, `require_approved` and `resolve_browser`, not observed end-to-end; v0.4.0's audit already
  covers the renderer's own behaviour.
- **The content-flag path is untested end-to-end.** R-04's claim that no artefact supplies an override index
  is a reading of `disambiguate.py`'s output surface; I did not stage a refused word and inspect the line by
  running it. The counts-not-indices shape is in `refusal_line` (`:604–632`) and is unambiguous.
- **The `--re-approve` reading of "human re-approves"** is the PRD's, not the script's: the flag re-stamps
  without asking anything. My finding is that the PRD's routing cannot be executed, not that the script is
  wrong.
- I did not read `spec/archive/` or `tests/candidate_outputs/`, and I changed no file but this report.
