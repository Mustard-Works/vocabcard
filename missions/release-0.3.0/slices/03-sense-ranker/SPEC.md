---
id: OPR.0.3.0.3
slice: 03-sense-ranker
mission: release-0.3.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Select one candidate sense per word by edition routing, tag exclusion and one printability term, in a document that names the pick, every component, the margin, whether it was a tie, what was excluded and why, and the exact window that scored the example."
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

# MiniPRD: v0.3.0 sense selection — grade-band routing, a printability term, and a document that says why

## Intent

Select one candidate sense per word by edition routing, tag exclusion and one printability term, in a document that names the pick, every component, the margin, whether it was a tie, what was excluded and why, and the exact window that scored the example.

## Covers

US1, US2, US3, US8, US9

## 1. The Confidence Mandate

**Score: 10/10.** The contract is fixed to the integer in mission §5.3–§5.4, the score is one term with a measured window rather than a claimed grade model, and the honest limitation is written into the document (`scoring.grade_signal`, `margin`, `tie`) rather than left for a reader to discover. The two things this slice cannot settle by argument are measured instead: the real *plant* document (three candidates, three-way tie, document order decides) and the exclusion rule's real firing rate (zero on the staged index, recorded). Neither changes the contract; both are proof items.

## Mini-requirements

1. `disambiguate.py --fetch <path|-> --grade-band <band> [--strict-edition]` reads the document from a path or stdin. Stdin is read as bytes and decoded UTF-8 strictly, and stdout is written through `sys.stdout.buffer`; invalid input bytes exit 1 with one line.
2. Preconditions exit 1 with one stderr line and no stdout: not valid UTF-8, not valid JSON, `schema != "vocabcard.fetch/v1"`, `found` not `true`, `candidates` empty. A band outside the seven values or an unreadable path exits 2.
3. Edition routing is a precondition, not a score: `k-2`/`3-5` expect `simple-enwiktionary`, `6-8`/`9-12`/`college`/`gre` expect `enwiktionary`, `custom` expects nothing. `edition.matches` is true only when `index.edition` equals the expectation **and** every candidate's own `edition` equals `index.edition`; the document records `expected`, `actual`, `matches` and `mismatched_candidates` (ascending indexes, `[]` when none). A mismatch prints one stderr line and continues; `--strict-edition` makes it exit 1.
4. Tag exclusion: for `k-2`…`9-12` a candidate is ineligible when any tag, case-folded, is exactly one of `{obsolete, archaic, rare, vulgar, slang, dialectal}` — whole-tag match, never substring. `college`, `gre` and `custom` exclude nothing and record `exclusion` as `{"applied": false, "tags": [], "fallback": false}`. If exclusion would remove every candidate, all become eligible, `exclusion.fallback` is true, and one warning names the tags in code-point order.
5. Score, integer only: `example` is 10 when the candidate's selected example is present, clean (strip-equal, no code point below `0x20` or from `0x7F` to `0x9F`), contains the headword as an exact `isalnum`-run token compared after `casefold`, and is **4–18 whitespace tokens** long (`len(text.split())`); else 0. There is no `structural` or gloss-count term. `tables` is `{"aoa": "unavailable"}` and no table is read.
6. The rank document is exactly the shape of mission §5.4: `schema`, `word`, `word_key`, `grade_band`, `edition`, `scoring` (`tie_break`, `grade_signal`, `tables`, `weights`, `rules`), `exclusion`, `selected` (with `margin`, `tie`, `components`, `example_tokens`, `definition`), `ranked` and `excluded`. `example_tokens` is the whitespace-token count of the candidate's selected example or `null` when it carries none.
7. Tie-break and its record: higher score first, then lower `candidate_index`. `selected.margin` is the selected score minus the next-highest eligible score (`0` when it ties and `0` when it is the only eligible candidate); `selected.tie` is true when `margin` is 0 and more than one candidate is eligible; when it is true, one stderr line names the tied indexes ascending.
8. Every list order is pinned: `ranked` by (score descending, `candidate_index` ascending), `excluded` by `candidate_index` ascending, `exclusion.tags` and the fallback warning by code point. No `set` is iterated on the output path. Output is `sort_keys=True`, UTF-8, exactly one trailing newline.
9. Determinism: no `time`, `random`, `datetime`, `uuid`, `os.environ`/`os.getenv` and no network import at module level or inside a function; `tests/test_disambiguate.py` walks the AST of **all three** scripts to prove it.
10. The token rule is a second copy of v0.2.0's (this module may not import `index_kaikki`); `tests/test_disambiguate.py` imports `index_kaikki.tokenize` and asserts the two agree on a fixed table of Unicode, punctuation, hyphenation and case cases.
11. `tests/test_disambiguate.py` covers the twelve cases of mission §5.8, inline only, and the suite reads no fixture directory.
12. No other product file changes; no dependency is added.

## 3. Implementation Plan (Task List)

- [ ] Write the input path (bytes in, strict decode), the preconditions, the band table and the edition check including per-candidate editions.
- [ ] Implement exclusion, the adult-band document shape and the fallback warning.
- [ ] Implement the token rule, the clean-example test and the 4–18 window, recording `example_tokens`.
- [ ] Implement scoring, the total tie-break, `margin`/`tie` and the near-tie stderr line.
- [ ] Emit the document with pinned ordering and `sort_keys`, one trailing newline, through `sys.stdout.buffer`.
- [ ] Write the twelve test cases, including the AST structural test and the `index_kaikki.tokenize` equivalence table.
- [ ] Run `uv run pytest tests/test_disambiguate.py`, then the real-data proof items.

## 4. The Negative Space (Constraints)

- **DO NOT** score gloss count, gloss depth or any property the fetch document does not carry; the `structural` term is withdrawn and must not return under another name without a measurement.
- **DO NOT** call the input order "the dictionary's own sense order": it groups by part of speech alphabetically, and the document says `input_order`.
- **DO NOT** open SQLite or import a database or network module — the fetch document is the whole input.
- **DO NOT** call the example term a sense signal: it measures printability, and the document says so.
- **DO NOT** iterate a `set` on the output path, emit a float, a timestamp or a random tie-break, or write anything to stdout but the one document.
- **DO NOT** fail a word whose senses are all excluded; fall back and warn.
- **DO NOT** let a candidate's own `edition` escape the check because `index.edition` looks right.

## Proof contract

- [ ] `uv run pytest tests/test_disambiguate.py` exits 0 with every case named in the output.
- [ ] The real run: `fetch_word.py --db .cache/index.sqlite --word plant` then `disambiguate.py --fetch <that document> --grade-band k-2` exits 0, selects candidate 0 (the organism sense), and records all three candidates at 10/10/0 with `selected.margin: 0` and `selected.tie: true`; the commands, the full rank document and its stderr are pasted, with the source document's CC-BY-SA-4.0 provenance noted.
- [ ] The measured tag vocabulary: the distinct-tag query over `.cache/index.sqlite` returns 32 values and an exact case-folded match on the six excluded tags returns no rows; both results are pasted, and the mission's metric is read against them (N-01).
- [ ] Two runs of the real document are byte-identical on **stdout and stderr** (sha256 of each pasted), and a copy with its JSON keys reordered produces the same stdout bytes.
- [ ] The same document ranked under Python 3.10 and 3.12 (`uv run --python 3.10` / `--python 3.12`) produces byte-identical stdout; a divergence would halt the slice and is reported, not passed.
- [ ] `index_kaikki.tokenize` and the ranker's tokeniser return identical tokens for the fixed equivalence table; the table and the pass are pasted.
- [ ] The AST structural test passes over `disambiguate.py`, `lint.py` and `approval_hash.py`: no network, clock or randomness import at any depth and no `os.environ`/`os.getenv` access.
- [ ] An `enwiktionary` fixture under `k-2` exits 0 with `edition.matches: false` and one stderr line, and exits 1 under `--strict-edition`; a fixture whose candidate `edition` differs names that candidate in `mismatched_candidates` (transcript pasted).

## Source material

- `missions/release-0.3.0/SPEC.md` §1.1, §5.3, §5.4, §5.8, §5.12 (R-01, R-02, R-03, R-08, R-09, R-10, R-11, R-19, R-20, R-21, R-22, N-01), §6
- `plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py` (document shape, `build_candidate`, the `ORDER BY`, `tokenize`'s sibling)
- `plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py:348-367` (`tokenize`), `:424-440` (`json_array`, `glosses_are_usable`)
- `spec/active/RedTeam_Report.md` §7, §8, §12, §15; `.cache/index.sqlite` (staged, CC-BY-SA-4.0 by provenance)

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- none
