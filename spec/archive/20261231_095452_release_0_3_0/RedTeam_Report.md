---
hacf_type: RedTeamReport
hacf_schema: 1
feature: v0.3.0
reviewed_prd: spec/active/Draft_PRD.md
reviewed_commit: 201b605
base_commit: a03b292
reviewer: spec-red-team@vocabcard-hacf
date: 2026-12-31
findings: 28
---

# Red Team Report — v0.3.0 Grade-Level Sense Ranking, Deck Linter & Approval Hash

## 0. What this review is and what it rests on

**Artifact reviewed.** `spec/active/Draft_PRD.md` at `201b605`, against base `a03b292`.

**Method and measurements taken (all read-only).**

| Check | Command | Result |
|---|---|---|
| Blast radius for the six v0.3.0 paths | `hyper_ledger.py impact --files …` | `nodes: []`, `blast_radius: []`, `unmapped` all six — the PRD's §5.1 claim holds |
| Ledger population | `hyper_ledger.py show` | 9 nodes; `deck_validator`'s glob is `validate.py` + `tests/test_schema.py` as claimed |
| Code-graph backend | `hyper_codegraph.py search --pattern plant` | `backend: "none"` — so the blast radius is the authoritative measurement, as §5.1 says |
| Lore | `hyper_lore.py list --json` | 33 nodes, **all PROPOSED, all `origin: agent`, zero CANON** — none binding, so no finding here rests on lore |
| Frozen v0.1.0/v0.2.0 code | read only | the ranker's and linter's inputs are derived from code paths cited per finding |

**Not done, deliberately.** No third-party dataset was read: no norm table, no staged archive, no query against `.cache/index.sqlite`. Every claim about real-dump behaviour below is derived from the frozen v0.2.0 code that will produce the ranker's input (`index_kaikki.py`, `fetch_word.py`), not from a measured dump. Where a claim needs the dump, §5.9 step 4 is what will settle it, and that is named.

**Severity key.** **Blocker** — the PRD cannot be executed as written; resolve must reword or decide before build. **High** — the built thing will be wrong or the contract is self-contradictory; resolve should settle it. **Medium** — a real failure mode with a cheap fix. **Low** — precision or a documentation defect.

## 1. Findings — summary

| ID | Sev | PRD § | Finding |
|---|---|---|---|
| R-01 | **Blocker** | §5.3 | The `structural` term claims to read gloss *depth*; the frozen index already flattened it away, so the term cannot be built as described and pays the 20-point bonus to exactly the population it says to reject |
| R-02 | **High** | US-002, §5.3 | "A shuffled-but-same-content document produces byte-identical output" is unsatisfiable against the documented tie-break |
| R-03 | **High** | US-001, §5.3–5.4 | The score carries no grade signal; *plant* is won by dictionary order, and the document records no margin, so a coin-flip pick reads as confident |
| R-04 | **High** | §5.5, §5.7 | `--write` hashes an `rt`-parsed value and lint re-hashes a `safe`-parsed one; the PRD asserts they cannot differ and no test spans them |
| R-05 | **High** | §5.7, test_lint 7/8 | The `agent_draft` licence rule is self-contradictory on the only licence a Wiktionary-derived deck may carry |
| R-06 | **High** | §5.7 | The blanket "provenance string empty after strip" rule flags `example_id: null` and `modifications: ""`, both schema-legal and present on every fetch-built card |
| R-07 | **High** | §5.8 | The test matrix is composed of inline fixtures the author writes, so R-01…R-06 can all be green; there is no cross-module case |
| R-08 | Med | §5.3 | The `example` term scores a sentence the ranker did not choose, and the fetch chain's shortest-first/first-in-dump rules systematically miss its window |
| R-09 | Med | §5.3–5.4 | Ordering of `excluded`, of `exclusion.tags` and of the fallback warning is unspecified; a set of strings iterates in hash-randomised order per process |
| R-10 | Med | §5.3 | The ranker necessarily re-implements the v0.2.0 tokeniser; "reuses that rule" is semantic, not code, and no test asserts the two agree |
| R-11 | Med | §5.3, §2 | `str.isalnum()`/`str.casefold()` change between Unicode versions while the PRD guarantees byte-identical output on Python 3.10+ |
| R-12 | Med | §5.5, §6 | The seal covers five strings, not the card: `example_id`, `definition_url`, `definition_license` edits reach the printed credits unsealed |
| R-13 | Med | §5.5, US-004 | "Any edit invalidates the hash" is false: NFC-equivalent rewrites hash the same by design |
| R-14 | Med | §5.5 | Non-string fields and unencodable values are unspecified — a YAML int or a lone surrogate is a traceback, not the documented exit 1 |
| R-15 | Med | §5.5, §5.8 case 9 | `os.replace` without fsync, the temp file's mode replacing the deck's, and no concurrency statement |
| R-16 | Med | §5.7 | `example_id` is never checked against `example_source`, though the schema allows any nullable string |
| R-17 | Med | §5.7 | Lint's loader failure paths and input caps are unspecified, so a duplicate key or a 900 MB deck is a traceback |
| R-18 | Med | §5.7, US-007 | Page-fill arithmetic is deck-global, but cards carry `week` and a sheet is one week |
| R-19 | Med | US-008, §5.8 case 11 | The structural determinism test checks `import` statements only, while §5.3 also forbids an `os.environ` read |
| R-20 | Low | §5.4 | `exclusion.applied`/`tags` for `college`, `gre` and `custom` are unspecified |
| R-21 | Low | §5.3 | The edition check trusts `index.edition` over the candidates' own `edition` field |
| R-22 | Low | §5.3 | stdin/stdout encoding is unspecified, unlike `fetch_word.py`'s explicit bytes path |
| R-23 | Low | §5.5, §7 risk 3 | `--write` re-emits the whole document through ruamel, so EOLs and scalar styles can change; "document otherwise equal" is parsed equality only |
| R-24 | Low | §5.5 | Default-mode exit code on `MISMATCH`, and `--re-approve` without `--write`, are undefined |
| R-25 | Low | §5.7 | `n` ascending is a fifth authoring constraint not in the schema's named invariants, and the schema says ordinals come from position |
| R-26 | Low | §5.7 | `--strict` collapses warnings and errors into one exit code |
| R-27 | Low | §5.7 | The accepted licence literal is SPDX-only but the diagnostic does not say so, and `grade_band: custom` is forced to claim Wiktionary provenance |
| R-28 | Low | §5.1 | The measured baseline misstates two ledger node statuses (`vocabcard`, `plugin_manifests` are `dirty`, not `needs_review`) |

Counts: **1 Blocker, 6 High, 12 Medium, 9 Low.**

---

## 2. §1 Introduction and Goals

### Analysis

* **Clarifying Questions:** The "value loop" says v0.5.0 copies the selected sense's text and provenance into `cards[i]`. What copies: `ranked[0]`, or a human choice from `ranked`? The document selects one, but the loop implies a person still chooses, and nothing in the rank document marks the difference between "the ranker's pick" and "the picked sense a human accepted".
* **What-If Scenarios:** A deck built word-by-word from rank documents, where one word tied and the tie went the wrong way. Nothing in the deck records *why* that sense was chosen, so the reviewer sees only the definition. This is the product failure the feature exists to prevent, and it is invisible at review time (see R-03).
* **Points for Improvement:** Treat the rank document as an **artifact of record**, not only a stdout convenience: it already carries every score component. Adding a margin is cheap now (R-03) and impossible to reconstruct from a deck later.

---

## 3. §2 Confidence Mandate

### Analysis

* **Clarifying Questions:** The mandate calls round-trip fidelity of `--write` a "test obligation, not a promise" — but the *read* side of that round trip is a different loader from the write side (R-04). Is the obligation "ruamel preserves comments", or "the value lint re-reads hashes to what `--write` stamped"? Only the second is the guarantee the product needs.
* **What-If Scenarios:** The two open items in this section are both satisfiable on paper and both unverified in the test table. A 9/10 confidence that rests on two unproven obligations, one of which (the loader symmetry) the draft does not name, is one point too high.
* **Points for Improvement:** Replace "round-trip fidelity ... is a test obligation" with the specific assertion (R-04, R-23), and add the third obligation the draft is missing: *the token rule the ranker uses is the token rule v0.2.0 fixed* (R-10).

---

## 4. §3 Scope

### Analysis

* **Clarifying Questions:** "No edit to … `fetch_word.py` is required" is true only if the ranker can do its job from the existing document. R-01 shows the `structural` term cannot; R-21 shows the edition check trusts the wrong field. If resolve keeps either term, the scope statement becomes false.
* **What-If Scenarios:** A build that quietly adds a field to the fetch document to recover gloss depth — a scope violation that also changes a frozen v0.2.0 contract, and would not be caught because no test asserts the document's shape against v0.2.0's.
* **Points for Improvement:** Name the v0.2.0 document fields the ranker is allowed to depend on, and add a contract test that the ranker rejects a document with an unexpected/missing field rather than defaulting silently.

---

## 5. §4 User Stories

### Analysis

* **Clarifying Questions:** US-002 — does "shuffled-but-same-content" mean the JSON *keys* reordered, or the `candidates` *array* reordered? The first is true and testable; the second is false by design (§5.3 tie-break) and would also change every `candidate_index` in the output. **R-02 (High).** Cite: US-002; §5.3 "Tie-break, total and documented"; §5.4 `selected.candidate_index`, `ranked[].candidate_index`.
* **Clarifying Questions:** US-001 says the rank document "names `selected.candidate_index` and its score components". Does the acceptance case require that the organism sense wins *on its own merits* (a higher score) or merely that it is selected? Today those differ: with equal components the pick is dictionary order. State which. **R-03.**
* **What-If Scenarios:** US-005's third clause — "an `agent_draft` example carrying a third-party licence … exits 1" — and the licence rule behind it collide with the deck's own mandated licence. **R-05 (High).** Cite: US-005; §5.7 licence paragraph; test_lint cases 7 and 8; schema `source_policy.license`; `DATA_ATTRIBUTION.md:11` and `SPEC.md:163` (every Wiktionary-derived deck is `CC-BY-SA-4.0`).
* **What-If Scenarios:** US-004 "Editing one character of an approved definition makes `lint.py` exit 1". True for a character that survives NFC; false for an NFC/NFD respelling, which is a multi-byte edit that does *not* break the seal. **R-13.** Cite: US-004; §5.5 "Normalisation is Unicode NFC and nothing else".
* **Points for Improvement:** Add US-002 as reworded, and add a story the set is missing: *"As a reviewer, I want to see when the ranker could not separate two senses, so I know when to decide myself."* That is the only thing that makes the "plant" claim honest at scale (R-03).

---

## 6. §5.1–5.2 Starting point and file inventory

### Analysis

* **Clarifying Questions:** §5.1 says `vocabcard`, `plugin_manifests`, `deck_schema` and `deck_validator` are `needs_review`. **R-28 (Low).** Measured: `spec/compiled/architecture.yml:5` (`vocabcard: dirty`) and `:19` (`plugin_manifests: dirty`); only `:37` and `:59` are `needs_review`. A baseline that misstates the ledger will be copied into the mission.
* **What-If Scenarios:** Execute adds three nodes with `member_of: [vocabcard]`. If `deck_linter.depends_on: [deck_schema, approval_hash]` is transcribed as written, `approval_hash` carries no dependency at all, though its canonical form is defined entirely by five `deck_schema` card properties. A later schema rename would not flag it.
* **Points for Improvement:** Correct R-28; add `approval_hash.depends_on: [deck_schema]`. The six unmapped paths are confirmed, so "execute adds three nodes and edits none" is right.

---

## 7. §5.3 `disambiguate.py` contract

### Analysis

* **Clarifying Questions:** The `structural` term is defined as `20 when len(glosses) == 1`, justified by "A gloss array of depth 1 is the marker of a single, focused definition; deeper arrays are a sense split". **R-01 (Blocker).** The ranker's input can never carry a deeper array. `index_kaikki.py:424-431` (`json_array(values, str)`) stores `glosses_json` keeping only entries `isinstance(value, str)`, and `fetch_word.py:234` filters the same way again. A nested sub-gloss list is therefore not in the fetch document at all. Consequences: (a) `len(glosses) == 1` means "the dump had exactly one top-level *string* gloss", not "depth 1"; (b) a sense whose glosses *do* contain nested children still arrives as one string and receives the bonus — the term pays out on the shape it was written to reject; (c) `glosses_are_usable` (`index_kaikki.py:434-440`) requires `glosses[0]` to be a string, so a sense whose only top-level entry is a nested list is not indexed and never appears as a candidate at all. None of this can be fixed inside v0.3.0's file budget (§3: no edit to `index_kaikki.py` or `fetch_word.py`). Resolve must either restate the term as what it actually measures and accept it as weak, or drop it, or authorise a v0.2.0 change — and say which.
* **Clarifying Questions:** Which sense does the ranker rank — the array order or the `sense_index`? The tie-break is "lower position in the document's `candidates` array", and §5.3 calls that "the dictionary's own sense order". It is not: `fetch_word.py:279` orders by `source_edition, pos, etymology_number, sense_index`, so `pos` sorts **alphabetically** (`adj` before `noun`). A noun/verb word with equal scores prefers the adjective sense. Say "the fetch document's order, which groups by part of speech alphabetically", not "the dictionary's own order".
* **Clarifying Questions:** `exclusion.applied` and `exclusion.tags` are only illustrated for k-2. For `college`, `gre` and `custom` nothing is excluded — is `tags` `[]` and `applied` `false`, or the six-tag list with `applied: false`? **R-20 (Low).**
* **Clarifying Questions:** Is the edition check on `index.edition` alone sufficient? Each candidate carries its own `edition` (`fetch_word.py:253`). A hand-edited or concatenated document can carry candidates from a different edition while `index.edition` says otherwise, and the ranker would report `matches: true`. **R-21 (Low).**
* **What-If Scenarios:** Two candidates score 30/30 — both carry one top-level gloss and a clean containing example. The tie goes to the earlier etymology. For *plant* in the simple edition that is very likely the organism sense, so US-001 passes; for a word whose k-2 sense is the *second* etymology it silently picks the adult sense, with a perfect-looking 30/30 in the document. That is the "class of failures" the *plant* case does not cover. **R-03 (High).** Cite: US-001; §5.3 score table; §5.4 (no margin, no near-tie marker); §7 risk row "The 'plant' acceptance case is proved only on an inline fixture"; §2's admission that weight quality is measured, not claimed.
* **What-If Scenarios:** A word with no example anywhere (`needs_agent_draft: true`) scores `structural` only, so every such word is decided by input order. The document cannot distinguish "no example existed" from "an example existed and failed the window". **R-08 (Medium).** Cite: §5.3 example row; `fetch_word.py:134-141` (`first_dump_example` takes the dump's first non-empty text) and `:41-44` (`SUPPLEMENT_ORDER` = `length(text) ASC`); `index_kaikki.py:236-237` (`--min-example-words 4`, `--max-example-words 15`, applied only to Tatoeba/OEWN at `:1098` and `:1129`).
* **What-If Scenarios:** Real supplement examples are filtered to 4–15 words at index time and the fetch chain picks the **shortest**. A word with several Tatoeba sentences therefore usually gets one of 4–5 words, which is below the ranker's 6-token floor: the example term is 0 for the reason the term exists to reward. And 16–18 is unreachable for any supplement example. Same finding, R-08.
* **What-If Scenarios:** The fallback warning "names the tags" and `excluded[].tags` are built from tag lists. If either is collected into a `set`, iteration order differs **between processes** (string hashing is randomised), so stderr — and possibly the document — is not byte-identical, while US-002's test compares stdout only. **R-09 (Medium).** Cite: §5.3 fallback bullet; §5.4 `excluded`; §5.8 case 7.
* **What-If Scenarios:** The token rule is `str.isalnum()` + `str.casefold()`. Both are Unicode-version dependent. The PRD's floor is Python 3.10+ (3.10, 3.11, 3.12, 3.13 carry different Unicode data), so "same document, same band, same answer" holds per interpreter, not across the supported range. NFC is stable by Unicode's normalisation-stability policy, so the hash side is safe; the tokeniser is not. **R-11 (Medium).**
* **What-If Scenarios:** `index_kaikki.tokenize` (`:348-367`) is the one tokeniser v0.2.0 fixed, and the ranker cannot import it (it is a different, sqlite-bearing module). The ranker will carry a second copy. A divergence — one uses `isalnum` runs, the other splits on whitespace then strips punctuation — changes which examples earn the bonus, and no test compares them. **R-10 (Medium).** Cite: §5.3 "This reuses that rule rather than inventing a second notion"; mission 0.2.0 R-26 (the token rule was already the subject of a replan).
* **What-If Scenarios:** The document is read from `-`. If that is implemented as `sys.stdin.read()`, decoding follows the locale; on a non-UTF-8 console a UTF-8 document is mojibake or a traceback. `fetch_word.py:370-371` shows the project's own answer for output (`sys.stdout.buffer.write(bytes)`); the input side should mirror it. **R-22 (Low).**
* **What-If Scenarios:** `--limit` truncates the fetch document, and the rank document does not record that it did. A truncated document and a complete one produce documents of the same shape, so a reviewer cannot tell whether a sense was never a candidate or was cut off. Consider recording `candidates_total` (or the fetch document's `index.dump_date`) in the rank document.
* **Points for Improvement:** Add `selected.margin` (or `tie: true` and a `near_tie` stderr warning). Pin every list order explicitly (`excluded` by `candidate_index`, `tags` sorted by code point, warning tags the same). Record `candidates_total`, and a `scoring.version` plus the token-rule name, so a later change to the rule is visible in a diff rather than silent.

---

## 8. §5.4 The rank document

### Analysis

* **Clarifying Questions:** `components` shows `structural` and `example` only. When tables arrive (§5.6) the key set changes; is a consumer required to tolerate new component keys? State that all numbers are integers *and* that the component key set is open.
* **What-If Scenarios:** Every number being an integer is a good discipline, but `edition.matches: true|false` and `exclusion.fallback` are the only booleans; a reader diffing two documents can see a rank shift but not why. A margin and a `tie` flag make the shift legible (R-03).
* **Points for Improvement:** State the ordering of `ranked` (score desc, then `candidate_index` asc) *and* of `excluded` (R-09) in the contract, not just the example. Add `scoring.rules` naming the tokeniser and the example window, so the document is self-describing.

---

## 9. §5.5 `approval_hash.py` contract

### Analysis

* **Clarifying Questions:** Which loader is canonical? `--write` loads with ruamel `typ="rt"`; lint "loads the deck with the same pinned loader", which is `validate.py`'s `YAML(typ="safe", pure=True)` (`validate.py:74-79`). The PRD's sentence — "the parsed YAML value, not the file bytes, is hashed, so line folding is already resolved by the loader and cannot differ between approve and lint time" — assumes one loader and there are two. **R-04 (High).** Cite: §5.5 `--write`; §5.7 "One hash implementation … loads `approval_hash.py`"; §2 "Round-trip fidelity of `--write` … a test obligation"; §5.8 (no case spans the two). Any value the two loaders resolve differently — a `%YAML 1.1` directive that makes `on`/`yes` a boolean in one, an anchor or merge key, a tab inside a block scalar — yields a card stamped by `--write` that lint immediately reports as `hash_mismatch`. The one-function rule prevents two canonical *forms*; it does not prevent two *inputs*.
* **Clarifying Questions:** What exactly does the seal promise? §5.5 says "a fingerprint of the text rather than a checkbox", and §6 says "DO NOT render an approved card differently from its approval hash without invalidating the hash". Five fields are hashed; `example_id`, `definition_url`, `definition_dump_date`, `definition_license`, `example_license`, `modified`, `modifications` are not. The footer credits (`SPEC.md` US-009, `DATA_ATTRIBUTION.md`) are derived from unhashed provenance. **R-12 (Medium).** Changing `example_id` to another Tatoeba sentence keeps the seal valid and makes the printed credit point at text the human never approved. Decide now: hash the provenance identity fields too (the canonical form is being fixed in this version, so this is the last cheap moment), or state the seal's scope as "text" and give lint the pinning rules.
* **Clarifying Questions:** Is "any edit invalidates it" the promise (queue framing, `US-004` "editing one character") or "any edit that survives NFC"? It is the second. **R-13 (Medium).** An NFC↔NFD respelling of an approved definition is a byte-level edit, shows in `git diff`, and hashes identically. That is intended — but it must be stated, or a reviewer will read "one character" literally.
* **What-If Scenarios:** `definition: 2024` parses as an int. `approval_hash.py` "does not validate", so nothing rejects it: NFC normalisation raises `TypeError`, or `json.dumps` happily hashes the number and the seal is over a non-string. A field containing a lone surrogate passes `json.dumps(..., ensure_ascii=False)` and then raises `UnicodeEncodeError` at `.encode("utf-8")`. Both are tracebacks, not the documented "exit 1 naming the card and the field". **R-14 (Medium).** Cite: §5.5 "A card missing any of the five fields … exits 1"; §5.10 "no float … in the document" (the same discipline for types).
* **What-If Scenarios:** `--write` writes a sibling temp file and `os.replace`s it. No `flush`/`fsync`, no directory fsync: a power loss after the replace can leave a zero-length deck. `os.replace` also gives the deck the temp file's mode, so a `0644` deck becomes `0600` — and case 5's "document otherwise equal" cannot see it. No lock: a concurrent edit is silently lost, which is the opposite of the atomicity discipline v0.2.0 applied to the index (`.lock`, `.partial`, journal — mission 0.2.0 §5.4). **R-15 (Medium).**
* **What-If Scenarios:** `--write` re-emits the entire document, not just the hashes. ruamel normalises line endings and can requote scalars, so a CRLF-authored deck gets a whole-file diff. §7 risk 3 names the symptom; no test measures the byte diff. **R-23 (Low).** Cite: §5.5; §7 risk 3; test case 5 ("document otherwise equal").
* **Clarifying Questions:** In default (print) mode with a `MISMATCH`, is the exit code 1 or 0? The exit-code line — "0 sealed or reported; 1 a mismatch without `--re-approve`" — reads both ways. And what does `--re-approve` do without `--write`? **R-24 (Low).**
* **Points for Improvement:** (a) name the canonical loader and have `--write` recompute every stamp through *that* loader before `os.replace`, failing closed on disagreement; (b) add a test that runs `--write` and then `lint.py` on the same file and requires exit 0; (c) fsync the temp file and the directory, preserve the original mode, and state the concurrency expectation.

---

## 10. §5.6 The norm tables (gated extension point)

### Analysis

* **Clarifying Questions:** The owner answered A, so nothing ships. But the *shape* fixed here will constrain the next version: `scoring.tables` goes from `"unavailable"` to `"loaded"` with a path and digest. A path in a document is a machine-specific string — does that break the byte-identical property the rank document currently has? State that the digest, not the path, is the reproducibility handle, or accept that a table-loaded document is not byte-identical across machines.
* **What-If Scenarios:** A later version adds `--aoa` and the per-band weights; the `weights` object gains keys and `components` gains keys. Any consumer v0.3.0 ships (tests, later skills) that assumes exactly two component keys breaks. Say the key set is open (§8 above).
* **Points for Improvement:** No finding here against the owner's answer. The gate is stated correctly: licence statement first, data second, and no committed data file.

---

## 11. §5.7 `lint.py` contract

### Analysis

* **Clarifying Questions:** Which provenance fields are required to be non-empty? The rule as written — "a provenance string is empty after `strip()`" — flags two fields the schema explicitly allows to be empty: `example_id` is `["string","null"]` and is `null` on every Wiktionary-sourced example (`fetch_word.py:211-217` passes `identifier=None`), and `modifications` is "empty otherwise" while `fetch_word.py:159-162` writes `modifications: ""` for every unmodified example. A clean deck built by the v0.2.0 chain therefore fails lint on every card. **R-06 (High).** Cite: §5.7 error table row 3; `deck.schema.json` `provenance.example_id` and `provenance.modifications` descriptions; `fetch_word.py:144-162`. The fix is a named set: `definition_source`, `definition_dump_date`, `definition_url`, `definition_license`, `example_source`, `example_license`; `example_id` required only for `tatoeba-cc0` and `oewn-2026`; `modifications` required only when `modified` is true.
* **Clarifying Questions:** The licence rules. `wiktionary → CC-BY-SA-4.0`, `tatoeba-cc0 → CC0-1.0`, `oewn-2026 → CC-BY-4.0`; "an `agent_draft` example must carry the deck's own `source_policy.license` and must not claim one of those three third-party licences". Every Wiktionary-derived deck is `CC-BY-SA-4.0` (`DATA_ATTRIBUTION.md:11`, `SPEC.md:163`), and `source_policy.license` is exactly that field. So for the only deck licence the project permits, the two clauses are unsatisfiable together — and test_lint case 7 (agent_draft + the deck's licence → warning) and case 8 (agent_draft + `CC-BY-SA-4.0` → error) describe the same input with opposite expectations. **R-05 (High).** Resolve must choose: the example carries `source_policy.license` and nothing else; or a synthetic example carries a distinct value the schema would have to grow (out of scope); or the rule keys on the source enum rather than the licence string.
* **Clarifying Questions:** Is `example_id` checked against `example_source`? A `wiktionary` card with a non-null id, or a `tatoeba-cc0` card with null, is schema-legal and provenance-false. The fetch chain guarantees the pairing; a hand-edited deck does not. **R-16 (Medium).**
* **What-If Scenarios:** Lint is deliberately standalone ("lint can be run on its own"). With a deck that has a duplicate YAML key, the pinned loader raises `DuplicateKeyError`; with a card that is not a mapping, or `cards` not a list, the PRD's one-line path covers only the latter shape. With a schema-valid but enormous deck — `maxItems: 1000` and no length bound on any string — lint reads it whole, where `validate.py` would have refused at 1 MiB (`validate.py:39`, `:118-132`). **R-17 (Medium).** Cite: §5.7 first bullet; §5.8 case 11; `deck.schema.json` `cards` and the string fields.
* **What-If Scenarios:** Page fill. 10 cards, `cards_per_page: 4`, weeks 1–2: the deck-global remainder is 2, but neither sheet is described by that number if a sheet is one week (`SPEC.md` product context: "One double-sided sheet equals one week's study"). **R-18 (Medium).** Cite: §5.7 warning; `deck.schema.json` `week`; US-007.
* **What-If Scenarios:** `n` ascending. The schema says `n` is "unique across the whole deck and not necessarily contiguous; the renderer derives per-week display ordinals from position", and names four invariants. Lint's fifth rule is a new authoring constraint introduced without a compatibility note, and it is cosmetic unless v0.4 prints `n` rather than position. **R-25 (Low).** Cite: §5.7; `deck.schema.json` `n` description and its compatibility policy paragraph.
* **What-If Scenarios:** `--strict` turns a warning into exit 1, the same code as an error. A caller cannot distinguish "not publishable" from "publishable but untidy". **R-26 (Low).**
* **What-If Scenarios:** `definition_license` is compared case-folded and stripped, but not against a normalised separator form. `DATA_ATTRIBUTION.md` and `README.md` spell the same licence `CC BY-SA 4.0` in prose and `CC-BY-SA-4.0` in SPDX. A hand-authored deck using the prose spelling is correct and fails. And a `grade_band: custom` deck whose definitions the author wrote is forced to claim `CC-BY-SA-4.0` provenance. **R-27 (Low).** Cite: §5.7; `deck.schema.json` `definition_license` (free string, `minLength: 1`); `DATA_ATTRIBUTION.md:11`, `:15`.
* **Points for Improvement:** Name the required-non-empty set and the conditional fields (R-06, R-16). State the licence rule as one decidable clause (R-05). Reuse the pinned loader *with* its caps and map loader failures onto the one-line contract (R-17). Make test 1 a card the fetch chain actually produces, not a hand-polished one.

---

## 12. §5.8–5.10 Test plan, blast radius, dependencies

### Analysis

* **Clarifying Questions:** Which case would fail if R-01, R-04, R-05 or R-06 were built as written? None. Every case is an inline literal the author composes, so a wrong rule can have a green test: case 1 of `test_lint` passes if the fixture writes `modifications: "none"` instead of `""`; cases 7 and 8 of `test_lint` cannot both be green unless the licence rule is fixed; no case runs `--write` and then `lint.py`. **R-07 (High).** Cite: §5.8 preamble; §5.9 steps 2–3; §3 (no fixture directory).
* **What-If Scenarios:** The structural determinism test (case 11) checks that no `socket`, `urllib`, `http`, `requests`, `time`, `random`, `datetime` or `uuid` **import** appears. §5.3 also forbids an `os.environ` read, which is an attribute access, not an import; and a `datetime` imported inside a dependency would not be seen. **R-19 (Medium).** Cite: US-008; §5.3 determinism bullet; case 11.
* **What-If Scenarios:** The blast-radius check is correct and reproducible; the code-graph backend is `none`, so execute must re-run `impact` after adding nodes and see the new nodes rather than a traversal. Nothing here argues for a graph.
* **Points for Improvement:** Add, at minimum: (a) `--write` → `lint` round trip on one file; (b) a clean-deck fixture copied in shape from `fetch_word.py`'s output (`example_id: null`, `modifications: ""`); (c) a case asserting lint's imported digest function *is* `approval_hash`'s (identity, not equality of results); (d) tokeniser equivalence against `index_kaikki.tokenize` on a table of word/example pairs; (e) stderr byte-equality across two runs; (f) duplicate-key, non-mapping card, and over-cap deck loader cases; (g) a case per R-05 outcome once resolve decides.

---

## 13. §6 Negative Constraints

### Analysis

* **Clarifying Questions:** "DO NOT render an approved card differently from its approval hash without invalidating the hash" is a cross-version constraint on v0.4.0 that v0.3.0 does not enable: the hash covers text only, so the footer's credits, the URL and the source id can change under a valid seal (R-12). Either widen the seal or narrow this sentence to "text".
* **What-If Scenarios:** "DO NOT cite any PROPOSED lore node as a constraint" — verified: 33 PROPOSED, all `origin: agent`, zero CANON. This report cites none.
* **Points for Improvement:** Add one constraint the draft needs: *DO NOT let a card be sealed while the deck has not been validated in the same invocation's lineage* — i.e. state that the seal's guarantee is conditional on the gate order, and that `lint.py` run alone is a convenience, not a gate.

---

## 14. §7 Risks and Mitigation

### Analysis

* **Clarifying Questions:** The first risk row — the dump's tag spellings differ from the six excluded values — is real but understated. Exclusion is an exact case-folded match on a whole tag string. Wiktextract emits qualified tags (`Internet slang`, `military slang`, `obsolete form`) that will never match. §5.9 step 4 measures *which strings occur*; it should also count how many of the K-12 candidates carry a tag that would have matched under a token-containment rule but not under exact match. Without that number, "the exclusion fires on real words" is unfalsifiable.
* **What-If Scenarios:** The *plant* risk row says the fixture proves the rule and the proof records the real index's candidates. The deeper problem is that the rule has almost no grade signal (R-03), so recording the real candidates will show a tie broken by etymology order — which the row should say, because a reader will otherwise take the recording as validation.
* **What-If Scenarios:** The whitespace/Unicode row is right about CRLF and folding (hashing the parsed value makes both irrelevant) but silent on the two drift paths that remain: two loaders (R-04) and Unicode-version-dependent tokenisation (R-11). And the ruamel row's mitigation is a test that parsed documents are equal — which cannot see the whole-file EOL diff (R-23).
* **Points for Improvement:** Add a row for the `agent_draft` licence contradiction (R-05) and one for the provenance false positive (R-06); both are "every real deck fails a gate" class risks, which is worse than the rows already present.

---

## 15. §8 Success Metrics

### Analysis

* **Clarifying Questions:** "Determinism — two runs byte-identical" is measured by case 7, which compares stdout for two runs and a re-serialised copy. It does not compare stderr (R-09) and it does not run under two interpreters (R-11). A metric that says "determinism" while measuring one process on one interpreter is narrower than its name.
* **What-If Scenarios:** "Rank sanity on the real index — three real words across two bands" records the pick and the candidate list. Three words cannot distinguish a ranker from dictionary order; if all three have their suitable sense first in the dump, the metric reads green. Choose at least one word whose band-suitable sense is **not** first — that is the case the design can fail.
* **Points for Improvement:** Add two metrics: zero false positives on a fetch-built clean deck (R-06), and `--write` followed by `lint` exit 0 on a commented deck (R-04).

---

## 16. Hand-off

**Report:** `spec/active/RedTeam_Report.md` (this file).

**Counts:** 28 findings — **1 Blocker, 6 High, 12 Medium, 9 Low.**

**What I would call blocking before execute:**

1. **R-01** — the `structural` term describes an input property that does not exist in the frozen pipeline. Resolve must reword, drop, or authorise a v0.2.0 change; building it as written ships a 20-point bonus that fires on the wrong population.
2. **R-05** — the `agent_draft` licence rule cannot be satisfied by the deck licence the project mandates; two test cases currently describe the same input with opposite expectations.

**High, resolvable in resolve without an owner decision:** R-02 (reword US-002), R-04 (name the canonical loader; add the round-trip test), R-06 (name the required provenance set), R-07 (add the cross-module and fetch-shaped cases), R-03 (add a margin and a `tie` marker; extend the acceptance set beyond *plant* — this amends US-001, so resolve should own the wording).

**No owner question is raised.** R-05 is an internal contradiction in the linter's rule, not a change to what licence the deck is published under — the deck is already `CC-BY-SA-4.0` by the person's standing decision, and whichever of the three readings resolve adopts keeps that unchanged. If resolve concludes instead that synthetic example text needs its own licence value, that is a licensing statement and belongs to the person, not to this report.

**Verified for the record:** blast radius `nodes: []`, `blast_radius: []`, six unmapped paths; code-graph backend `none`; ledger nine nodes; lore 33 PROPOSED, none CANON, none cited.

Run `/hyper-resolve` to triage these findings into the v0.3.0 mission.
