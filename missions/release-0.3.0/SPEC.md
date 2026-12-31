---
id: OPR.0.3.0
mission: release-0.3.0
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope mission create)"
created: "2026-12-31"
intent: "Select one candidate sense per word by a documented, deterministic procedure that routes by grade band, lint an approved deck for provenance, licence, ordering and hash integrity, and stamp a tamper-evident SHA-256 approval seal over the ten card fields that decide what is rendered."
depends_on: []
hacf_schema: 1
hacf_type: SuperPRD
hacf_status: compiled
node_id: null
lore_refs: []
hacf_source: {draft: spec/active/Draft_PRD.md}
---

# SuperPRD: v0.3.0 — Deterministic Sense Selection, Deck Linter & Approval Seal

## Intent

Select one candidate sense per word by a documented, deterministic procedure that routes by grade band, lint an approved deck for provenance, licence, ordering and hash integrity, and stamp a tamper-evident SHA-256 approval seal over the ten card fields that decide what is rendered.

## 1. Introduction & Goals

**Problem.** v0.1.0 validates a deck's shape; v0.2.0 supplies candidate senses with complete provenance, in document order, and refuses to claim any one of them is right. Three things are still missing:

1. **A choice.** A word like *plant* has an organism sense and a factory sense. For k-2 the organism is the only usable one. Nothing today decides, so a builder picks by position and a K-2 deck can teach the wrong meaning.
2. **A gate.** A deck can pass `validate.py` with `definition_source: "   "`, with an `example_license` that contradicts its `example_source`, or with an `approval_hash` that no longer matches the text it approves. Provenance completeness and licence correctness are semantic claims the JSON Schema cannot make.
3. **A seal.** "Approved" has no teeth. A one-character edit to a signed-off definition is invisible.

**Solution (v0.3.0).** Three scripts, three test modules, one attribution line, and no schema change:

1. `disambiguate.py` reads one `vocabcard.fetch/v1` document and selects one candidate for a grade band by a documented integer score and a total tie-break. Same document, same band, same answer — no clock, no randomness, no model.
2. `approval_hash.py` computes the canonical SHA-256 over the ten card fields that decide what a printed card says and credits, so approval is a fingerprint rather than a checkbox.
3. `lint.py` runs after schema validation and asks the questions neither the schema nor the validator asks: is the provenance actually filled, does each licence and each id match the source it is attached to, does every approved card still hash to its approval, is `n` unique and ascending, and does each week's card count fill its sheets.

**What v0.3.0 claims, and what it does not — read this first.** The selection carries one grade-oriented scoring term, **sense dominance**, added by the replan the owner chose (**B**, R-29) and derived only from fields the fetch document already carries: `sense_position` (the dump's position of the sense within its own part of speech and etymology) and `pos_dominance` (whether the candidate's part of speech has the most eligible candidates for this word). It is a **commonness proxy**, not a reading-level or age-of-acquisition model: common senses are the ones a learner meets first, so the primary sense of the word's most-developed part of speech is the best default the index can support. Measured on the real *plant* document (2026-12-31) the organism sense scores **40**, the factory **30** and the verb **20**, so the organism wins on score with `selected.margin: 10` and `selected.tie: false`; reversing the `candidates` array leaves that pick, score and margin unchanged. Under the pre-replan contract the example term scored the same document **10/10/0** — the verb's example reads "planted", not the token "plant" — so the top two tied at 10 and the organism won on document order (`tie: true`, `margin: 0`); that is the outcome this replan replaces, and it is the fact the earlier mission text and US1 once misstated as "all three score 10". The term is not a grade model: it does not measure definition readability, concreteness or curriculum fit, and it can prefer a dominant part of speech's primary sense over a teacher's choice (measured on *right*, where the four adverb senses outnumber the one adjective and "Correctly." scores 40 against "correct" at 30). On the staged index it gives a unique top score for 56.75% of multi-sense words (6,740 of 11,877) and ties for the rest; a tie is recorded, never hidden. No norm table ships and none is read (the owner answered **A**), so `sense_dominance` is the only grade-oriented scoring term and edition, exclusion and the eligible set `pos_dominance` counts are the band-dependent inputs. The product remains the **record**: the rank document names the pick, every component, the margin, whether the pick was a tie, which candidates were excluded and why, which edition was read, and the token window that scored the example. When the tool cannot separate two senses it says so, and the human decides.

**The value loop.** A deck build runs `fetch_word.py` per word → `disambiguate.py` names one sense for that band and prints the integers behind it → v0.5.0 copies the selected sense's text and provenance into `cards[i]` → a human edits the wording and runs `approval_hash.py --write` to seal the approved card → `lint.py` refuses the deck if a seal is broken, a provenance hole remains, or a licence or id contradicts its source. v0.4.0 then prints what the linter cleared.

**Deliberate absence.** v0.3.0 ranks, lints and hashes. It renders nothing, writes no skill, drafts no text, and reads no third-party dataset. It does not replace `validate.py`.

**Owner decisions carried into this mission.** The norm-table question was answered **A** — deterministic fallback only, no table ships or is read — on row `qitem-20261231174217-03163abba60a9a73`, relayed in `qitem-20261231174409-1c7bb58b46f71392`. The ranker question was answered **B** — *"replan slice 03 and add a real signal now"* — on row `qitem-20261231175626-35f48204c4aedb3e`, executed as R-29 through replan row `qitem-20261231175831-77f3dde0`. Four standing decisions reach this mission from the lead: (1) the Python floor is **3.10** (ADR-0005 canonical) with **3.12** also supported, and the stale "3.9" lines are owed paperwork (§5.13); (2) **Brysbaert 2014 and SUBTLEX-US are dropped** — off the roadmap and out of the accepted signal set, because their licence could not be established — leaving **Kuperman 2012 AoA** opt-in and unbuilt; (3) fonts are settled for v0.4.0 and the physical print test is the owner's, neither changing v0.3.0; (4) automatic tagging on pass is the lead's step, not this mission's. No decision in this mission depends on a re-opened question.

### 1.1 Measured baseline taken for this resolve

All read-only, 2026-12-31, against `.cache/index.sqlite` (83,456,000 B) and the frozen v0.2.0 code. The red team deliberately did not read the index; this resolve did, because R-01 cannot be decided without it.

| Measurement | Command | Result |
|---|---|---|
| Gloss storage | `json_array(values, str)` at `index_kaikki.py:424-431`; the fetch-side filter at `fetch_word.py:234` | `glosses_json` is a JSON array of strings only: a nested sub-gloss cannot survive either filter |
| Gloss-array length over the index | `sqlite3 … "SELECT json_array_length(glosses_json), count(*) FROM senses GROUP BY 1"` | 1 → **73,112**; 2 → **92**; no other length; 73,204 senses, 73,296 entries, 0 non-arrays |
| Editions in the index | `SELECT source_edition, count(*) … GROUP BY 1` | **simple-enwiktionary only** (73,204). No full-edition senses are staged, so every edition-mismatch case is a fixture case |
| Tag vocabulary | `SELECT t.value, count(*) … json_each(tags_json)` | 579 senses tagged; 32 distinct values (US, UK, singular, plural, Australia, British…) |
| The six excluded tags | `SELECT t.value … WHERE lower(trim(t.value)) IN ('obsolete','archaic','rare','vulgar','slang','dialectal')` | **no rows** — the exclusion rule fires zero times on this index (N-01) |
| *plant*, k-2, real document | `fetch_word.py --db .cache/index.sqlite --word plant` | 3 candidates; all `glosses` length 1, `tags: []`; examples 6, 7 and 14 words; the 14-word one reads "I planted…" and `planted` is not the token `plant` |
| Sense order within a POS | read-only sample of `plant`, `run`, `play`, `light`, `water`, `book`, `jump`, `watch`, `bat`, `spring`, `right`, `can`, `fly` | the first `sense_index` of each part of speech carries the entry's primary sense (organism, metal container, insect, season…), and the per-POS sense counts order the word's parts of speech: `plant` noun 2 / verb 1, `can` verb 7 / noun 1, `play` verb 2 / noun 1, `run` 4 / 4 |
| The grade term on the real *plant* document | the replan's score applied to the fetched document | `example` 10/10/0, `sense_position` 20/10/20, `pos_dominance` 10/10/0 → **40/30/20**; organism selected, `margin: 10`, `tie: false`; the organism is the noun's `sense_index: 0` and the noun group outnumbers the verb group 2:1 |
| The counterfactual | the same *plant* document with its `candidates` array reversed | the same organism sense selected at `candidate_index: 2`, `score: 40`, `margin: 10`, `tie: false` — the pick, score and margin are order-independent |
| The term's separation over the index | read-only computation of `example + sense_position + pos_dominance` over all 11,877 multi-sense words | unique top score **6,740 (56.75%)**; top score tied **5,137 (43.25%)** (tie sizes 2/3/4/5); top margins 0 (5,137), 10 (5,960), 20 (780) |
| The term's measured weakness | the same computation, inspected at `right` | the adverb group (4 senses) outnumbers the adjective (1), so `pos_dominance` selects the adverb "Correctly." (40) over the adjective "correct" (30); the document states this limit |

The *plant* row is the acceptance case, in three contracts. Under the draft's score the candidates scored 30/30/20 and the organism won by document order with no marker. Under the pre-replan mission's score the example term gave **10/10/0** — the verb's example reads "planted", not the token "plant" — so the top two tied at 10 and the organism won on document order, recorded as `tie: true`, `margin: 0`. Under this replan's score they are **40/30/20**, the organism wins on score with `margin: 10`, `tie: false`, and reversing the array does not change the pick. The first two selected candidate 0 without a grade reason; the third selects it for one.

## 2. Confidence Mandate

**Confidence in this plan: 10 of 10.** Every one of the report's 28 findings has a decision in §5.12, grouped into eleven trade-offs; the replan adds **R-29** on the owner's answer; the Blocker was decided by measurement rather than by argument; both owner questions are answered and quoted; and nothing is left written to be "valid under every answer".

What the 10 does **not** buy, stated so nobody reads it as more: the grade term is a **commonness proxy** (§1), not a reading-level or age-of-acquisition model, and the slice says so. It separates the real *plant* cases by score and survives reordering, but it ties 43.25% of the staged index's multi-sense words and can prefer a dominant part of speech's primary sense over a teacher's choice (measured on *right*). Whether the chosen sense reads well to a teacher is measured by the proof's recorded documents and claimed nowhere. That is a product limitation now fixed in the contract, not an uncertainty in it.

Settled and sourced — not reopened: Python **3.10** floor and 3.12 also supported (ADR-0005; `pyproject.toml` `requires-python = ">=3.10"`); `uv` + committed `uv.lock`; every gate through `uv run`; the frozen deck schema and its four invariants; the licence set (code MIT, Wiktionary text CC-BY-SA 4.0, Tatoeba CC0-1.0, OEWN CC-BY-4.0 with two-party attribution); the v0.2.0 fetch document shape; the kaikki dump cleared CC-BY-SA-4.0 by provenance; 33 PROPOSED lore nodes, none CANON, none binding.

## 3. Scope

### In scope — v0.3.0 only

- `plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py`
- `plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py`
- `plugins/vocabcard/skills/vocab-core/scripts/lint.py`
- `tests/test_disambiguate.py`, `tests/test_approval_hash.py`, `tests/test_lint.py`
- One line in `DATA_ATTRIBUTION.md` recording the dropped Brysbaert 2014 and SUBTLEX-US signals and why (owner standing decision 2)
- New ledger nodes for the three modules, added by execute through `hyper_ledger.py`

No other product file. No edit to `pyproject.toml`, `.gitignore`, `deck.schema.json`, `validate.py`, `index_kaikki.py` or `fetch_word.py` is required: `testpaths = ["tests"]` already collects the new modules, and every dependency (`ruamel.yaml`, `jsonschema`, `hashlib`, `re`, `json`, `unicodedata`) is already present or is stdlib.

### Out of scope

- **Any norm table, read or shipped.** The owner answered A. Kuperman 2012 AoA is the only remaining gated extension point and v0.3.0 adds no flag for it; **Brysbaert 2014 concreteness and SUBTLEX-US dominance are dropped from the roadmap and from the document shape** (standing decision 2).
- **Rendering, fonts, PDFs, fit reports** — v0.4.0. Fonts (Atkinson Hyperlegible fronts, Source Serif 4 backs, both OFL) and the physical print test are settled and are the owner's.
- **The skill chain** — v0.5.0.
- **Starter decks** — v0.6.0.
- **Any schema change.** v0.3.0 adds no field, no enum and no invariant. The seal's widening (§5.5) changes what is hashed, not the schema, and leaves the schema's prose description of `approval_hash` imprecise — an owed paperwork item (§5.13).
- **A second definition source**, and author-written definitions: in v0.3.0 every definition is Wiktionary-derived.
- **Writing card text.** `disambiguate.py` selects; it never rewrites a definition or an example.
- **Queue, roadmap or release tagging** — automatic on pass, and the lead's step.

## 4. User Stories (Atomic)

- **US1 — The pick is visible, not merely made.** As a deck builder, I want the grade-routed selection made deterministically and its basis printed, so a K-2 *plant* is a living thing and I can see whether the tool actually chose it. **Acceptance:** `disambiguate.py --fetch <the real *plant* document> --grade-band k-2` exits 0, selects the organism sense (`pos: noun`, `sense_index: 0`), and records `selected.score: 40`, `selected.margin: 10`, `selected.tie: false` with `components` `example: 10`, `sense_position: 20`, `pos_dominance: 10`; the other two record 30 (factory) and 20 (verb), so the top two are **10/10/0 on the example term** and the grade term is what separates them; reversing the `candidates` array selects the same organism sense with the same score and margin. **P0.**
- **US2 — Same input, same bytes.** As a maintainer, I want the same document to rank the same way. **Acceptance:** two runs on one document, and one run on a copy whose JSON **keys** are reordered, produce byte-identical stdout *and* stderr; `tie_break` is `input_order`. Reordering the `candidates` **array** is a different document by design: it changes every `candidate_index` and can change the selection *only through the final documented tie-break* — on the real *plant* document the score is strictly higher, so the reversed array selects the same sense with the same score and margin. **P0.**
- **US3 — A wrong edition is visible.** As a reviewer, I want a document from the wrong dictionary edition to be named. **Acceptance:** a k-2 rank over a document whose `index.edition` is `enwiktionary` reports `edition.matches: false` and one stderr line, exit 0; with `--strict-edition`, exit 1; a candidate whose own `edition` differs from `index.edition` also makes `edition.matches` false and is named in `edition.mismatched_candidates`. **P1.**
- **US4 — An approved card's text and credits are tamper-evident.** As a reviewer, I want the approved wording and the attribution it prints to be sealed together. **Acceptance:** editing one character that survives NFC of an approved definition makes `lint.py` exit 1 naming the card and `hash_mismatch`; the digest is 64 lowercase hex over the ten named fields (§5.5); an NFD respelling of the same text does not change it. **P0.**
- **US5 — Provenance and licences are checked, not merely present.** As a reviewer, I want contradictions caught. **Acceptance:** a whitespace-only `definition_source`, a `tatoeba-cc0` example licensed `CC-BY-4.0`, an `example_id` that contradicts its `example_source`, and an `agent_draft` example whose licence is not the deck's `source_policy.license` each exit 1 with one named diagnostic. **P0.**
- **US6 — A draft deck lints unapproved.** As a deck author, I want to lint before sign-off. **Acceptance:** `lint.py --allow-draft` accepts null approval hashes and exits 0 when nothing else is wrong; without the flag each null is an error. **P0.**
- **US7 — Page arithmetic and ordering are honest before a print.** As a maintainer, I want the sheet arithmetic right. **Acceptance:** each teaching **week** whose card count is not a multiple of `print.cards_per_page` draws one warning naming the week and the orphan slots; `--strict` makes a warnings-only run exit **3**, distinct from 1 for errors; a non-ascending `n` warns and does not fail. **P1.**
- **US8 — Nothing third-party read, and determinism proved structurally.** As the person, I want no dataset or clock touched on my behalf. **Acceptance:** with no table flag the rank document records `tables.aoa: "unavailable"`; a structural test walks the AST of **all three** scripts and asserts no network, clock or randomness import at module level *or* nested in a function, and no `os.environ`/`os.getenv` access; the same document ranked under Python 3.10 and 3.12 produces byte-identical stdout, recorded by the proof, and a divergence halts rather than passes. **P0.**
- **US9 — Know when the tool could not decide.** As a reviewer, I want a tie to be loud. **Acceptance:** when two or more eligible candidates share the top score, `selected.tie` is true, `selected.margin` is 0, and one stderr line names the tied candidate indexes; when the top score is unique, `selected.tie` is false and the margin is the gap to the runner-up. **P0.**

## 5. Technical Specifications

### 5.1 Starting point (measured)

- **Base commit:** `a03b292` (`release: v0.2.0`), the tagged v0.2.0 release.
- **Ledger, corrected against `spec/compiled/architecture.yml` (R-28):** nine nodes. `vocabcard` (`:5`) and `plugin_manifests` (`:19`) are **`dirty`**; `deck_schema` (`:37`) and `deck_validator` (`:59`) are `needs_review`; `project_dependencies`, `reuse_licensing`, `lexical_index` and `word_lookup` are `clean`; `lexical_contract_tests` is `dirty` and carries no `files:` entry. The draft's §5.1 said all four were `needs_review`; it was wrong on two.
- **Blast radius, measured for this version:** `python3 .agents/scripts/hyper_ledger.py impact --files plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py,plugins/vocabcard/skills/vocab-core/scripts/lint.py,plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py,tests/test_disambiguate.py,tests/test_lint.py,tests/test_approval_hash.py` → `nodes: []`, `blast_radius: []`, `unmapped:` all six paths. Every v0.3.0 script and test file is new. `DATA_ATTRIBUTION.md` is **not** new and maps to `reuse_licensing`, so slice 04 carries that node's review.
- **Code-graph backend:** `none`, so the blast radius above is the authoritative measurement, not a graph traversal.
- **Gate mode:** `interactive`. No owner question is open.
- **What exists to build on:** `fetch_word.py`'s `vocabcard.fetch/v1` document; `validate.py`'s pinned loader (`YAML(typ="safe", pure=True)`, version 1.2, duplicate keys refused, 1 MiB and 1000-alias caps) and its one-line error style; `deck.schema.json`; the 60-case suite in `tests/test_fetch_word.py`; the staged index described in §1.1.

### 5.2 File inventory (exactly what v0.3.0 creates or edits)

| Path | Purpose |
|---|---|
| `plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py` | Selects one candidate for a grade band (§5.3, §5.4) |
| `plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py` | Canonical SHA-256 over ten card fields; prints or stamps (§5.5) |
| `plugins/vocabcard/skills/vocab-core/scripts/lint.py` | Provenance, licence, id pairing, hash, ordering and per-week page arithmetic (§5.7) |
| `tests/test_disambiguate.py` | Selection contract, inline fixtures only (§5.8) |
| `tests/test_approval_hash.py` | Canonical form, stamping, verification (§5.8) |
| `tests/test_lint.py` | Lint rules, the one-character edit and the cross-module round trip (§5.8) |
| `DATA_ATTRIBUTION.md` | One line: Brysbaert 2014 and SUBTLEX-US dropped, licence not established; Kuperman AoA only remaining gated signal |

`tests/fixtures/` and `tests/candidate_outputs/` stay untouched. No other file changes.

### 5.3 `disambiguate.py` contract

```
python3 plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py \
    --fetch <vocabcard.fetch.json|-> --grade-band <k-2|3-5|6-8|9-12|college|gre|custom> \
    [--strict-edition]
```

- **Input, not a query.** The document is read from a path or `-`. **stdin is read as bytes and decoded UTF-8 strictly (R-22):** invalid bytes exit 1 with one line, never mojibake. The script never opens SQLite and imports no database or network module, so ranking is reproducible from a saved file and testable without an index.
- **Preconditions, each exiting 1 with one stderr line and no stdout:** not valid UTF-8; not valid JSON; `schema != "vocabcard.fetch/v1"`; `found` is not `true`; `candidates` is empty; or a candidate whose `sense_index` is not a non-negative integer or whose `pos` is not a non-empty string (the two fields the grade term reads). `--grade-band` outside the seven values, or an unreadable path, exits 2 (usage).
- **Edition routing is a precondition, not a score.** One index holds one kaikki edition (`ADR-0022`), so every candidate in a document shares one. The script compares `index.edition` **and every candidate's own `edition`** (R-21) with the band's expected edition — `k-2`, `3-5` expect `simple-enwiktionary`; `6-8`, `9-12`, `college`, `gre` expect `enwiktionary`; `custom` expects nothing. `edition.matches` is true only when `index.edition` equals the expectation **and** no candidate carries a different edition; the document records `edition.expected`, `edition.actual`, `edition.matches` and `edition.mismatched_candidates` (candidate indexes, ascending, `[]` when none). A mismatch writes one stderr line and continues; `--strict-edition` makes it exit 1. Rationale: the mismatch is a wrong-index fact the ranker cannot fix, and failing by default would block a deck over a defect the caller must fix by rebuilding the index.
- **Tag exclusion.** For `k-2`, `3-5`, `6-8` and `9-12` a candidate is ineligible when any of its tags, case-folded, is exactly one of `{obsolete, archaic, rare, vulgar, slang, dialectal}`. Exact whole-tag match, no substring or token containment: a qualified tag such as `Internet slang` is not a match. For `college`, `gre` and `custom` nothing is excluded and the document records `exclusion` as `{"applied": false, "tags": [], "fallback": false}` (R-20). **Measured (N-01):** the staged simple edition carries no candidate with any of the six tags, so on this index the rule excludes nothing; it is kept because it is correct for a full-edition index and costs five lines.
- **Never an empty deck.** When exclusion would remove every candidate, all candidates become eligible again, the document records `exclusion.fallback: true`, and one stderr warning names the tags in code-point order. A word with only a rare sense still ranks. **The eligible set defined here is what `pos_dominance` counts:** an excluded candidate never inflates its part of speech's count, so the grade term is band-dependent through exclusion.
- **Score — integer only, no float anywhere in the document:**

  | Component | Applies | Points |
  |---|---|---|
  | `example` | every band | 10 when the candidate's selected example is **present**, **clean**, contains the headword as an exact token, and is **4–18 whitespace tokens** long; else 0 |
  | `sense_position` | every band | **20** when the candidate's `sense_index` is 0, **10** when it is 1, **0** when it is 2 or greater |
  | `pos_dominance` | every band | **10** when the candidate's `pos` is tied for the largest number of **eligible** candidates in this document, else **0** (equal `pos` strings; every part of speech tied for the maximum gets the 10) |
  | `aoa` | only when a cleared Kuperman table is loaded | 0 in v0.3.0; the signal is absent, not zero-scored |

  `sense_position` + `pos_dominance` is the **sense-dominance grade term** added by R-29. It is a **commonness proxy**, not a grade model: `sense_index` is the dump's position of the sense within its own part of speech and etymology, so 0 is the entry's primary sense; a part of speech with the most eligible senses is the word's most-developed use. Common senses are learned first, so the primary sense of the dominant part of speech is the best default the document can support. Measured on the real *plant* document the three candidates score **40/30/20** (organism/factory/verb) with `margin: 10` and `tie: false`. It does **not** measure reading level, concreteness or curriculum fit and can prefer the dominant part of speech's primary sense over a teacher's choice (measured on *right*: "Correctly." 40 over the adjective "correct" 30); the slice and the document state that limit. It reads `sense_index` and `pos`, never `candidate_index`, so reversing the `candidates` array changes no score.

  The `example` term is a **printability** signal, not a sense signal (R-08). It says "this sense can be illustrated with a real sentence that fits a card"; it cannot say the sentence illustrates *this* sense, and measured on the real *plant* document it does not: the factory-sense candidate's selected example is a sentence about planting seeds, and the verb's reads "planted", not the token "plant". It is kept because a sense with a real example beats a sense that would need an agent-drafted one, and because the document records `example_tokens` so a reader sees whether 0 means "absent" or "outside the window".
- **"Clean" example, defined:** `text` equals `text.strip()`, holds no control character (no code point below `0x20` and none from `0x7F` to `0x9F`), and tokenises by the rule v0.2.0 fixed — a maximal run of `str.isalnum()` characters, compared after `str.casefold()` — so `Plant` matches `plant` and `planted` does not. Length is counted separately as whitespace-separated tokens (`len(text.split())`).
- **Tie-break, total and documented:** higher score first; then lower position in the document's `candidates` array. The array is ordered by `source_edition, pos, etymology_number, sense_index` (`fetch_word.py:279`), so the final tie-break is **the fetch document's order, which groups by part of speech alphabetically** — `pos` sorts `adj` before `noun`, so a noun/verb word with equal scores prefers the adjective sense. The document names this `tie_break: "input_order"` and never calls it "the dictionary's own sense order". **No scoring term reads `candidate_index`:** `sense_position` reads `sense_index` and `pos_dominance` reads the eligible `pos` counts, so a strictly higher score survives reordering — measured on the real *plant* document, whose reversed array selects the same organism sense with the same score and margin.
- **Tie and margin, recorded (R-03, US9).** `selected.score` is the selected candidate's score; `selected.margin` is that score minus the next-highest eligible score (`0` when another eligible candidate ties, and `0` when the selected candidate is the only eligible one); `selected.tie` is true when `margin` is 0 and more than one candidate is eligible. When `tie` is true, one stderr line names the tied candidate indexes in ascending order. On the real *plant* document the grade term makes the pick strict: `score: 40`, `margin: 10`, `tie: false` (the pre-replan example term alone gave 10/10/0 and a top-two tie).
- **Ordering of every list is pinned (R-09):** `ranked` by `(score` descending, `candidate_index` ascending`)`; `excluded` by `candidate_index` ascending; `exclusion.tags` and the tags named in the fallback warning sorted by code point. No `set` is iterated anywhere on the output path — string hashing is randomised per process, so a set would make stderr differ between runs.
- **Output** is one `vocabcard.rank/v1` document on stdout (§5.4), `sort_keys=True`, UTF-8, one trailing newline, written through `sys.stdout.buffer`. Diagnostics go to stderr.
- **Exit codes:** 0 ranked; 1 input or precondition failure, or `--strict-edition` mismatch; 2 usage.
- **Determinism, and its limit (R-11, R-19).** No `time`, `random`, `datetime`, `uuid`, `os.environ`/`os.getenv` read, and no network import at module level or inside a function; proved structurally over the AST. The byte-identical promise is **per interpreter**: the token rule uses `str.isalnum()` and `str.casefold()`, whose Unicode tables differ between Python 3.10 and 3.12, so cross-version identity is a property the proof measures on the fixture and the real document, not one the contract can assume. A measured divergence is a halt (execute stops and reports), because it would mean the token rule needs pinning to a Unicode version.
- **The ranker carries a second copy of the token rule (R-10).** It cannot import `index_kaikki` (that module imports `sqlite3`). The copy is pinned by a test that imports `index_kaikki.tokenize` and compares the two on a fixed table of Unicode, punctuation, hyphenation and case cases; a divergence is red.

### 5.4 The rank document (`vocabcard.rank/v1`)

```json
{
  "schema": "vocabcard.rank/v1",
  "word": "plant",
  "word_key": "plant",
  "grade_band": "k-2",
  "edition": {"expected": "simple-enwiktionary", "actual": "simple-enwiktionary",
              "matches": true, "mismatched_candidates": []},
  "scoring": {
    "tie_break": "input_order",
    "grade_signal": "sense_dominance",
    "band_dependent": ["edition", "exclusion"],
    "tables": {"aoa": "unavailable"},
    "weights": {"example": 10, "pos_dominance": 10,
                "sense_position": {"0": 20, "1": 10, "other": 0}},
    "rules": {"example_tokens": [4, 18],
              "pos_dominance": "max_eligible_candidates",
              "sense_position": "within_pos_etymology",
              "token_match": "exact_tokens",
              "tokenizer": "unicode-alnum-casefold"}
  },
  "exclusion": {"applied": true,
                "tags": ["archaic", "dialectal", "obsolete", "rare", "slang", "vulgar"],
                "fallback": false},
  "selected": {
    "candidate_index": 0, "sense_index": 0, "pos": "noun", "score": 40,
    "margin": 10, "tie": false,
    "components": {"example": 10, "pos_dominance": 10, "sense_position": 20},
    "example_tokens": 6,
    "definition": "A plant is something that lives and grows in one place. Plants usually have green leaves and roots. Flowers and trees are plants. Plants and animals are the main kinds of life."
  },
  "ranked": [
    {"candidate_index": 0, "sense_index": 0, "pos": "noun", "score": 40,
     "components": {"example": 10, "pos_dominance": 10, "sense_position": 20},
     "example_tokens": 6,
     "definition": "A plant is something that lives and grows in one place. Plants usually have green leaves and roots. Flowers and trees are plants. Plants and animals are the main kinds of life."},
    {"candidate_index": 1, "sense_index": 1, "pos": "noun", "score": 30,
     "components": {"example": 10, "pos_dominance": 10, "sense_position": 10},
     "example_tokens": 7,
     "definition": "A plant is a factory."},
    {"candidate_index": 2, "sense_index": 0, "pos": "verb", "score": 20,
     "components": {"example": 0, "pos_dominance": 0, "sense_position": 20},
     "example_tokens": 14,
     "definition": "To put a seed or plant in soil for it to grow."}
  ],
  "excluded": []
}
```

- Every number is an integer; there is no float, duration or timestamp.
- `selected` repeats the chosen entry plus `margin` and `tie`; `ranked` holds every eligible candidate without those two fields, best first; `excluded` holds the rest with the tags that removed them, so nothing is silently dropped. This example is the real *plant* document under the R-29 score: the noun group has 2 eligible senses against the verb's 1, so both nouns take `pos_dominance: 10`; the organism is the noun's `sense_index: 0` and the factory its `sense_index: 1`; the verb's example reads "planted", so its `example` is 0.
- `components` holds exactly `example`, `pos_dominance` and `sense_position`, and their sum is `score`.
- `example_tokens` is the whitespace-token count of the candidate's selected example, or `null` when the candidate carries no example (`needs_agent_draft: true`). It is what makes `components.example: 0` legible: 0 with `example_tokens: 3` is a window miss, 0 with `null` is no example at all.
- `definition` repeats the candidate's first gloss so a reader need not re-open the fetch document. It is a copy, never a rewrite.
- `scoring.grade_signal` names the one scoring term, `"sense_dominance"`; `scoring.band_dependent` names the inputs the band changes — the edition route and the exclusion set, whose eligible set also feeds `pos_dominance`.

### 5.5 `approval_hash.py` contract

```
python3 plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py <deck.yaml> \
    [--write] [--re-approve]
```

- **The canonical form (R-12).** A JSON object with exactly **ten** keys: `definition`, `definition_dump_date`, `definition_license`, `definition_url`, `example_id`, `example_license`, `example_sentence`, `example_source`, `part_of_speech`, `word`. The first five are the card's text fields; the other five are the provenance values the printed footer and credits are derived from, sealed because a swapped `example_id` or a rewritten `definition_url` changes what the deck credits without changing a word of the definition. `example_id` is a string or JSON `null`. Serialised with `json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)`, encoded UTF-8, hashed with `hashlib.sha256`, rendered as 64 lowercase hex characters.
- **Where each value comes from:** `definition`, `example_sentence`, `part_of_speech`, `word` from the card; `example_source`, `example_id`, `definition_dump_date`, `definition_url`, `definition_license`, `example_license` from `provenance`.
- **Normalisation is Unicode NFC and nothing else.** No strip, no whitespace collapse: collapsing runs would let an inserted space through. NFC is applied to every string so identical-looking text typed by different input methods seals the same, which means an **NFC-equivalent respelling of an approved definition does not invalidate the seal** (R-13) — the promise is "any edit that survives NFC", not "any byte edit". The parsed YAML value, not the file bytes, is hashed, so line folding is already resolved by the loader.
- **One loader on both sides (R-04).** The canonical loader is `validate.py`'s: `YAML(typ="safe", pure=True)`, version 1.2, duplicate keys refused, 1 MiB and 1000-alias caps. `--write` may use ruamel's round-trip loader (`typ="rt"`) to preserve comments and key order, but it **must re-read the written bytes with the canonical loader and confirm every stamp** before publishing, failing closed (exit 1, deck untouched, temp file removed) when any digest differs. A value the two loaders resolve differently is then a refusal, not a lint failure on a card nobody edited.
- **Default mode prints one line per card**, in deck order, to stdout: `card 3: <64-hex> null|match|MISMATCH`.
- **`--write`** stamps cards whose `approval_hash` is `null` and leaves every other card alone. Each stamp is announced on stderr as `card N: stamped <hex>`.
- **`--re-approve`** is required to re-stamp a non-null hash that mismatches; with it, mismatched cards are re-stamped and announced as `card N: re-approved <old> -> <new>`. Without it, a mismatch exits 1 and nothing is written. `--re-approve` without `--write` exits 2 (R-24).
- **Writing is atomic and single-writer (R-15).** The new document goes to a sibling temporary file in the same directory; the file is `flush`ed and `fsync`ed, the original deck's mode is copied onto it before `os.replace`, and the directory is `fsync`ed after the replace, so a power loss cannot leave a zero-length deck and a `0644` deck does not become `0600`. If nothing needs stamping, no temporary file is created and the deck is not replaced. **Concurrency is not supported in v0.3.0:** one editor at a time, recorded as a carry-forward; v0.2.0's `.lock` discipline is deliberately not copied for a single-file, human-edited artefact.
- **Malformed cards exit 1 naming the card and the field, with nothing written (R-14):** a card missing any of the ten fields; a field that is not a string (except `example_id`, which is a string or null); an `example_source` outside the four enum values; a string that cannot be encoded UTF-8 (a lone surrogate). A `TypeError` or `UnicodeEncodeError` reaching the user as a traceback is a defect, not the contract.
- **It does not validate.** No JSON Schema run, no semantic invariants: `validate.py` and `lint.py` own those.
- **Exit codes:** 0 when nothing needs re-approval (default mode: every card `match` or `null`; `--write`: every card stamped or already correct); 1 a mismatch without `--re-approve`, a malformed card, or a failed write-side verification; 2 usage. **One rule for both modes (R-24):** exit 1 whenever a stored hash mismatches its card text and `--re-approve` was not given.

### 5.6 The remaining norm table: Kuperman AoA, gated and unbuilt

The owner's answer **A** settles this version: v0.3.0 ships no table and reads no dataset. Standing decision 2 narrows what was a three-signal extension point to one:

- **Brysbaert 2014 (concreteness) and SUBTLEX-US (dominance) are dropped** — off the roadmap, out of the rank document's shape, and out of the accepted signal set, because their licence could not be established. `DATA_ATTRIBUTION.md` gains one line saying so and why (slice 04).
- **Kuperman 2012 AoA (NoRaRe, CC-BY 4.0 by the recorded check) stays the single gated extension point**, opt-in and unbuilt: `--aoa <path>` does **not** exist on v0.3.0's CLI and `scoring.tables` records `{"aoa": "unavailable"}`.

When it is built, the rule is fixed now so the later version cannot invent a different scale: the signal contributes an integer bucket over the mean age-of-acquisition of the candidate's content tokens — 3 at ≤6.0 years, 2 at ≤9.0, 1 at ≤12.0, else 0 — weighted 10 for k-2/3-5, 5 for 6-8 and 2 for 9-12/college/gre; `scoring.tables.aoa` becomes `"loaded"` with a path and a digest. A token absent from the table contributes nothing and is not counted as zero; a candidate with no token found is recorded as `no_data` rather than scored as maximally abstract. The licence statement is read first, the data second, and no data file is committed while its licence is unclear.

### 5.7 `lint.py` contract

```
python3 plugins/vocabcard/skills/vocab-core/scripts/lint.py <deck.yaml> \
    [--allow-draft] [--strict]
```

- **It runs after `validate.py` and does not repeat it.** No JSON Schema pass and no second loader. It loads the deck through **`validate.py`'s own `load_deck`** (R-17), imported from its own directory with `importlib.util.spec_from_file_location`, so the 1 MiB cap, the 1000-alias cap, strict UTF-8 and duplicate-key refusal are the same rules in both tools and an over-cap or duplicate-key deck gets validate's one-line message rather than a traceback. A document that **loads** but is not deck-shaped (no `cards` list, a card without a `provenance` object) exits 1 with one line: `(document): not a deck lint can read; run validate.py first`.
- **The one deliberate overlap, and why.** `n` uniqueness is a schema invariant `validate.py` already checks. Lint re-asserts it because lint is run on its own — the v0.5.0 review skill and a human both will — and a duplicate `n` changes what every later diagnostic means.
- **Errors (exit 1):**

  | Rule | Diagnostic |
  |---|---|
  | `approval_hash` null and `--allow-draft` absent | `cards[i].approval_hash: not approved` |
  | `approval_hash` present and not equal to the recomputed digest | `cards[i].approval_hash: does not match the card text (hash_mismatch)` |
  | a required provenance string is empty after `strip()` | `cards[i].provenance.<field>: empty (provenance_incomplete)` |
  | `definition_license` is not `CC-BY-SA-4.0` | `cards[i].provenance.definition_license: expected CC-BY-SA-4.0 (SPDX form), found <x>` |
  | `example_license` contradicts `example_source` | `cards[i].provenance.example_license: <source> requires <licence>, found <x>` |
  | `example_id` contradicts `example_source` | `cards[i].provenance.example_id: <source> requires <null\|a non-empty id>, found <x>` |
  | `n` repeats an earlier card | `cards[i].n: duplicate <n> (n_unique)` |

- **The required-non-empty set, named (R-06, R-16).** Always: `definition_source`, `definition_dump_date`, `definition_url`, `definition_license`, `example_source`, `example_license`. Conditionally: `example_id` must be a non-empty string for `tatoeba-cc0` and `oewn-2026`, and must be `null` for `wiktionary` and `agent_draft`; `modifications` must be a non-empty string when `modified` is true and is not checked otherwise. Nothing else in `provenance` is required to be non-empty — `example_id: null` and `modifications: ""` are schema-legal and are what `fetch_word.py` writes for every unmodified card, so a blanket rule would fail every card a clean build produces.
- **The licence rule, one decidable clause (R-05, R-27).** Comparison case-folds and strips both sides, and the literal is **SPDX form** (`CC-BY-SA-4.0`), not the prose form (`CC BY-SA 4.0`); the diagnostic names the form. The required licence by source is `wiktionary → CC-BY-SA-4.0`, `tatoeba-cc0 → CC0-1.0`, `oewn-2026 → CC-BY-4.0`. For `agent_draft`, `example_license` must equal the deck's `source_policy.license` and nothing more is required of it: the only licence a Wiktionary-derived deck may carry *is* `CC-BY-SA-4.0`, so "must not claim a third-party licence" and "must carry the deck's licence" were the same sentence read two ways. `example_source` is the discriminator between a synthetic sentence and a third-party one, never the licence string. In v0.3.0 every definition is Wiktionary-derived, so the `definition_license` rule holds for every band including `custom`; author-written definitions are v0.5.0 work.
- **Warnings (exit 0, or the `--strict` code):**
  - `cards[i].provenance.example_source: agent_draft, not yet approved` — the example is synthetic and the card carries no approval hash.
  - `cards[i].n: <n> does not ascend after <previous> (n_ascending)` — a warning, not an error (R-25): the schema says `n` need not be contiguous and the renderer derives ordinals from position, so whether an out-of-order `n` prints wrongly is v0.4.0's question, and flagging it now is cheap.
  - per **week**, not deck-globally (R-18): `week <w>: <n> cards leave <r> empty slot(s) at cards_per_page=<k> (page_fill)` when that week's count is not an exact multiple. Deck-global arithmetic is wrong whenever a deck spans weeks, which `week` says it does.
- **One hash implementation.** `lint.py` loads `approval_hash.py` from its own directory with `importlib.util.spec_from_file_location` and calls its digest function; it never recomputes a canonical form. A test asserts the two call the same code object, so a future copy is red.
- **Output.** Errors use `validate.py`'s `path: message` shape and sort by `(path, message)`; warnings are prefixed `warning: ` and sort after errors; every line is escaped to one terminal line with the same `escape_message` rule. A clean deck prints nothing.
- **Exit codes (R-26):** 0 clean, or warnings without `--strict`; 1 any error; 2 usage; **3** no errors but at least one warning under `--strict`. A caller can then tell "not publishable" (1) from "publishable but untidy" (3).

### 5.8 Test plan

Every case builds its own input inline in `tmp_path` or as a literal string; the suite reads no fixture directory and commits no data. Scripts are called as processes for contract cases and imported by path where a function-level test is clearer — the pattern `tests/test_schema.py` already uses. The independent evidence the draft's matrix lacked (R-07) is named per module and repeated in each slice's `Proof contract`.

`tests/test_disambiguate.py`

| # | Case | Expectation |
|---|---|---|
| 1 | Organism vs factory fixture, `k-2`, one with a usable example | The illustrated organism sense (`sense_index: 0`) is selected over the factory (`sense_index: 1`) at the same part of speech: 40 vs 30, `margin: 10`, `tie: false`, `components` pinned and their sum equal to `score` |
| 2 | Three candidates in the real *plant* shape (examples 6, 7 and 14 tokens; the 14-token one reads "planted", not `plant`) | Scores **40/30/20**, candidate 0 selected, `margin: 10`, `tie: false`; the example term alone would be 10/10/0, so the grade term is the stated reason |
| 3 | Candidate tagged `rare`, bands `k-2`…`9-12` | Ineligible, listed in `excluded` with its tag, and **not counted** toward its part of speech's `pos_dominance` |
| 4 | Candidate tagged `rare`, bands `college`, `gre`, `custom` | Eligible; `exclusion` is `{"applied": false, "tags": [], "fallback": false}` |
| 5 | Every candidate tagged | `exclusion.fallback: true`, one warning naming the six tags in code-point order, still a selection, exit 0; `pos_dominance` is computed over the restored set |
| 6 | Tie on score: a noun `sense_index: 0` and a verb `sense_index: 0` in a document whose two parts of speech have equal eligible counts | Equal scores; earlier `candidate_index` wins; `margin: 0`, `tie: true`, one stderr line naming both indexes; `tie_break: "input_order"` |
| 7 | Two runs; a key-reordered copy; an array-reordered copy | First two byte-identical on **stdout and stderr**; the third selects the same sense (`pos`, `sense_index`, `definition`) with the same score and margin while every `candidate_index` shifts |
| 8 | Full-edition fixture with `k-2`; a candidate whose `edition` differs | `edition.matches: false` plus a stderr line, exit 0; `--strict-edition` exits 1; the odd candidate is named in `mismatched_candidates` |
| 9 | `found: false`, empty `candidates`, wrong `schema`, unparsable JSON, invalid UTF-8 bytes on stdin, a non-integer `sense_index`, an empty `pos` | Exit 1, one stderr line each, no stdout |
| 10 | Examples of 3, 4, 18, 19, 20 whitespace tokens; `Plant`/`planted`; leading space; control character | Bonus at 4 and 18 only; `planted` never counts as the lemma; the other two score 0 with `example_tokens` recorded |
| 11 | Tokeniser equivalence against `index_kaikki.tokenize` | Same tokens on a fixed table (Unicode letters, digits, hyphens, apostrophes, mixed case); the test is the only importer of `index_kaikki` |
| 12 | Structural determinism over **all three** scripts | AST walk: no `socket`, `urllib`, `http`, `requests`, `time`, `random`, `datetime`, `uuid` import at any depth; no `os.environ`/`os.getenv` attribute |
| 13 | Grade-term units | `sense_index` 0/1/2 → 20/10/0; each part of speech tied for the largest eligible count gets 10; an excluded candidate adds nothing; `components` sum to `score` on every entry |
| 14 | Exclusion changes the dominant part of speech | A fixture where excluding a `rare` sense from one part of speech drops its eligible count below another's, so the `pos_dominance` 10 moves — the term is band-dependent through exclusion |

`tests/test_approval_hash.py`

| # | Case | Expectation |
|---|---|---|
| 1 | Known-answer vector | The test builds the ten-key canonical JSON itself and hashes it with `hashlib`; the tool's digest equals it |
| 2 | NFC vs decomposed spelling of the same text | Equal digests |
| 3 | One inserted space, one changed character | Different digests |
| 4 | Key order and `example_source` location; `example_id` null | Key order in the deck does not matter; `example_source` is read from `provenance`; a null id is part of the form |
| 5 | `--write` on a deck of null hashes | Every card stamped, comments and key order preserved, parsed equality, the original file mode kept, no temporary file left |
| 6 | `--write` over an existing correct hash | Unchanged, reported `match`, deck not replaced |
| 7 | `--write` over a mismatch | Exit 1, file untouched; with `--re-approve`, re-stamped and the change reported |
| 8 | Card missing a field; `example_source: invented`; `definition: 2024`; a lone surrogate | Exit 1 naming card and field; nothing written; no traceback |
| 9 | Write failure mid-way (read-only directory) | Original deck byte-identical; no temporary file left |
| 10 | `--re-approve` without `--write` | Exit 2 |
| 11 | `load_deck` identity | `approval_hash.load_deck.__code__ is validate.load_deck.__code__` |

`tests/test_lint.py`

| # | Case | Expectation |
|---|---|---|
| 1 | Clean approved deck | Exit 0, no output |
| 2 | **One character edited in an approved definition** | Exit 1, `hash_mismatch` naming the card |
| 3 | Null hash, with and without `--allow-draft` | Error without, clean with |
| 4 | A deck **shaped like `fetch_word.py`'s output** (`example_id: null`, `modifications: ""`, `modified: false`) | Exit 0 — the provenance false positive is gone |
| 5 | `definition_source: "   "` | `provenance_incomplete` |
| 6 | `definition_license: GPL-3.0`, and `CC BY-SA 4.0` in prose form | Error naming the SPDX form; both fail |
| 7 | `example_source: tatoeba-cc0` with `CC-BY-4.0`; and with `example_id: null` | One error each, naming the requirement |
| 8 | `example_source: agent_draft` with the deck's own licence, unapproved | Warning; exit 0; exit **3** under `--strict` |
| 9 | `example_source: agent_draft` with a licence that is not `source_policy.license` | Error |
| 10 | Duplicate `n`; non-ascending `n` | One error for the duplicate, one warning for the order |
| 11 | 10 cards at `cards_per_page: 4`, weeks 5+5; and 10 cards in one week | Per-week warnings naming each week and its orphans; the second names 2 |
| 12 | Non-deck document; duplicate YAML key; over-cap deck | One line each, exit 1, no traceback |
| 13 | **Cross-module:** `approval_hash.py --write` then `lint.py` on one file | Exit 0 |
| 14 | **One hash implementation:** lint's digest vs approval_hash's | `__code__` identity |

### 5.9 Blast radius and planned nodes

1. Add nodes through `hyper_ledger.py ensure-node`: `sense_ranker` (`disambiguate.py`, `tests/test_disambiguate.py`), `deck_linter` (`lint.py`, `tests/test_lint.py`), `approval_hash` (`approval_hash.py`, `tests/test_approval_hash.py`); all `member_of: [vocabcard]`; `sense_ranker.depends_on: [word_lookup]`; `deck_linter.depends_on: [deck_schema, approval_hash]`; **`approval_hash.depends_on: [deck_schema]`** — its canonical form is defined entirely by ten `deck_schema` card properties, so a schema rename must flag it (R-28).
2. `DATA_ATTRIBUTION.md` is edited by slice 04 only; it maps to the existing `reuse_licensing` node, so that node is in slice 04's blast radius and its review.
3. Re-run `hyper_ledger.py impact --files …` after the nodes exist and expect the three new nodes, not an empty list.
4. Do not touch `spec/compiled/architecture.yml` by hand; the ledger script is the only writer.

### 5.10 Execution checklist (ordered)

- [ ] 1. Slice `01`: `approval_hash.py` and its suite — the ten-key form, NFC only, the canonical-loader verification on write, fsync and mode preservation, malformed cards, exit rules.
- [ ] 2. Slice `02`: `lint.py` and its suite — the provenance set, the licence and id rules, the per-week page arithmetic, the warning and exit-code split, the loader and digest identities, and the `--write` → `lint` round trip. Depends on `01`.
- [ ] 3. Slice `03`: `disambiguate.py` and its suite — edition routing, exclusion and fallback, the example term and its 4–18 window, margin and tie, pinned ordering, the AST determinism test and the tokeniser equivalence test.
- [ ] 4. Slice `04`: the `DATA_ATTRIBUTION.md` line for the dropped Brysbaert and SUBTLEX-US signals.
- [ ] 5. The real-data run (§8): `fetch_word.py --word plant` against the staged index, then `disambiguate.py` for `k-2`, both quoted in slice `03`'s proof; the two-interpreter byte comparison; the measured tag vocabulary.
- [ ] 6. `python3 .agents/scripts/hyper_spec.py lint --mission missions/release-0.3.0 --min-confidence 9` exits 0 before anything is archived.

### 5.11 Dependencies

Runtime: `ruamel.yaml` (already pinned), Python stdlib `argparse`, `hashlib`, `json`, `os`, `re`, `sys`, `unicodedata`, `importlib.util`. Test: `pytest` (already in the dev group), `ast` for the structural test. No new dependency, no network module, no model call. Interpreter: Python 3.10 floor, 3.12 also supported.

### 5.12 Trade-off log — every Red Team finding, decided

| ID | Sev | Group | Decision | Decided by | Where |
|---|---|---|---|---|---|
| R-01 | **Blocker** | D1 | **The depth term is dropped, not restated, and the index does not change.** Measured: `glosses_json` is produced by `json_array(glosses, str)` and filtered again at `fetch_word.py:234`, so a nested sub-gloss cannot reach the ranker; over the index, 73,112 of 73,204 senses (99.87%) carry exactly one gloss and 92 carry two. `len(glosses) == 1` therefore measures "one top-level string gloss" — true for the whole population and penalising the 92 for having more nuance. A 20-point constant is worse than no term: it would dominate the 10-point example term while carrying no information, so the `structural` component is removed with every claim that it reads depth. `scoring.grade_signal: "edition+exclusion"` records what was left until R-29 added the sense-dominance term. No owner question is raised, because the index does not have to change. | resolve | §1, §2, §5.3, §5.4, US1 |
| R-02 | High | D3 | **US2 reworded to key order.** Two runs and a key-reordered copy are byte-identical on stdout and stderr; reordering the `candidates` array is a different document by design, because it changes every `candidate_index` and can change the selection. The test asserts both halves, so the unsatisfiable reading is no longer in the text. | resolve | US2, §5.8 |
| R-03 | High | D1 | **The score has no grade signal, and the document says so.** `selected.margin`, `selected.tie` and a `near_tie` stderr line were added; US9 was added; US1 was reworded to require the *basis* to be visible. Measured on the real document the example term scores the three *plant* candidates **10/10/0** (the verb's example reads "planted", not the token "plant"), so the top two tie at 10, the organism wins on document order, and the document records `tie: true`, `margin: 0`. R-29 replaces this with the sense-dominance term and this row's conclusion is retained only as history. | resolve | §1, §5.3, §5.4, US1, US9 |
| R-04 | High | D5 | **One loader, named.** The canonical loader is `validate.py`'s (`safe`, pure, YAML 1.2, duplicate keys refused) with validate's caps; `--write` may use `rt` to preserve comments but must re-read the written bytes with the canonical loader and confirm every stamp before `os.replace`, failing closed. A test asserts the code-object identity of the loader and a process test runs `--write` then `lint` on one file. | resolve | §5.5, §5.7, §6, §5.8 |
| R-05 | High | D7 | **The rule keys on `example_source`, not on the licence string.** For `agent_draft`, `example_license` must equal the deck's `source_policy.license`; the "must not claim a third-party licence" clause is deleted because the only licence a Wiktionary-derived deck may carry *is* CC-BY-SA-4.0. Test 8 becomes "agent_draft with a licence that is not the deck's". The deck's published licence is unchanged, so no owner decision is involved. | resolve | §5.7, US5, §5.8 |
| R-06 | High | D8 | **The required set is named.** Always non-empty: `definition_source`, `definition_dump_date`, `definition_url`, `definition_license`, `example_source`, `example_license`. `example_id` required non-null for `tatoeba-cc0`/`oewn-2026` and required null for `wiktionary`/`agent_draft`; `modifications` required only when `modified` is true. A fetch-shaped deck gains a test (case 4) so the false-positive class cannot return. | resolve | §5.7, US5, §5.8 |
| R-07 | High | D9 | **Independent evidence is a real run or a module boundary, not another fixture.** Slice proofs carry: the real *plant* rank document and its stderr; the measured tag vocabulary; `--write` → `lint` on one file; the digest and loader `__code__` identities; the tokeniser equivalence table; two-run stderr equality; the loader-failure cases; the 3.10/3.12 byte comparison. Each is a checkbox in the owning slice's `Proof contract`. | resolve | §5.8, each slice, §8 |
| R-08 | Med | D2 | **The `example` term is printability, not sense, and its window is measured.** Measured on the real *plant* document: the factory-sense candidate's selected example is a sentence about planting seeds, and the verb candidate's example reads "planted", which is not the token `plant` — so the term says "an illustration exists", never "the right illustration". The window becomes **4–18** (the index's own 4-word floor under `--min-example-words`, to a stated 18-token print limit; the old 6–18 excluded the commonest supplement length and 16–18 was unreachable for any supplement example). `example_tokens` is recorded per candidate so 0-because-short and 0-because-absent are distinguishable. | resolve | §5.3, §5.4 |
| R-09 | Med | D3 | **Every list order and every tag order is pinned**, and no `set` is iterated on the output path: `ranked` by (score desc, index asc), `excluded` by index, `exclusion.tags` and the fallback warning by code point. The determinism test compares stderr as well as stdout, which is where a hash-randomised order would show. | resolve | §5.3, §5.4, §5.8 |
| R-10 | Med | D9 | **The second copy of the token rule stays and is pinned by a comparison test.** `disambiguate.py` cannot import `index_kaikki` (it imports `sqlite3`), so the test — and only the test — imports `index_kaikki.tokenize` and asserts the two agree on a fixed table. | resolve | §5.3, §5.8 |
| R-11 | Med | D4 | **Determinism is per interpreter, and the claim says so.** `str.isalnum()`/`str.casefold()` depend on the Unicode tables, so the contract guarantees byte identity for one document on one supported interpreter (3.10 or 3.12, the owner's floor). Cross-version identity is a property the proof **measures** on the fixture and the real document; a measured divergence halts rather than passes, because it would mean the token rule needs pinning to a Unicode version. | resolve | US8, §5.3, §8 |
| R-12 | Med | D6 | **The seal is widened to ten keys before it is first fixed.** The five text fields plus `example_id`, `definition_url`, `definition_dump_date`, `definition_license`, `example_license`: the printed credits derive from those five, so a swapped id or URL changes what the deck attributes without changing a word of the definition. This is the last cheap moment (no stamps exist yet) and it is what makes §6's "do not render a card differently from its hash" true rather than aspirational. The frozen schema's prose ("of the approved card text") becomes imprecise; that wording is owed paperwork (§5.13), not a schema change. | resolve | §5.5, US4, §6, §5.13 |
| R-13 | Med | D6 | **Wording fixed:** "any edit that survives NFC" — an NFC-equivalent respelling of an approved definition does not invalidate the seal, and US4 and §5.5 now say that rather than "one character". | resolve | US4, §5.5 |
| R-14 | Med | D6 | **Non-string and unencodable values are named, not raised.** A YAML int, a missing field, an unknown `example_source` or a lone surrogate exits 1 naming the card and the field, with nothing written; a `TypeError`/`UnicodeEncodeError` reaching the user is a defect. | resolve | §5.5, §5.8 |
| R-15 | Med | D11 | **Atomic and single-writer, stated.** `--write` fsyncs the temp file and its directory, copies the original mode before `os.replace`, creates no temp file when nothing needs stamping, and states that concurrent writers are unsupported in v0.3.0. v0.2.0's `.lock` is deliberately not copied: a single-file hand-edited artefact is not an index build. | resolve | §5.5, §7 |
| R-16 | Med | D8 | **`example_id` is paired with `example_source`:** non-null for `tatoeba-cc0`/`oewn-2026`, null for `wiktionary`/`agent_draft`, checked by lint. | resolve | §5.7, §5.8 |
| R-17 | Med | D5 | **Lint reuses `validate.load_deck`, caps included,** so an over-cap, non-UTF-8 or duplicate-key deck gets validate's one-line message and only a loaded-but-not-deck-shaped document gets lint's own line. This removes the duplicate reader the draft would have needed and the traceback class it had. | resolve | §5.7, §5.8 |
| R-18 | Med | D10 | **Page fill is per week and names the week.** Deck-global arithmetic is wrong whenever a deck spans weeks, which `week` says it does; each week draws its own warning. | resolve | §5.7, US7, §5.8 |
| R-19 | Med | D4 | **The structural test walks the AST of all three scripts**, so a clock or randomness import nested in a function and an `os.environ` read (an attribute, not an import) are both caught. | resolve | US8, §5.8 |
| R-20 | Low | D3 | **Adult bands record `{"applied": false, "tags": [], "fallback": false}`** — asserted, so a reader can tell "nothing excluded" from "exclusion ran and found nothing". | resolve | §5.3, §5.4 |
| R-21 | Low | D1 | **The edition check covers each candidate's own `edition`, not only `index.edition`;** a divergent candidate makes `edition.matches` false and is named in `mismatched_candidates`, so a hand-concatenated document cannot report a match. | resolve | §5.3, US3 |
| R-22 | Low | D4 | **stdin is read as bytes and decoded UTF-8 strictly; stdout is written through `sys.stdout.buffer`,** mirroring `fetch_word.py`'s own answer, so a non-UTF-8 console cannot mojibake a document. | resolve | §5.3 |
| R-23 | Low | D11 | **Accepted with the risk stated:** `--write` is a whole-file round-trip re-emit and can normalise line endings and scalar quoting. The test asserts parsed equality and comment survival; the proof records the byte diff of a CRLF deck, so the noise is measured rather than discovered at review. | resolve | §5.5, §7 |
| R-24 | Low | D6 | **One exit rule for both modes:** exit 1 whenever a stored hash mismatches and `--re-approve` was not given; 0 when every card is `match` or `null`. `--re-approve` without `--write` is exit 2. | resolve | §5.5 |
| R-25 | Low | D10 | **`n` ascending is demoted to a warning.** The schema names four invariants and `n` order is not one; whether an out-of-order `n` prints wrongly depends on v0.4.0 rendering `n` or position, so v0.3.0 flags it without failing. Uniqueness stays an error. | resolve | §5.7, US7 |
| R-26 | Low | D10 | **`--strict` with warnings and no errors exits 3,** so "not publishable" (1) and "publishable but untidy" (3) are distinguishable by exit code alone. US7 amended. | resolve | §5.7, US7 |
| R-27 | Low | D7 | **The diagnostic names the SPDX form** (`CC-BY-SA-4.0`, hyphenated) and says the prose form is not accepted, so a hand-authored `CC BY-SA 4.0` fails with the fix in the message. The `custom`-band consequence is stated: in v0.3.0 every definition is Wiktionary-derived, so a custom deck must still carry `CC-BY-SA-4.0` until author-written definitions exist (v0.5.0). | resolve | §5.7 |
| R-28 | Low | — | **The baseline is corrected to the ledger:** `vocabcard` and `plugin_manifests` are `dirty`; `deck_schema`/`deck_validator` `needs_review`; four nodes `clean`; `lexical_contract_tests` `dirty` with no files. `approval_hash.depends_on: [deck_schema]` is added to the planned nodes, so a schema rename flags the sealer. | resolve | §5.1, §5.9 |
| N-01 | **measured this resolve** | D1 | **The built index carries none of the six excluded tags.** 579 of 73,204 senses carry any tag; 32 distinct values exist (US, UK, singular, plural, Australia, British…); an exact case-folded match on `{obsolete, archaic, rare, vulgar, slang, dialectal}` returns **no rows**. The draft's §8 metric "at least one real word excludes at least one sense" is therefore unsatisfiable against the staged index and is replaced by "the measured tag vocabulary is recorded and the six-value set is shown disjoint from it". The rule stays: it is correct for a full-edition index and costs five lines. The same measurement records that the staged index is **single-edition simple-enwiktionary**, so every edition-mismatch acceptance case is a fixture case. | resolve | §1.1, §5.3, §8 |
| R-29 | **High** | D1 | **Replan: the selection gains the sense-dominance grade term, on the owner's answer B.** Owner answer row `qitem-20261231175626-35f48204c4aedb3e` (`ranker-signal: "b"`, *"B: replan slice 03 and add a real signal now"*), relayed by replan row `qitem-20261231175831-77f3dde0`. The measured fact: the pre-replan example term scored the real *plant* document **10/10/0** (the verb's example reads "planted"), so the top two tied at 10 and the organism won on document order (`tie: true`, `margin: 0`) — the outcome this replan replaces. `sense_position` (20/10/0 for `sense_index` 0/1/≥2) and `pos_dominance` (10 for every part of speech tied for the most **eligible** senses) are derived only from the fetch document — no third-party table, no network, no new dataset. On the real document the scores are **40/30/20**, organism selected, `margin: 10`, `tie: false`; reversing the `candidates` array selects the same sense with the same score and margin (slice proof item 3). It is a commonness proxy, not a reading-level or AoA model: over the staged index it gives a unique top for 6,740 of 11,877 multi-sense words and ties for 5,137, and it can prefer the dominant part of speech's primary sense over a teacher's choice (measured on *right*: adverb "Correctly." 40 over adjective "correct" 30). The same replan corrects §1 and US1, which said "all three *plant* candidates score 10"; the measured example-term values are **10/10/0**, and §1.1's row already stated them correctly. Slice `03` only; slices 01, 02, 04, the frozen v0.1.0/v0.2.0 artefacts and the ledger are unchanged. | resolve (replan) | §1, §1.1, §5.3, §5.4, §5.8, §6, §7, §8, seed deviations; slice `OPR.0.3.0.3` `## Replan (R-29)` |

**Seed deviations (replan R-29, 2026-12-31).**

| Row | Slice | Seed field | From | To | Why |
|---|---|---|---|---|---|
| R-29 | OPR.0.3.0.3 | frontmatter `intent`, `verified`; `## 1. The Confidence Mandate`; `## Mini-requirements` 2, 4, 5, 6, 7, 11; the score and document tasks; `## 4. The Negative Space`; `## Proof contract`; `## Source material` | one scoring term (`example`, 10) and `grade_signal: "edition+exclusion"`; the real *plant* document scores 10/10/0 with `tie: true`, `margin: 0`; twelve test cases | the selection adds `sense_position` (20/10/0) and `pos_dominance` (10), `grade_signal: "sense_dominance"`, `band_dependent: ["edition", "exclusion"]`; the real *plant* document scores 40/30/20 with `margin: 10`, `tie: false`; a reversed array selects the same sense with the same score and margin; fourteen test cases | The owner chose B on row `qitem-20261231175626-35f48204c4aedb3e`; replan row `qitem-20261231175831-77f3dde0` asked for a deterministic, index-derived signal with a reorder counterfactual, and the old contract's pick was document order. Only an unfinished slice's seed changed; its id, `depends_on` (`[]`), touches and oracle are unchanged, and no code existed to re-run |

| R-30 | **High** | D10 | **Replan: proof-contract item 4 is reworded so a schema-valid deck can satisfy it.** The failed build `381ab76..910092c` (loop file `~/.hacf/vocabcard-hacf/loops/hacf-loop-02-deck-linter.md`, iteration 1 of 5, FAIL) met every mini-requirement and every other proof item; the one unmet item asked a **two-card** deck to "lint with exit 0 and print nothing", but `deck.schema.json` requires `print` (whose `cards_per_page` has minimum 4) and a `week` on every card, so a two-card week leaves two of the four slots empty and §5.7's per-week arithmetic draws the one true-positive `page_fill` warning — no schema-valid two-card deck can be silent, and the linter's answer is correct. The item now has two clauses: the two-card deck exits 0 with stdout empty and **exactly** the one `page_fill` warning naming the two empty slots, and a four-card week (the same two cards plus the verb candidate and the first candidate of a second fetched word) exits 0 with stdout and stderr both empty, so zero false positives is proven on a deck that can legitimately be silent. Measured this replan on `.cache/index.sqlite`: `validate.py` rc 0 and `lint.py --allow-draft` rc 0 for both decks, the two-card stderr the single `warning: week 1: 2 cards leave 2 empty slot(s) at cards_per_page=4 (page_fill)` line, the four-card stderr empty. The slice's Confidence Mandate sentence that said the proof "requires silence" is corrected the same way. Slice `02` only; slices 01, 03, 04, the product code, the schema and the ledger are unchanged. | resolve (replan) | §5.7, §5.8, seed deviations; slice `OPR.0.3.0.2` `## Replan (R-30)` |

**Seed deviations (replan R-30, 2026-12-31).**

| Row | Slice | Seed field | From | To | Why |
|---|---|---|---|---|---|
| R-30 | OPR.0.3.0.2 | frontmatter `verified`; the last sentence of `## 1. The Confidence Mandate`; `## Proof contract` item 4; new `## Replan (R-30, 2026-12-31)` section; `## Source material` | item 4 required a two-card deck to lint "with exit 0 and print nothing", and the mandate said the proof "requires silence" on a fetch-shaped deck | item 4 is two clauses: the two-card deck exits 0 with stdout empty and exactly one `page_fill` warning naming the two empty slots; a four-card week exits 0 with stdout and stderr empty. The mandate says the same | The loop file `~/.hacf/vocabcard-hacf/loops/hacf-loop-02-deck-linter.md` (iteration 1 of 5, FAIL) recorded the item as unmet; the schema's `cards_per_page` minimum 4 and mandatory `week` make the old wording unsatisfiable for a two-card week, so the defect is the proof's wording, not the build. Re-measured this replan: both decks rc 0, the named single warning on the two-card deck, silence on the four-card deck. No mini-requirement, code, touch, oracle or other proof item changed; `depends_on` stays `OPR.0.3.0.1` |

### 5.13 Owed paperwork and carry-forwards

**Owed paperwork — recorded here, not done by this mission** (it touches `SPEC.md`, which resolve may not edit, and product docs no slice owns):

| Item | What is stale | What is owed |
|---|---|---|
| `SPEC.md:91, :195` | US-012 and the v1.0.0 CI metric still say "green on Python 3.9 and 3.12" | Change both to 3.10 and 3.12 |
| `docs/handoff/v1.0.0.md:13, :20` | "Run pytest … with Python 3.9 and 3.12"; "All CI checks green on Python 3.9 and 3.12" | The same change |
| `docs/handoff/VocabCard_Living_Master_Plan.md:13, :28` | "Python 3.9+ with Pillow and Playwright"; "Python 3.9 floor" | The same change |
| `docs/handoff/VocabCard_Master_Handoff.md:10, :19` | "Python 3.9+ rendering pipeline"; "Runtime Floor: Python 3.9+" | The same change |
| `docs/handoff/v0.1.0.md:7` | "pytest (Python >= 3.9)" | The same change |
| `deck.schema.json` `approval_hash` description | Says "the SHA-256 of the approved card text"; the seal now covers ten fields including the five provenance identity fields (R-12) | Reword when a version may touch the schema |
| `SPEC.md:175` | The risk row still describes the 3.9/3.10 conflict as open | Close it |

The 0.1.0 mission already recorded the decision (`missions/release-0.1.0/SPEC.md:337`: decision 1 makes the metric 3.10 and 3.12); only the source documents were never fixed.

**Carry-forwards — named so the next version inherits them, not discovers them:**

1. **No reading-level or age-of-acquisition signal.** v0.3.0's selection is edition routing, tag exclusion and the **sense-dominance commonness proxy** (R-29); it ties 5,137 of the staged index's 11,877 multi-sense words and can prefer a dominant part of speech's primary sense (measured on *right*). Kuperman AoA (§5.6) is the only cleared signal that would add a reading-level term, and it is unbuilt.
2. **No lock on the deck.** `--write` is single-writer by statement (R-15).
3. **Ranking cannot tell which sense an example illustrates** (R-08). A future fetcher that selects an example per sense, rather than per word, is the fix.
4. **The staged index is one edition and carries no register tags** (N-01), so the edition and exclusion paths are fixture-proven only.
5. **`n`-ordering and rendering.** Whether v0.4.0 prints `n` or position decides whether R-25's warning becomes an error.

## 6. Negative Constraints

- **DO NOT** read, download or bundle any norm table. Brysbaert 2014 and SUBTLEX-US are dropped; Kuperman AoA is unbuilt and unreachable from v0.3.0's CLI.
- **DO NOT** score a candidate on gloss count, gloss depth or any property the fetch document does not carry. The `structural` term is withdrawn (R-01) and must not reappear under another name without a measurement behind it.
- **DO NOT** call `sense_position` or `pos_dominance` a reading-level, concreteness or age-of-acquisition measure. They are a commonness proxy (R-29), and the document and the slice state what they do not capture.
- **DO NOT** compute `pos_dominance` over excluded candidates, and **DO NOT** let any scoring term read `candidate_index`: the term counts the eligible set after exclusion and fallback, and the pick must survive reordering of the `candidates` array.
- **DO NOT** add a field, enum or invariant to `deck.schema.json` in v0.3.0.
- **DO NOT** run a JSON Schema pass inside `lint.py`, or write a second deck loader: import `validate.load_deck`. The one permitted overlap is the two-line `n` uniqueness guard §5.7 explains.
- **DO NOT** duplicate the canonical hash: `lint.py` calls `approval_hash.py`'s function rather than recomputing a canonical form.
- **DO NOT** stamp a deck through a loader other than the canonical one without verifying the stamps through it (R-04).
- **DO NOT** introduce a float, a timestamp, a locale-dependent sort, a random tie-break or a model call into the selection; the rank document must be byte-identical for one document on one interpreter.
- **DO NOT** rewrite a definition or an example sentence. Selection is not authoring.
- **DO NOT** silently drop an ineligible candidate: record it in `excluded` with the reason.
- **DO NOT** claim a linter pass means the deck is publishable: lint answers provenance, licence, hash, ordering and page arithmetic, nothing about rendering or text quality.
- **DO NOT** render an approved card differently from its approval seal without invalidating the hash — the seal now covers the credits as well as the text (R-12).
- **DO NOT** cite any PROPOSED lore node as a constraint; none is approved.

## 7. Risks & Mitigation

| Risk | Impact | Mitigation |
|---|---|---|
| The grade term is a commonness proxy, not a grade model. | A word where the dominant part of speech's primary sense is not the teacher's choice — measured on *right*, where the adverb "Correctly." (40) beats the adjective "correct" (30). | The term, its weights and its limits are stated in §1, §1.1, §5.3 and the slice; `margin`, `tie` and every `component` are recorded (US9); the red team attacks the weighting before code. |
| The term still ties on some words. | 5,137 of 11,877 multi-sense words (43.25%) share a top score, and the final `input_order` tie-break decides them. | A tie is recorded (`selected.tie: true`, `selected.margin: 0`) and the tied indexes are named on stderr; the measured separation is a proof item; the limitation is a named carry-forward. |
| The exclusion rule never fires on the staged index (N-01). | "Exclusion protects K-12" read as proved when it is untested on real data. | The measured vocabulary is a proof item and §8's metric is restated; the rule is fixture-proven and kept for full editions. |
| The example term rewards the wrong sense's sentence (R-08). | A card's printed example illustrates another sense — the class the feature exists to prevent. | The term is renamed in intent to printability, `example_tokens` is recorded, and the carry-forward asks a future fetcher for per-sense examples. |
| Two loaders resolve a value differently (R-04). | A card stamped by `--write` that lint calls `hash_mismatch`. | `--write` verifies through the canonical loader and fails closed; a process test spans both tools. |
| `ruamel.yaml` round-trip reformats an authored deck (R-23). | A noisy diff, and a reviewer who distrusts the seal. | `typ="rt"`, atomic replace with fsync and mode preservation; the proof records the CRLF byte diff. |
| Unicode-version drift in the token rule (R-11). | Two interpreters produce different `example` scores. | The promise is per interpreter; the proof compares 3.10 and 3.12 and a divergence halts. |
| Exclusion removes every sense of a word. | No selection, or an empty card. | Fallback to all candidates plus a named warning; a selection always exists when `candidates` is non-empty. |
| A wrong-edition index ranks adult senses for a K-2 deck. | The headline product failure. | `edition.matches` covers the index and every candidate; warned by default and fatal under `--strict-edition`. |
| An exact-score tie depends on fetch's `ORDER BY`, which a later version changes. | Rankings shift without a code change here. | The grade score is order-independent (proved by the reversed *plant* document); the final tie-break is named `input_order` and the tie is recorded, so a shift is visible in a diff. |

## 8. Success Metrics

| Metric | Threshold | Command |
|---|---|---|
| Three contract suites | 100% pass, inline data only | `uv run pytest tests/test_disambiguate.py tests/test_approval_hash.py tests/test_lint.py` |
| The real *plant* document | Organism sense selected, `score: 40`, `margin: 10`, `tie: false`, components 10/20/10, three candidates at 40/30/20 | slice `03` proof, quoting the rank document and its stderr |
| The counterfactual | the reversed *plant* document selects the same organism sense at `candidate_index: 2` with the same `score: 40` and `margin: 10` | slice `03` proof, both `selected` blocks pasted |
| The grade term separates | 6,740 unique tops of 11,877 multi-sense words recorded with the tie count (5,137) and the margin distribution | slice `03` proof, quoting the read-only index computation |
| Seal round trip | `--write` then `lint` exits 0 on one commented deck | `tests/test_lint.py` case 13 |
| One-character edit | `lint.py` exits 1 with `hash_mismatch` | `tests/test_lint.py` case 2 |
| A fetch-shaped clean deck | Zero lint false positives | `tests/test_lint.py` case 4 |
| Determinism | Two runs byte-identical on stdout **and** stderr; 3.10 and 3.12 byte-identical on the fixture and the *plant* document | `tests/test_disambiguate.py` case 7; slice `03` proof |
| No tables, no network, no clock | `tables.aoa: "unavailable"`; AST test green over all three scripts | `tests/test_disambiguate.py` case 12 |
| Measured tag vocabulary | 32 distinct values recorded and the six-value exclusion set shown disjoint from them | slice `03` proof, quoting the query |
| One implementation each | Digest and loader `__code__` identity | `tests/test_approval_hash.py` case 11, `tests/test_lint.py` case 14 |

## Slices

<!-- BEGIN HACF GENERATED: slices -->
| id | slice | intent |
|---|---|---|
| OPR.0.3.0.1 | slices/01-approval-hash | Seal an approved card with a canonical SHA-256 over the ten fields that decide what it prints and credits, and stamp or re-stamp a deck only after the written bytes have been verified through the canonical loader. |
| OPR.0.3.0.2 | slices/02-deck-linter | Ask the questions the schema and the validator cannot — is the provenance filled, does each licence and id match its source, does every approved card still hash to its seal, and does each week fill its sheets — and answer with one sorted line per defect and an exit code a caller can act on. |
| OPR.0.3.0.3 | slices/03-sense-ranker | Select one candidate sense per word by edition routing, tag exclusion and a sense-dominance grade term, in a document that names the pick, every component, the margin, whether it was a tie, what was excluded and why, and the exact window that scored the example. |
| OPR.0.3.0.4 | slices/04-attribution-norm-table-scope | Record in DATA_ATTRIBUTION.md that Brysbaert 2014 concreteness and SUBTLEX-US dominance are dropped from the roadmap because their licence could not be established, leaving Kuperman 2012 AoA as the only gated and unread signal. |
<!-- END HACF GENERATED: slices -->

## Status

- compiled
