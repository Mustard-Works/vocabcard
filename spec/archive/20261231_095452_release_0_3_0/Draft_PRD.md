---
intent: 'Rank one word candidate senses deterministically for a grade band, lint an approved deck for provenance, licence and hash integrity, and stamp a tamper-evident SHA-256 approval hash over the five card text fields.'
hacf_schema: 1
hacf_type: SuperPRD
hacf_status: draft
lore_refs: []
---

# SuperPRD: v0.3.0 — Grade-Level Sense Ranking, Deck Linter & Approval Hash

## 1. Introduction and Goals

**Problem.** v0.1.0 validates a deck's shape; v0.2.0 supplies candidate senses with complete provenance,
in document order, and refuses to claim any one of them is right. Three things are still missing:

1. **A choice.** A word like *plant* has a factory sense and an organism sense. For k-2 the organism is
   the only usable one. Nothing today decides, so a builder picks by position and a K-2 deck can teach
   the wrong meaning.
2. **A gate.** A deck can pass `validate.py` with `definition_source: "   "` (the schema sets no minimum
   length on it), with an `example_license` that contradicts its `example_source`, or with an
   `approval_hash` that no longer matches the text it approves. Provenance completeness and licence
   correctness are semantic claims the JSON Schema cannot make, and the validator does not make them.
3. **A seal.** "Approved" has no teeth. A one-character edit to a signed-off definition is invisible.

**Solution (v0.3.0).** Three scripts and three test modules, no schema change:

1. `disambiguate.py` reads one `vocabcard.fetch/v1` document and ranks its candidates for a grade band
   by a documented integer score, selecting one. Same document, same band, same answer — no clock, no
   randomness, no model.
2. `approval_hash.py` computes the canonical SHA-256 over a card's five text fields, so approval is a
   fingerprint of the text rather than a checkbox.
3. `lint.py` runs after schema validation and asks the questions neither the schema nor the validator
   asks: is the provenance actually filled, does each licence match the source it is attached to, does
   every approved card still hash to its approval, is `n` unique and ascending, and does the card count
   fill the page's slots.

**Primary inputs and outputs.**

| | |
|---|---|
| Input | One fetch document (`vocabcard.fetch/v1`) plus a grade band; or one `deck.yaml` |
| Output | One rank document (`vocabcard.rank/v1`) on stdout; a stamp written into `deck.yaml`; lint diagnostics on stderr |

**The value loop.** A deck build runs `fetch_word.py` per word → `disambiguate.py` names the sense for
that band and says why in integers → v0.5.0 copies the selected sense's text and provenance into
`cards[i]` → a human edits the wording and runs `approval_hash.py --write` to seal the approved text →
`lint.py` refuses the deck if any seal is broken, any provenance hole remains, or any licence
contradicts its source. v0.4.0 then prints what the linter cleared.

**Deliberate absence.** v0.3.0 ranks, lints and hashes. It renders nothing, writes no skill, drafts no
text, and reads no third-party dataset. It does not replace `validate.py`: lint's first line of defence
is that the validator has already run.

**Owner question, answered.** The norm-table licence question was put on queue row
`qitem-20261231174217-03163abba60a9a73` (owner, mobile) and answered **A** — deterministic fallback
only — verbatim "A" at 2026-12-31 09:44 PST, relayed in `qitem-20261231174409-1c7bb58b46f71392`. No
norm table ships in v0.3.0, and none is read. §5.6 records the gated extension point for a later version
and what B or C would have changed.

## 2. Confidence Mandate

**Confidence in this draft: 9 of 10.** The contracts, the score table, the canonical hash form, the
lint rules and the test matrix are specified precisely enough to build and to attack, and the one owner
question is answered. Two remaining items are proof obligations rather than open questions, and one
uncertainty is about effect, not about the contract:

- **The real dump's tag vocabulary.** §5.3 excludes six tag values by exact case-folded match. That the
  real kaikki dump spells them exactly so is an *observed* claim the proof must record, not an assumed
  one — the same discipline v0.2.0 applied to the dump's field layout.
- **Round-trip fidelity of `--write`.** `approval_hash.py --write` edits the authored `deck.yaml` through
  ruamel's round-trip loader. That it preserves comments and key order on a real commented deck is a
  test obligation, not a promise.
- **Whether the chosen weights rank well on real candidates.** The 20/10 score is a documented,
  deterministic ordering; that it separates senses the way a teacher would on the real index is a
  quality question this version measures (§8) and does not claim.

**Settled and sourced — not reopened.** Python 3.10+, `uv` + committed `uv.lock`, every gate through
`uv run`; the frozen deck schema and its four invariants; nine provenance fields; the licence set
(code MIT, Wiktionary text CC-BY-SA 4.0, Tatoeba CC0-1.0, OEWN CC-BY-4.0 with two-party attribution);
the v0.2.0 fetch document shape; lore unapproved, none binding.

## 3. Scope

### In scope — v0.3.0 only

- `plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py`
- `plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py`
- `plugins/vocabcard/skills/vocab-core/scripts/lint.py`
- `tests/test_disambiguate.py`, `tests/test_approval_hash.py`, `tests/test_lint.py`
- New ledger nodes for the three modules, added by execute through `hyper_ledger.py`

Creating any other product file is a scope violation. No edit to `pyproject.toml`, `.gitignore`,
`deck.schema.json`, `validate.py` or `fetch_word.py` is required: `testpaths = ["tests"]` already
collects the new modules, and every dependency (`ruamel.yaml`, `jsonschema`, `hashlib`, `re`, `json`,
`unicodedata`) is already present or is stdlib.

### Out of scope

- **Norm tables** unless the owner answers B or C, and even then no dataset is read before its licence
  is cleared (§5.6, §6).
- **Rendering, fonts, PDFs, fit reports** — v0.4.0.
- **The skill chain** — v0.5.0. `disambiguate.py` is a script with a JSON contract; a skill wraps it later.
- **Starter decks** — v0.6.0.
- **Any schema change.** v0.3.0 adds no field, no enum and no invariant.
- **A second definition source.** v0.3.0 ranks Wiktionary-derived candidate senses only.
- **Writing card text.** `disambiguate.py` selects; it never rewrites a definition or an example.

## 4. User Stories (Atomic)

| ID | User Story | Acceptance Criteria | Priority |
|---|---|---|---|
| US-001 | As a deck builder, I want the grade-appropriate sense chosen so a K-2 *plant* is a living thing. | `disambiguate.py --grade-band k-2` on a fixture whose candidates are an organism sense and an industrial-building sense selects the organism; the rank document names `selected.candidate_index` and its score components. | P0 |
| US-002 | As a maintainer, I want the same input to always rank the same way. | Two runs on one document, and one run on a shuffled-but-same-content document, produce byte-identical output for the same band; ties resolve on the fetch document's own order, named as `tie_break: "input_order"`. | P0 |
| US-003 | As a reviewer, I want a deck built against the wrong edition to be visible. | A k-2 rank over a full-edition document reports `edition.matches: false` on stderr; with `--strict-edition` it exits 1. | P1 |
| US-004 | As a reviewer, I want an approved card's text to be tamper-evident. | Editing one character of an approved definition makes `lint.py` exit 1 naming the card; the hash is 64 lowercase hex characters over the five named fields. | P0 |
| US-005 | As a reviewer, I want provenance and licences checked, not merely present. | A whitespace-only `definition_source`, a `tatoeba-cc0` example licensed `CC-BY-4.0`, and an `agent_draft` example carrying a third-party licence each exit 1 with one named diagnostic. | P0 |
| US-006 | As a deck author, I want a draft deck to lint without being approved. | `lint.py --allow-draft` accepts null approval hashes and exits 0 when nothing else is wrong; without the flag each null is an error. | P0 |
| US-007 | As a maintainer, I want the page arithmetic right before a print. | A deck whose card count is not a multiple of `print.cards_per_page` warns, naming the orphan slots; `--strict` turns that warning into exit 1. | P1 |
| US-008 | As the person, I want nothing third-party read on my behalf. | With no table flag and no table file, the rank document records all three table signals `unavailable`, and a structural test proves none of the three scripts imports a network, clock or randomness module. | P0 |

## 5. Technical Specifications

### 5.1 Starting point (measured)

- **Base commit:** `a03b292` (`release: v0.2.0`), the tagged v0.2.0 release. OEWN ingestion is part of
  v0.2.0 as delivered; it is not a pending item this version works around.
- **Ledger:** nine nodes. `vocabcard`, `plugin_manifests`, `deck_schema` and `deck_validator` are
  `needs_review`; `project_dependencies`, `reuse_licensing`, `lexical_index`, `word_lookup` are `clean`;
  `lexical_contract_tests` is `dirty` and carries no `files:` entry.
- **Blast radius, measured for this version:**
  `python3 .agents/scripts/hyper_ledger.py impact --files plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py,plugins/vocabcard/skills/vocab-core/scripts/lint.py,plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py,tests/test_disambiguate.py,tests/test_lint.py,tests/test_approval_hash.py`
  → `nodes: []`, `blast_radius: []`, `unmapped:` all six paths. Every v0.3.0 file is new; no existing
  node's glob covers it, so execute **adds three nodes** and edits none. `deck_validator`'s glob is
  already narrowed to `validate.py` + `tests/test_schema.py`, so it must not claim these tests.
- **Code-graph backend:** `none` (`hyper_codegraph.py search` returns `status: "unsupported"`), so the
  blast radius above is the authoritative measurement, not a graph traversal.
- **Gate mode:** `interactive`. The one owner question is on the queue, not in conversation.
- **What exists to build on:** `fetch_word.py`'s `vocabcard.fetch/v1` document (candidates with
  `definition`, `example`, `needs_agent_draft`, `tags`, `glosses`, `edition`); `validate.py`'s loader
  and error style; `deck.schema.json`; 22-case contract suite in `tests/test_fetch_word.py`.

### 5.2 File inventory (exactly what v0.3.0 creates)

| Path | Purpose |
|---|---|
| `plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py` | Ranks a fetch document's candidates for a grade band (§5.3, §5.4) |
| `plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py` | Canonical SHA-256 over a card's five text fields; prints or stamps (§5.5) |
| `plugins/vocabcard/skills/vocab-core/scripts/lint.py` | Provenance, licence, hash, ordering and page arithmetic (§5.7) |
| `tests/test_disambiguate.py` | Ranker contract, inline fixtures only (§5.8) |
| `tests/test_approval_hash.py` | Canonical form, stamping, round-trip (§5.8) |
| `tests/test_lint.py` | Lint rules, including the one-character edit (§5.8) |

No other product file. `tests/fixtures/` and `tests/candidate_outputs/` stay untouched.

### 5.3 `disambiguate.py` contract

```
python3 plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py \
    --fetch <vocabcard.fetch.json|-> --grade-band <k-2|3-5|6-8|9-12|college|gre|custom> \
    [--strict-edition]
```

- **Input, not a query.** The document is read from a path or `-` (stdin). The script never opens
  SQLite and imports no database or network module: the fetch document is the whole input, so ranking
  is reproducible from a saved file and testable without an index.
- **Preconditions, each exiting 1 with one stderr line:**
  1. not valid JSON, or `schema != "vocabcard.fetch/v1"`;
  2. `found` is not `true`, or `candidates` is empty — there is nothing to choose between;
  3. `--grade-band` is not one of the seven enum values (exit 2, usage).
- **Edition routing is a precondition, not a score.** One index holds one kaikki edition, so every
  candidate in a document shares its edition and an edition term would be a constant. The script instead
  compares `index.edition` with the band's expected edition — `k-2`, `3-5` expect
  `simple-enwiktionary`; `6-8`, `9-12`, `college`, `gre` expect `enwiktionary`; `custom` expects nothing.
  A mismatch writes one stderr line and continues; `--strict-edition` makes it exit 1. The rank document
  records `edition.expected`, `edition.actual`, `edition.matches` either way. Rationale: the mismatch is
  a wrong-index fact the ranker cannot fix, and failing by default would block a deck over a defect the
  caller must fix by rebuilding the index.
- **Tag exclusion.** For `k-2`, `3-5`, `6-8` and `9-12` a candidate is ineligible when any of its tags,
  case-folded, is exactly one of
  `{obsolete, archaic, rare, vulgar, slang, dialectal}`. `college`, `gre` and `custom` exclude nothing.
  "K-12" means the four K-12 bands; adult bands keep rare and archaic senses on purpose, because a GRE
  deck needs them.
- **Never an empty deck.** When exclusion would remove every candidate, all candidates become eligible
  again, the document records `exclusion.fallback: true`, and one stderr warning names the tags. A word
  with only a rare sense still ranks; the human sees the warning.
- **Score** — integer only, no floats anywhere in the document:

  | Component | Applies | Points |
  |---|---|---|
  | `structural` | `k-2`, `3-5`, `6-8` only | 20 when `len(glosses) == 1`, else 0 |
  | `example` | every band | 10 when the candidate's `example.text` — the sentence the fetch chain already selected — is clean, contains the word as a token, and is 6–18 whitespace tokens long; else 0 |
  | `aoa`, `concreteness`, `dominance` | only when a cleared table is loaded (§5.6) | 0 in v0.3.0; the signal is absent, not zero-scored |

  A gloss array of depth 1 is the marker of a single, focused definition; deeper arrays are a sense
  split the card cannot print. The structural term is zero for `9-12`, `college` and `gre` because a
  fuller definition is appropriate there, not a defect.
- **"Clean" example, defined:** `text` equals `text.strip()`, holds no control character (no code point
  below `0x20` and none from `0x7F` to `0x9F`), and tokenises by the same rule v0.2.0 fixed — a maximal
  run of `str.isalnum()` characters, compared after `str.casefold()` — so `Plant` matches `plant` and
  `planted` does not. This reuses that rule rather than inventing a second notion of "contains the word".
- **Tie-break, total and documented:** higher score first; then lower position in the document's
  `candidates` array. The array is already ordered by `source_edition, pos, etymology_number,
  sense_index`, so the final tie-break is the dictionary's own sense order — a defensible default, and
  it means a tie never depends on a hash, a dict order or a locale.
- **Output** is one `vocabcard.rank/v1` document on stdout (§5.4), `sort_keys=True`, UTF-8, one trailing
  newline, nothing else. Diagnostics go to stderr.
- **Exit codes:** 0 ranked; 1 input or precondition failure, or `--strict-edition` mismatch; 2 usage.
- **Determinism:** no `time`, `random`, `datetime`, `uuid`, `os.environ` read, and no network import at
  module level or inside a function. Proven structurally by test, as v0.2.0 proved its download path.

### 5.4 The rank document (`vocabcard.rank/v1`)

```json
{
  "schema": "vocabcard.rank/v1",
  "word": "plant",
  "word_key": "plant",
  "grade_band": "k-2",
  "edition": {"expected": "simple-enwiktionary", "actual": "simple-enwiktionary", "matches": true},
  "scoring": {
    "tie_break": "input_order",
    "tables": {"aoa": "unavailable", "concreteness": "unavailable", "dominance": "unavailable"},
    "weights": {"structural": 20, "example": 10}
  },
  "exclusion": {"applied": true, "tags": ["obsolete","archaic","rare","vulgar","slang","dialectal"], "fallback": false},
  "selected": {
    "candidate_index": 0, "sense_index": 0, "pos": "noun", "score": 30,
    "components": {"structural": 20, "example": 10},
    "definition": "Any of various organisms that grow in soil or water."
  },
  "ranked": [
    {"candidate_index": 0, "sense_index": 0, "pos": "noun", "score": 30,
     "components": {"structural": 20, "example": 10},
     "definition": "Any of various organisms that grow in soil or water."}
  ],
  "excluded": [{"candidate_index": 1, "tags": ["rare"], "definition": "A factory or manufacturing works."}]
}
```

- Every number is an integer. There is no float, no duration and no timestamp, so two runs are
  byte-identical and a diff is meaningful.
- `ranked` holds eligible candidates, best first; `excluded` holds the rest with the tags that removed
  them, so nothing is silently dropped.
- `definition` repeats the selected gloss so a reader need not re-open the fetch document. It is a
  copy, never a rewrite.

### 5.5 `approval_hash.py` contract

```
python3 plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py <deck.yaml> \
    [--write] [--re-approve]
```

- **The canonical form.** A JSON object with exactly five keys —
  `definition`, `example_sentence`, `example_source`, `part_of_speech`, `word` — serialised with
  `json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)`, encoded UTF-8, hashed
  with `hashlib.sha256`, rendered as 64 lowercase hex characters. `example_source` is read from
  `provenance.example_source`.
- **Normalisation is Unicode NFC and nothing else.** No strip, no whitespace collapse: the acceptance
  criterion is that a one-character edit invalidates the hash, and collapsing runs would let an inserted
  space through. NFC is applied so that identical-looking text typed by different input methods seals
  the same; the parsed YAML value, not the file bytes, is hashed, so line folding is already resolved by
  the loader and cannot differ between approve and lint time.
- **Default mode prints one line per card** to stdout:
  `card 3: <64-hex> null|match|MISMATCH`.
- **`--write`** stamps cards whose `approval_hash` is null and leaves every other card alone. The deck is
  re-read with `ruamel.yaml`'s round-trip loader (`typ="rt"`) so comments and key order survive, written
  to a sibling temporary file and published with `os.replace`, so a failure never leaves a half-written
  deck. Each stamp is announced on stderr as `card N: stamped <hex>`.
- **`--re-approve`** is required when any non-null hash mismatches; with it, mismatched cards are
  re-stamped and each is announced as `card N: re-approved <old> -> <new>`. Without it, a mismatch exits
  1 and nothing is written. The flag authorises a re-stamp across the whole deck, and only the cards that
  need one are touched, each named in the report, so no card is re-sealed silently.
- **A card missing any of the five fields, or whose `example_source` is not one of the four enum values,
  exits 1** naming the card and the field. Approval of an incomplete card is not a thing the tool will
  fake.
- **It does not validate.** No JSON Schema run, no semantic invariants: `validate.py` and `lint.py` own
  those. This keeps one contract in one place and keeps the sealer usable on a deck the validator has
  already passed.
- **Exit codes:** 0 sealed or reported; 1 a mismatch without `--re-approve`, or a malformed card; 2 usage.

### 5.6 The norm tables: a gated extension point

The owner's answer **A** settles this version: v0.3.0 ships no table and reads no dataset. The document
shape is fixed now so that a later version is an addition, not a redesign:

```
--aoa <path> --concreteness <path> --dominance <path>
```

In v0.3.0 these flags do not exist on the CLI. When one is added, the signal contributes an integer
bucket and a per-band weight, and `scoring.tables` reports `"loaded"` with its path and digest instead
of `"unavailable"`. The weights and buckets are specified here so the future version cannot invent a
different scale:

| Signal | Bucket from | Weight by band |
|---|---|---|
| `aoa` | mean age-of-acquisition of the candidate's content tokens: 3 at ≤6.0 years, 2 at ≤9.0, 1 at ≤12.0, else 0 | k-2/3-5 10, 6-8 5, 9-12/college/gre 2 |
| `concreteness` | mean concreteness: 3 at ≥4.0 of 5, 2 at ≥3.0, 1 at ≥2.0, else 0 | k-2/3-5 10, 6-8 5, 9-12/college/gre 2 |
| `dominance` | 1 when the candidate's pos equals the word's dominant pos in the table, else 0 | every band 15 |

A token absent from a table contributes nothing and is not counted as zero; a candidate with no token
found is recorded as `no_data` rather than scored as maximally abstract. **Under B**, only `--aoa` is
added and only Kuperman 2012 (NoRaRe, CC-BY 4.0) may be read. **Under C**, v0.3.0 does not start until
the person states the Brysbaert and SUBTLEX-US verdicts. In every case the rule is unchanged: the licence
statement is read first, the data second, and no data file is committed while its licence is unclear.

### 5.7 `lint.py` contract

```
python3 plugins/vocabcard/skills/vocab-core/scripts/lint.py <deck.yaml> \
    [--allow-draft] [--strict]
```

- **It runs after `validate.py` and does not repeat it.** No JSON Schema pass and no re-implementation
  of the validator's loader or error machinery. It loads the deck with the same pinned loader and, if
  the document is not shaped like a deck (no `cards` list, a card without a `provenance` object), exits
  1 with one line: `(document): not a deck lint can read; run validate.py first`.
- **The one deliberate overlap, and why.** `n` uniqueness is a schema invariant `validate.py` already
  checks. Lint re-asserts it in two lines because lint can be run on its own — the v0.5.0 review skill
  and a human both will — and a duplicate `n` changes what every later diagnostic means. The finding
  validate cannot make is the second half: `n` must also ascend in deck order, because the renderer
  derives each card's printed ordinal from its position, so a deck ordered 1, 3, 2 prints the wrong
  number on the last card while passing the schema.
- **Errors (exit 1):**

  | Rule | Diagnostic |
  |---|---|
  | `approval_hash` null and `--allow-draft` absent | `cards[i].approval_hash: not approved` |
  | `approval_hash` present and not equal to the recomputed digest | `cards[i].approval_hash: does not match the card text (hash_mismatch)` |
  | a provenance string is empty after `strip()` | `cards[i].provenance.<field>: empty (provenance_incomplete)` |
  | `definition_license` is not `CC-BY-SA-4.0` | `cards[i].provenance.definition_license: expected CC-BY-SA-4.0, found <x>` |
  | `example_license` contradicts `example_source` | `cards[i].provenance.example_license: <source> requires <licence>, found <x>` |
  | `n` repeats an earlier card | `cards[i].n: duplicate <n> (n_unique)` |
  | `n` is smaller than a preceding card's | `cards[i].n: <n> is out of order after <previous> (n_ascending)` |

  Licence comparison case-folds and strips both sides. The required licence by source is
  `wiktionary → CC-BY-SA-4.0`, `tatoeba-cc0 → CC0-1.0`, `oewn-2026 → CC-BY-4.0`; an `agent_draft`
  example must carry the deck's own `source_policy.license` and must not claim one of those three
  third-party licences. Only one definition source exists in v0.3.0 (Wiktionary-derived text), so a
  different `definition_license` is either wrong or a new source this linter has not been taught.
- **Warnings (exit 0, or 1 with `--strict`):**
  - `cards[i].provenance.example_source: agent_draft, not yet approved` — the example is synthetic and
    the card carries no approval hash.
  - `print: <n> cards leave <r> empty slot(s) on the last page at cards_per_page=<k> (page_fill)` when the
    count is not an exact multiple. The renderer would print blank cards; naming the remainder is what
    lets the author add or drop one.
- **One hash implementation.** `lint.py` loads `approval_hash.py` from its own directory with
  `importlib.util.spec_from_file_location` and calls its digest function. Two copies of a canonical form
  drift; one cannot.
- **Output.** Errors use `validate.py`'s `path: message` shape and sort by `(path, message)`. Warnings
  are prefixed `warning: ` and sort after errors. Every line is escaped to one terminal line with the
  same `escape_message` rule. A clean deck prints nothing.
- **Exit codes:** 0 clean or warnings only; 1 any error, or `--strict` with a warning; 2 usage.

### 5.8 Test plan

Every case builds its own input inline in `tmp_path` or as a literal string; the suite reads no fixture
directory and commits no data. Scripts are called as processes for contract cases and imported by path
where a function-level test is clearer — the pattern `tests/test_schema.py` already uses.

`tests/test_disambiguate.py`

| # | Case | Expectation |
|---|---|---|
| 1 | Organism vs factory fixture, `k-2` | Organism selected; `selected.score` and components as expected; exit 0 |
| 2 | Same fixture, `gre` | Both eligible (no tag exclusion); a higher `example` score can win; document records the reason in integers |
| 3 | Candidate tagged `rare`, bands `k-2`…`9-12` | Ineligible, listed in `excluded` with its tag |
| 4 | Candidate tagged `rare`, bands `college`, `gre` | Eligible |
| 5 | Every candidate tagged | `exclusion.fallback: true`, warning, still a selection, exit 0 |
| 6 | Tie on score | Earlier `candidate_index` wins; `tie_break` says `input_order` |
| 7 | Same document twice, and a re-serialised copy | Byte-identical stdout |
| 8 | Full-edition document with `k-2` | `edition.matches: false` and a stderr line; exit 0; with `--strict-edition`, exit 1 |
| 9 | `found: false`, empty `candidates`, wrong `schema`, unparsable JSON | Exit 1, one stderr line each, no stdout |
| 10 | Example of 5, 6, 18, 19 whitespace tokens containing the lemma | Bonus at 6 and 18 only; `planted` never counts as the lemma |
| 11 | Structural no-network/clock/randomness | No `socket`, `urllib`, `http`, `requests`, `time`, `random`, `datetime`, `uuid` import in any of the three scripts |

`tests/test_approval_hash.py`

| # | Case | Expectation |
|---|---|---|
| 1 | Known-answer vector | The test builds the canonical JSON itself and hashes it with `hashlib`; the tool's digest equals it |
| 2 | NFC vs decomposed spelling of the same text | Equal digests |
| 3 | One inserted space, one changed character | Different digests |
| 4 | Field order and `example_source` location | Key order in the deck does not matter; `example_source` is read from `provenance` |
| 5 | `--write` on a deck of null hashes | Every card stamped, comments and key order preserved, document otherwise equal |
| 6 | `--write` over an existing correct hash | Unchanged; card reported `match` |
| 7 | `--write` over a mismatch | Exit 1, file untouched; with `--re-approve`, re-stamped and the change reported |
| 8 | Card missing a field, or `example_source: invented` | Exit 1 naming the card and field; nothing written |
| 9 | Write failure mid-way (read-only directory) | Original deck byte-identical; no temporary file left |

`tests/test_lint.py`

| # | Case | Expectation |
|---|---|---|
| 1 | Clean approved deck | Exit 0, no output |
| 2 | **One character edited in an approved definition** | Exit 1, `hash_mismatch` naming the card |
| 3 | Null hash, with and without `--allow-draft` | Error without, clean with |
| 4 | `definition_source: "   "` | `provenance_incomplete` |
| 5 | `definition_license: GPL-3.0` | Error naming expected and found |
| 6 | `example_source: tatoeba-cc0` with `CC-BY-4.0` | Error naming the required licence |
| 7 | `example_source: agent_draft` with the deck's own licence, unapproved | Warning; exit 0; exit 1 under `--strict` |
| 8 | `example_source: agent_draft` with `CC-BY-SA-4.0` | Error: a third-party licence on a synthetic example |
| 9 | Duplicate `n`, and `n` out of order | One error per defect |
| 10 | 10 cards at `cards_per_page: 4` | Warning naming 2 orphan slots |
| 11 | Non-deck document | One line, exit 1, no traceback |

### 5.9 Blast radius and execution checklist

1. Add nodes `sense_ranker` (`disambiguate.py`, `tests/test_disambiguate.py`), `deck_linter`
   (`lint.py`, `tests/test_lint.py`) and `approval_hash` (`approval_hash.py`,
   `tests/test_approval_hash.py`) with `hyper_ledger.py ensure-node`; `member_of: [vocabcard]`;
   `sense_ranker.depends_on: [word_lookup]`; `deck_linter.depends_on: [deck_schema, approval_hash]`.
2. Build `approval_hash.py` first — `lint.py` imports it, so its canonical form must be fixed before the
   linter is written.
3. Build `lint.py`, then `disambiguate.py`; each with its test module and `uv run pytest`.
4. Prove the real-dump tag vocabulary: against the staged `.cache/index.sqlite`, run
   `fetch_word.py --word plant` and record the observed tag strings, so §5.3's exclusion set is
   measured rather than assumed.
5. Do not touch `spec/compiled/architecture.yml` by hand; the ledger script is the only writer.

### 5.10 Dependencies

Runtime: `ruamel.yaml` (already pinned), Python stdlib `argparse`, `hashlib`, `json`, `re`, `sys`,
`unicodedata`. Test: `pytest` (already in the dev group). No new dependency, no network module, no model
call.

## 6. Negative Constraints

- **DO NOT** read, download or bundle any norm table until its licence statement has been read and
  cleared by the person. Reading the data is the forbidden step; reading the licence is the check.
- **DO NOT** add a field, enum or invariant to `deck.schema.json` in v0.3.0.
- **DO NOT** run a JSON Schema pass inside `lint.py`, or copy `validate.py`'s loader and error
  machinery; the one permitted overlap is the two-line `n` uniqueness guard §5.7 explains.
- **DO NOT** duplicate the canonical hash: `lint.py` imports `approval_hash.py`'s function rather than
  recomputing a second canonical form.
- **DO NOT** introduce a float, a timestamp, a locale-dependent sort, a random tie-break or a model call
  into the ranking; the rank document must be byte-identical across runs.
- **DO NOT** rewrite a definition or an example sentence. Selection is not authoring.
- **DO NOT** silently drop an ineligible candidate: record it in `excluded` with the reason.
- **DO NOT** write a deck when a hash mismatches and `--re-approve` was not given.
- **DO NOT** claim a linter pass means the deck is publishable: lint answers provenance, licence, hash,
  ordering and page arithmetic, nothing about rendering or text quality.
- **DO NOT** cite any PROPOSED lore node as a constraint; none is approved.

## 7. Risks and Mitigation

| Risk | Impact | Mitigation |
|---|---|---|
| The real dump's tag spellings differ from the six excluded values. | Exclusion silently never fires; a k-2 deck can pick a rare sense. | §5.9 step 4 records observed tags from the staged index; the proof asserts a non-zero exclusion count on at least one real word. |
| Whitespace or Unicode drift makes a good card fail its hash. | A false tamper alarm on an untouched card. | NFC only, and approve and lint share one implementation; the round-trip writer is tested against a commented deck. |
| `ruamel.yaml` round-trip reformats an authored deck. | The deck's diff is noise; a reviewer distrusts the seal. | `typ="rt"`, atomic replace, and a test that the document parses equal and comments survive. |
| Exclusion removes every sense of a word. | No selection, or an empty card. | Fallback to all candidates plus a named warning; a selection always exists when `candidates` is non-empty. |
| The ranker answers confidently on a wrong-edition index. | A k-2 deck built from the full edition ranks adult senses. | `edition.matches` is recorded and warned; `--strict-edition` makes it a failure; lint records provenance for the review. |
| The "plant" acceptance case is proved only on an inline fixture. | The real index may not carry both senses, so the headline claim looks stronger than it is. | The fixture proves the rule; the proof records the real index's actual *plant* candidates and which one the ranker picks, and says which senses the dump carried. |
| A tie depends on fetch's `ORDER BY`, which a later version changes. | Rankings shift without a code change here. | The tie-break is named `input_order` in the document, so a shift is visible in a diff rather than silent. |
| A future version adds a table on an unclear licence. | The repository becomes unpublishable. | §5.6 and §6 gate each table on a read licence statement, one at a time. |

## 8. Success Metrics

| Metric | Threshold | Command |
|---|---|---|
| Ranker and linter contract suites | 100% pass, inline data only | `uv run pytest tests/test_disambiguate.py tests/test_approval_hash.py tests/test_lint.py` |
| Polysemous *plant*, k-2 | Organism sense selected | `tests/test_disambiguate.py` case 1 |
| One-character edit to an approved definition | `lint.py` exits non-zero | `tests/test_lint.py` case 2 |
| Determinism | Two runs byte-identical; no float or timestamp in the document | `tests/test_disambiguate.py` case 7 |
| No tables, no network, no clock | All three signals `unavailable`; structural import test passes | `tests/test_disambiguate.py` case 11 |
| Real-dump exclusion vocabulary | Observed tag strings recorded; at least one real word excludes at least one sense | §5.9 step 4 evidence in the slice proof |
| Rank sanity on the real index | Three real words across two bands: the selected `candidate_index`, score and full candidate list recorded, so a reader can check the pick rather than trust it | slice proof, quoting the rank documents |
