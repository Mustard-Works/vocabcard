---
id: OPR.0.3.0.3
slice: 03-sense-ranker
mission: release-0.3.0
status: active
stage: wip
verified: "2026-12-31 against the R-29 replan (owner chose B)"
created: "2026-12-31"
intent: "Select one candidate sense per word by edition routing, tag exclusion and a sense-dominance grade term, in a document that names the pick, every component, the margin, whether it was a tie, what was excluded and why, and the exact window that scored the example."
depends_on: []
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: compiled
node_id: sense_ranker
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py, tests/test_disambiguate.py]
hacf_oracle: [[uv, run, pytest, tests/test_disambiguate.py]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.3.0 sense selection — grade-band routing, sense dominance, and a document that says why

## Intent

Select one candidate sense per word by edition routing, tag exclusion and a sense-dominance grade term, in a document that names the pick, every component, the margin, whether it was a tie, what was excluded and why, and the exact window that scored the example.

## Covers

US1, US2, US3, US8, US9

## 1. The Confidence Mandate

**Score: 9/10.** The contract is fixed to the integer in mission §5.3–§5.4, and the replan's new term is settled by measurement rather than by argument: on the real *plant* document the organism sense scores **40**, the factory **30** and the verb **20**, so the organism wins on score with `selected.margin: 10` and `selected.tie: false`, and reversing the `candidates` array leaves the pick, the score and the margin unchanged. Two independent measurements support the term: the dump's first `sense_index` of a part of speech carries the entry's primary sense on every sampled word (§1.1 row), and over the staged index the full score has a unique top for **6,740 of 11,877** multi-sense words (56.75%). The one point withheld is stated rather than hidden: `pos_dominance` is a **commonness proxy**, not a reading-level model, and it can prefer the dominant part of speech's primary sense over a teacher's choice — measured on *right*, where the adverb group (4 senses) outnumbers the adjective (1) and the adverb sense "Correctly." scores 40 against the adjective "correct" at 30. No external table can settle that without the unbuilt AoA signal (§5.6), so the document records the components and the tie and the red team attacks the weighting before code. The two things this slice cannot settle by argument are measured instead: the real *plant* counterfactual (reorder, same pick, margin printed) and the term's index-wide separation (6,740 unique / 5,137 tied). Neither changes the contract; both are proof items.

## Mini-requirements

1. `disambiguate.py --fetch <path|-> --grade-band <band> [--strict-edition]` reads the document from a path or stdin. Stdin is read as bytes and decoded UTF-8 strictly, and stdout is written through `sys.stdout.buffer`; invalid input bytes exit 1 with one line.
2. Preconditions exit 1 with one stderr line and no stdout: not valid UTF-8, not valid JSON, `schema != "vocabcard.fetch/v1"`, `found` not `true`, `candidates` empty, or a candidate whose `sense_index` is not a non-negative integer or whose `pos` is not a non-empty string (the two inputs the grade term reads). A band outside the seven values or an unreadable path exits 2.
3. Edition routing is a precondition, not a score: `k-2`/`3-5` expect `simple-enwiktionary`, `6-8`/`9-12`/`college`/`gre` expect `enwiktionary`, `custom` expects nothing. `edition.matches` is true only when `index.edition` equals the expectation **and** every candidate's own `edition` equals `index.edition`; the document records `expected`, `actual`, `matches` and `mismatched_candidates` (ascending indexes, `[]` when none). A mismatch prints one stderr line and continues; `--strict-edition` makes it exit 1.
4. Tag exclusion: for `k-2`…`9-12` a candidate is ineligible when any tag, case-folded, is exactly one of `{obsolete, archaic, rare, vulgar, slang, dialectal}` — whole-tag match, never substring. `college`, `gre` and `custom` exclude nothing and record `exclusion` as `{"applied": false, "tags": [], "fallback": false}`. If exclusion would remove every candidate, all become eligible, `exclusion.fallback` is true, and one warning names the tags in code-point order. **Eligibility defined here is what `pos_dominance` counts (items 5 and 6): an excluded candidate never inflates its part of speech's count.**
5. Score, integer only — three terms, no float anywhere in the document:
   - **`example`** — every band; **10** when the candidate's selected example is present, clean (strip-equal, no code point below `0x20` or from `0x7F` to `0x9F`), contains the headword as an exact `isalnum`-run token compared after `casefold`, and is **4–18 whitespace tokens** long (`len(text.split())`); else 0. It is a **printability** signal, not a sense signal.
   - **`sense_position`** — every band; **20** when the candidate's `sense_index` is 0, **10** when it is 1, **0** when it is 2 or greater. `sense_index` is the dump's position of the sense within its own part of speech and etymology, so 0 is the entry's primary sense.
   - **`pos_dominance`** — every band; **10** when the candidate's `pos` is tied for the largest number of **eligible** candidates in this document (after exclusion and fallback, item 4), else **0**. Equal `pos` strings are counted exactly; a tie for the maximum gives the 10 to every tied part of speech.
   - There is no `structural` or gloss-count term. `tables` is `{"aoa": "unavailable"}` and no table is read.
   The combined grade term (`sense_position` + `pos_dominance`) is a **commonness proxy**: common senses are the ones a learner meets first, and the primary sense of the word's most-developed part of speech is the best default the document can support. It is not a reading-level, concreteness or curriculum measure; the document says so and §1.1 records the measured limit.
6. The rank document is exactly the shape of mission §5.4: `schema`, `word`, `word_key`, `grade_band`, `edition`, `scoring` (`tie_break`, `grade_signal`, `band_dependent`, `tables`, `weights`, `rules`), `exclusion`, `selected` (with `margin`, `tie`, `components`, `example_tokens`, `definition`), `ranked` and `excluded`. `scoring.grade_signal` is `"sense_dominance"`; `scoring.band_dependent` is `["edition", "exclusion"]`; `scoring.weights` is `{"example": 10, "pos_dominance": 10, "sense_position": {"0": 20, "1": 10, "other": 0}}`; `scoring.rules` adds `sense_position: "within_pos_etymology"` and `pos_dominance: "max_eligible_candidates"` to the example rules. `components` holds exactly `example`, `pos_dominance` and `sense_position`, and their sum is `score`. `example_tokens` is the whitespace-token count of the candidate's selected example or `null` when it carries none.
7. Tie-break and its record: higher score first, then lower `candidate_index`. `selected.margin` is the selected score minus the next-highest eligible score (`0` when it ties and `0` when it is the only eligible candidate); `selected.tie` is true when `margin` is 0 and more than one candidate is eligible; when it is true, one stderr line names the tied indexes ascending.
8. Every list order is pinned: `ranked` by (score descending, `candidate_index` ascending), `excluded` by `candidate_index` ascending, `exclusion.tags` and the fallback warning by code point. No `set` is iterated on the output path. Output is `sort_keys=True`, UTF-8, exactly one trailing newline.
9. Determinism: no `time`, `random`, `datetime`, `uuid`, `os.environ`/`os.getenv` and no network import at module level or inside a function; `tests/test_disambiguate.py` walks the AST of **all three** scripts to prove it.
10. The token rule is a second copy of v0.2.0's (this module may not import `index_kaikki`); `tests/test_disambiguate.py` imports `index_kaikki.tokenize` and asserts the two agree on a fixed table of Unicode, punctuation, hyphenation and case cases.
11. `tests/test_disambiguate.py` covers the **fourteen** cases of mission §5.8, inline only, and the suite reads no fixture directory.
12. No other product file changes; no dependency is added.

## 3. Implementation Plan (Task List)

- [ ] Write the input path (bytes in, strict decode), the preconditions including the `sense_index`/`pos` check, the band table and the edition check including per-candidate editions.
- [ ] Implement exclusion, the adult-band document shape, the fallback warning, and the eligible-candidate set that `pos_dominance` will count.
- [ ] Implement the token rule, the clean-example test and the 4–18 window, recording `example_tokens`.
- [ ] Implement `sense_position` (20/10/0 from `sense_index`) and `pos_dominance` (10 for every part of speech tied for the largest eligible count, else 0), and assert `example + sense_position + pos_dominance == score` on every entry.
- [ ] Implement the total tie-break, `margin`/`tie` and the near-tie stderr line; the real *plant* case must record 40/30/20, margin 10 and `tie: false`.
- [ ] Emit the document with the amended `scoring` object, pinned ordering and `sort_keys`, one trailing newline, through `sys.stdout.buffer`.
- [ ] Write the fourteen test cases, including the AST structural test, the `index_kaikki.tokenize` equivalence table, the component-sum test and the reversed-array counterfactual.
- [ ] Run `uv run pytest tests/test_disambiguate.py`, then the real-data proof items.

## 4. The Negative Space (Constraints)

- **DO NOT** score gloss count, gloss depth or any property the fetch document does not carry; the `structural` term is withdrawn and must not return under another name without a measurement.
- **DO NOT** call `sense_position` or `pos_dominance` a reading-level, concreteness or age-of-acquisition measure. They are a commonness proxy built from `sense_index` and eligible-candidate counts, and the document states what they do not capture.
- **DO NOT** compute `pos_dominance` over excluded candidates. It counts the eligible set after exclusion and fallback, so a sense the band removed cannot inflate its part of speech.
- **DO NOT** let the grade term read `candidate_index`. The pick, its score and its margin must survive reordering of the `candidates` array; `candidate_index` remains only the final documented tie-break.
- **DO NOT** call the input order "the dictionary's own sense order": it groups by part of speech alphabetically, and the document says `input_order`. `sense_index` is the dump's order **within** one part of speech and etymology, and the document says `within_pos_etymology`.
- **DO NOT** open SQLite or import a database or network module — the fetch document is the whole input, and no frequency or norm table is read.
- **DO NOT** call the example term a sense signal: it measures printability, and the document says so.
- **DO NOT** iterate a `set` on the output path, emit a float, a timestamp or a random tie-break, or write anything to stdout but the one document.
- **DO NOT** fail a word whose senses are all excluded; fall back and warn.
- **DO NOT** let a candidate's own `edition` escape the check because `index.edition` looks right.

## Proof contract

- [ ] `uv run pytest tests/test_disambiguate.py` exits 0 with every case named in the output.
- [ ] The real run: `fetch_word.py --db .cache/index.sqlite --word plant` then `disambiguate.py --fetch <that document> --grade-band k-2` exits 0 and selects the organism sense (candidate 0) with `score: 40`, `selected.margin: 10`, `selected.tie: false` and `components` `example: 10`, `sense_position: 20`, `pos_dominance: 10`; the other two candidates record 30 (factory) and 20 (verb); the commands, the full rank document and its stderr are pasted, with the source document's CC-BY-SA-4.0 provenance noted.
- [ ] **The counterfactual (the owner's item):** a copy of the same document with its `candidates` array reversed exits 0 and selects the **same organism sense** — `pos: noun`, `sense_index: 0`, the identical organism `definition` — with the same `score: 40` and `selected.margin: 10`, `selected.tie: false`, and the organism's new `candidate_index: 2`. Both documents' `selected` blocks are pasted; the score and margin are unchanged, so the pick is not document order.
- [ ] The measured term power: a read-only computation over `.cache/index.sqlite` applies `example + sense_position + pos_dominance` to every word with two or more senses and prints the number of unique top scores and of ties (measured 2026-12-31: 6,740 unique of 11,877, 5,137 tied); the command and its output are pasted, and the limitation is read against them.
- [ ] The measured tag vocabulary: the distinct-tag query over `.cache/index.sqlite` returns 32 values and an exact case-folded match on the six excluded tags returns no rows; both results are pasted, and the mission's metric is read against them (N-01).
- [ ] Two runs of the real document are byte-identical on **stdout and stderr** (sha256 of each pasted), and a copy with its JSON keys reordered produces the same stdout bytes.
- [ ] The same document ranked under Python 3.10 and 3.12 (`uv run --python 3.10` / `--python 3.12`) produces byte-identical stdout; a divergence would halt the slice and is reported, not passed.
- [ ] `index_kaikki.tokenize` and the ranker's tokeniser return identical tokens for the fixed equivalence table; the table and the pass are pasted.
- [ ] The AST structural test passes over `disambiguate.py`, `lint.py` and `approval_hash.py`: no network, clock or randomness import at any depth and no `os.environ`/`os.getenv` access.
- [ ] An `enwiktionary` fixture under `k-2` exits 0 with `edition.matches: false` and one stderr line, and exits 1 under `--strict-edition`; a fixture whose candidate `edition` differs names that candidate in `mismatched_candidates` (transcript pasted).

## Replan (R-29, 2026-12-31)

The owner chose **B** on the ranker — *"replan slice 03 and add a real signal now"* — answering row
`qitem-20261231175626-35f48204c4aedb3e` (`ranker-signal: "b"`), relayed with this replan in
`qitem-20261231175831-77f3dde0`. The measured fact behind the choice: under the old contract the
example term scored the three *plant* candidates **10/10/0** — the verb's example reads "planted",
not the token "plant" — so the top two tied at 10 and the organism won on the fetch document's order
(R-03's `tie: true`, `margin: 0`), not on any grade property; the draft's `structural` term was
already withdrawn (R-01) because the index stores a flat array of gloss strings. This replan is a
change to that one unfinished slice; slices 01, 02 and 04, the frozen v0.1.0/v0.2.0 artefacts and
the ledger are untouched.

**What was added, and why it is a grade signal.** One term, **sense dominance**, derived only from
fields the fetch document already carries (`pos`, `sense_index`, the candidate set) — no table, no
network, no new dataset. It has two integer parts: `sense_position` (20/10/0 for `sense_index` 0/1/≥2,
the dump's primary sense within a part of speech and etymology) and `pos_dominance` (10 when the
candidate's `pos` is tied for the most eligible senses, else 0, the word's most-developed part of
speech). The rationale is acquisition order: common senses are learned first, and the primary sense
of the word's dominant part of speech is the document's best available commonness proxy. The
measured *plant* result is 40 (organism) / 30 (factory) / 20 (verb), margin 10, no tie.

**What was rejected by measurement, so the term is not noise dressed up.** (1) Gloss length prefers
the five-word factory gloss over the thirty-two-word organism gloss — the wrong direction. (2) Gloss
vocabulary against a frequency proxy derived from the dump separates the organism on mean token rank
but is confounded by gloss length and flips to the factory/verb on the rarest-word measure, so it is
not shipped. (3) A second example-length/readability term adds a one-token difference and rewards a
trivial sentence, so it is not shipped. (4) `pos_dominance` alone leaves the noun/verb equal-count
case tied; keeping the final `input_order` tie-break would put *plant* back on document order, which
is exactly what the owner rejected, so the `pos_dominance` term is what makes the counterfactual
true.

**What the term does not capture, stated in the document.** It is not a reading-level or AoA model.
It cannot measure definition readability, concreteness or curriculum fit, and it can prefer the
dominant part of speech's primary sense over a teacher's choice: measured on *right*, the adverb
group (4 senses) outnumbers the adjective (1), so "Correctly." scores 40 against the adjective
"correct" at 30. Over the staged index the full score has a unique top for 6,740 of 11,877
multi-sense words and **ties for 5,137**; every tie is recorded (`selected.tie: true`,
`selected.margin: 0`) and none is hidden.

**The counterfactual the slice must prove.** Reversing the real *plant* document's `candidates`
array changes every `candidate_index` but not the score, because the grade term reads `sense_index`
and `pos`, never position. The reversed document must select the same organism sense with
`score: 40` and `margin: 10`; that is proof-contract item 3.

**What changed in the seed.** The scoring contract (items 5–7), the document shape (item 6), the
test count (item 11 → fourteen), the task list, the negative space and the proof contract, plus the
mission's §1, §1.1, US1, US2, §5.3, §5.4, §5.8, §5.12 (R-29), §5.13, §6, §7 and §8. The slice id,
its `depends_on` (`[]`), its touches and its oracle are unchanged. No code exists yet, so no build
was re-run and no finished slice was edited.

## Source material

- `missions/release-0.3.0/SPEC.md` §1.1, §5.3, §5.4, §5.8, §5.12 (R-01, R-02, R-03, R-08, R-09, R-10, R-11, R-19, R-20, R-21, R-22, R-29, N-01), §6
- Owner answer row `qitem-20261231175626-35f48204c4aedb3e` (`ranker-signal: "b"`); replan row `qitem-20261231175831-77f3dde0`
- `plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py` (document shape, `build_candidate`, the `ORDER BY`, `tokenize`'s sibling)
- `plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py:348-367` (`tokenize`), `:424-440` (`json_array`, `glosses_are_usable`)
- `spec/active/RedTeam_Report.md` §7, §8, §12, §15; `.cache/index.sqlite` (staged, CC-BY-SA-4.0 by provenance)

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- none
