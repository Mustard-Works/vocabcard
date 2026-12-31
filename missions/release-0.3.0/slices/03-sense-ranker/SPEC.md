---
id: OPR.0.3.0.3
slice: 03-sense-ranker
mission: release-0.3.0
status: active
stage: wip
verified: "2026-12-31 against the R-31 replan (owner chose A)"
created: "2026-12-31"
intent: "Select one candidate sense per word by edition routing, band tag exclusion and a definition-validity filter, rank the valid candidates by whether a usable example illustrates the headword, and record the pick, its one score component, the margin, whether it was a tie and every excluded candidate with its reason — claiming no grade signal."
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

# MiniPRD: v0.3.0 sense selection — a definition-validity filter, a card-readiness term, and an honest record

## Intent

Select one candidate sense per word by edition routing, band tag exclusion and a definition-validity filter, rank the valid candidates by whether a usable example illustrates the headword, and record the pick, its one score component, the margin, whether it was a tie and every excluded candidate with its reason — claiming no grade signal.

## Covers

US1, US2, US3, US8, US9, US10

## 1. The Confidence Mandate

**Score: 9/10.** The second red-team pass measured the R-29 grade term and it did not hold: `sense_position` is the dump's array offset by construction (pass-2 R-02), reversing the `candidates` array flips the pick on 39.1% of multi-sense words (pass-2 R-01), and 22.7% of the picks are not definitions at all (pass-2 R-03). The owner answered **A** on row `qitem-human-answer-910c6d3ffb9bcd1c60b8` (*"A: honest record, drop the grade claim"*), so this replan removes the grade term rather than restating it and puts the measured filter in its place. Every number below was measured this replan against `.cache/index.sqlite` on the real fetch chain — dump example first, then Tatoeba, then OEWN with `fetch_word.py`'s shared `used` set — because the retired 6,740/5,137 figure was measured dump-only and therefore could not be reproduced from a fetched document (pass-2 R-06). The filter has three clauses, each measured: 32,256 of 73,204 senses (44.1%) carry a form-of gloss, 3,139 carry a `name` part of speech and 122 are stubs; the old score picked one of those classes for **3,318 of 11,877** multi-sense words (27.9%), and the new contract selects a definition for **8,868** and refuses **3,009** (25.3%), never selecting a non-definition. One term remains, `example`, and it is a card-readiness signal, not a grade: the pick carries a usable example for **7,320 of the 8,868** rankable words (6,682 matched exactly, 638 as a regular inflection), and the resulting score separates **1,886** of them (21.3%) with **6,982** ties (78.7%). The one point withheld is the tie rate plus the residual it does not reach: 3,009 refused words are the inflected headwords and proper nouns a base-form word list should not contain, and 25 valid picks still carry a redirection gloss of a class outside form-of ("a contraction of", "another word for", "the symbol for"). Neither changes the contract; both are proof and carry-forward items. Whether the pick reads well to a teacher remains measured by the proof's recorded documents and claimed nowhere.

## Mini-requirements

1. `disambiguate.py --fetch <path|-> --grade-band <band> [--strict-edition]` reads the document from a path or stdin. Stdin is read as bytes and decoded UTF-8 strictly, and stdout is written through `sys.stdout.buffer`; invalid input bytes exit 1 with one line.
2. Preconditions exit 1 with one stderr line and no stdout: not valid UTF-8, not valid JSON, `schema != "vocabcard.fetch/v1"`, `found` not `true`, `candidates` empty, or a candidate whose `sense_index` is not a non-negative integer or whose `pos` is not a non-empty string (the two inputs the score and the filter read). A band outside the seven values or an unreadable path exits 2.
3. Edition routing is a precondition, not a score: `k-2`/`3-5` expect `simple-enwiktionary`, `6-8`/`9-12`/`college`/`gre` expect `enwiktionary`, `custom` expects nothing. `edition.matches` is true only when `index.edition` equals the expectation **and** every candidate's own `edition` equals `index.edition`; the document records `expected`, `actual`, `matches` and `mismatched_candidates` (ascending indexes, `[]` when none). A mismatch prints one stderr line and continues; `--strict-edition` makes it exit 1.
4. Tag exclusion: for `k-2`…`9-12` a candidate is ineligible when any tag, case-folded, is exactly one of `{obsolete, archaic, rare, vulgar, slang, dialectal}` — whole-tag match, never substring. `college`, `gre` and `custom` exclude nothing and record `exclusion` as `{"applied": false, "tags": [], "fallback": false}`. If exclusion would remove every candidate, all become eligible again, `exclusion.fallback` is true, and one warning names the tags in code-point order.
5. **Definition validity, a second and band-independent eligibility rule.** A candidate is valid when its first gloss is a definition. Otherwise it is ineligible with one of three reasons, and the tests and proof pin each:
   - **`form_of`** — after stripping one leading `:` and any surrounding whitespace and collapsing internal whitespace runs to one space, the case-folded first gloss matches a grammatical-form redirection: an optional `the | a | an`, then one of `plural`, `singular`, `third-person singular` (or `third person singular`), `past tense`, `past participle`, `past tense and past participle`, `past and past participle`, `present participle`, `simple past`, `simple present`, `comparative`, `superlative`, `negative`, `alternate`, `alternative`, `misspelling`, then an optional ` form` or ` spelling`, then ` of` (the alternatives are tried longest-first, so `past tense and past participle` matches before `past tense`); **or** it matches `used to form the <one of those grammatical terms> of`; **or** it matches `a|the <optional present-tense or past-tense > form of the verb be`. Measured over the index: 32,256 senses (44.1%).
   - **`stub`** — after the same strip, the first gloss is empty, or begins with a maintenance notice: `this short section needs someone`, `this short entry needs someone`, `template:`. Measured: 122 senses.
   - **`proper_noun`** — the candidate's `pos` is exactly `name`. Measured: 3,139 senses.
   The rule is band-independent: a form-of gloss is not a definition for any band, so `college`, `gre` and `custom` filter it too.
6. **Refusal, not a fallback.** After tag exclusion (including its fallback) and validity, when no candidate is eligible the ranker exits 1 with one stderr line and no stdout: `<word>: no candidate carries a definition (<reason> <n>, …); this word list entry is not a base-form common word`. Only non-zero counts appear, in the fixed order `form_of`, `stub`, `proper_noun`. This is the scope statement pass-2 R-03 asks for — the deck word list holds base-form common words — and it is why the ranker never selects "the plural form of aah": measured, 3,009 of the 11,877 multi-sense words (25.3%) take this path, and they are 3,009 of the 3,318 words the retired score gave a non-definition; the other 309 now select a definition.
7. Score, integer only — **one** term, no float anywhere in the document:
   - **`example`** — every band; **10** when the candidate's selected example is present, clean (strip-equal, no code point below `0x20` or from `0x7F` to `0x9F`), **4–18 whitespace tokens** long (`len(text.split())`), and contains the headword as a token compared after `casefold`, exactly or as a **regular inflection** (item 8); else 0. It is a **card-readiness** signal: a sense whose example already exists needs no agent-drafted sentence. It is not a sense signal and not a grade signal.
   - There is no `structural`, `sense_position` or `pos_dominance` term. Both retired terms are named here so a later version cannot reintroduce them quietly: `sense_position` was dump order by construction (pass-2 R-02) and `pos_dominance` counted sense proliferation, not usage (pass-2 R-04). `tables` is `{"aoa": "unavailable"}` and no table is read.
8. **Regular inflections, enumerated and pos-gated.** A token matches a headword `h` (case-folded) exactly, or — when `h` is all-`str.isalpha` and the candidate's `pos` admits the suffix — as a regular inflection built by these rules only:
   - `noun`, `name`: `h+s`, `h+es`, and final `y` after a non-vowel → `ies`;
   - `abbrev`: `h+s`;
   - `verb`: the noun forms, plus `h+ed`, `h+d`, final `y` after a non-vowel → `ied`, `h+ing`, final `e` dropped + `ing`, and the doubled final consonant + `ed`/`ing` when `h` ends consonant-vowel-consonant and that consonant is not `w`, `x` or `y`;
   - `adj`: the verb forms, plus `h+er`, `h+est`, `e`-dropped `er`/`est`, final `y` → `ier`/`iest`, doubled `er`/`est`;
   - `adv`: the comparative/superlative forms only;
   - every other `pos`: exact only.
   The record says which matched: `example_match` is `"exact"`, `"inflected"` or `null`; `"exact"` wins when both are present. No irregular form (`go`/`went`, `be`/`was`) and no external lexicon is used. Measured: 2,711 eligible senses gain the 10 only through an inflection and 105 words become strict instead of tied.
9. The rank document is the shape of §5.4: `schema`, `word`, `word_key`, `grade_band`, `candidate_count`, `edition`, `scoring`, `exclusion`, `selected` (with `margin`, `tie`, `components`, `example_tokens`, `example_match`, `definition`), `ranked` and `excluded`. `scoring.grade_signal` is `"none"`; `scoring.band_dependent` is `[]` (no score input depends on the band, pass-2 R-09) and `scoring.band_effects` is `["edition_warning", "exclusion_eligibility"]`; `scoring.weights` is `{"example": 10}`; `scoring.rules` carries `example_tokens: [4, 18]`, `example_match: ["exact", "inflected"]`, `input_order: "pos asc, etymology_number asc, sense_index asc"`, `tokenizer: "unicode-alnum-casefold"` and `validity: "first_gloss_is_a_definition"`. `components` holds exactly `example`, and it equals `score`. `candidate_count` is the number of candidates the document carried, so a truncated `--limit` fetch is visible (pass-2 R-11).
10. Tie-break and its record: higher score first, then lower `candidate_index`. `selected.margin` is the selected score minus the next-highest eligible score (`0` when it ties and `0` when it is the only eligible candidate); `selected.tie` is true when `margin` is 0 and more than one candidate is eligible; when it is true, one stderr line names the tied indexes ascending: `<word>: top score <score> ties candidates <i>, <i>`. **The invariant is the weak one, and the document says so:** the score and the margin survive any reordering of `candidates`; the *pick* survives only when the top score is unique, and on a tie it is decided by the array's order. `tie_break: "input_order"` means `pos asc, etymology_number asc, sense_index asc` — the fetch's `ORDER BY`, which groups parts of speech alphabetically — and never "the dictionary's own sense order" (pass-2 R-05).
11. Every list order is pinned: `ranked` by (score descending, `candidate_index` ascending), `excluded` by `candidate_index` ascending, `exclusion.tags`, `reasons` and the fallback warning by code point. No `set` is iterated on the output path. Output is `sort_keys=True`, UTF-8, exactly one trailing newline.
12. Determinism: no `time`, `random`, `datetime`, `uuid`, `os.environ`/`os.getenv` and no network import at module level or inside a function; `tests/test_disambiguate.py` walks the AST of **all three** scripts to prove it.
13. The token rule is a second copy of v0.2.0's (this module may not import `index_kaikki`); `tests/test_disambiguate.py` imports `index_kaikki.tokenize` and asserts the two agree on a fixed table of Unicode, punctuation, hyphenation and case cases.
14. `tests/test_disambiguate.py` covers the **fourteen** cases of mission §5.8, inline only, and the suite reads no fixture directory.
15. No other product file changes; no dependency is added.

## 3. Implementation Plan (Task List)

- [ ] Write the input path (bytes in, strict decode), the preconditions including the `sense_index`/`pos` check, the band table and the edition check including per-candidate editions.
- [ ] Implement tag exclusion, the adult-band document shape, the fallback warning, and the eligible set the validity rule then filters.
- [ ] Implement definition validity: the three reasons with their pinned patterns, the precedence-free `reasons` list, and the refusal path with its one-line stderr message and no stdout.
- [ ] Implement the token rule, the clean-example test, the 4–18 window, the pos-gated inflection table and `example_match`, recording `example_tokens`.
- [ ] Implement the one-term score, assert `components.example == score` on every entry, and the documented tie-break with `margin`/`tie` and the tied-index stderr line.
- [ ] Emit the document with the `scoring` object, `candidate_count`, pinned ordering and `sort_keys`, one trailing newline, through `sys.stdout.buffer`.
- [ ] Write the fourteen test cases, including the AST structural test, the `index_kaikki.tokenize` equivalence table, the validity units, the inflection table with its cross-pos rejections, and both halves of the reversal invariant.
- [ ] Run `uv run pytest tests/test_disambiguate.py`, then the real-data proof items.

## 4. The Negative Space (Constraints)

- **DO NOT** score gloss count, gloss depth, sense position, part-of-speech dominance or any property the fetch document does not carry; a term withdrawn for want of a measurement does not return under another name without one.
- **DO NOT** call the score, the pick or the document grade-aware: `scoring.grade_signal` is `"none"` and no field claims a reading-level, concreteness or age-of-acquisition measure.
- **DO NOT** select a candidate whose first gloss is not a definition, and **DO NOT** fall back to invalid candidates to keep a selection; refuse the document with one named line instead.
- **DO NOT** refuse a word whose candidates are all definitions but all tag-excluded: that is the fallback, and the word still ranks with a warning. The two eligibility rules have deliberately different defaults and the slice states both.
- **DO NOT** claim the pick survives reordering of the `candidates` array when the top score ties. The score and the margin are permutation-invariant; the pick is invariant only on a unique top, and a tie is always recorded and named on stderr.
- **DO NOT** define `input_order` as "the dictionary's own sense order". It is `pos asc, etymology_number asc, sense_index asc`, a systematic alphabetical preference of part of speech.
- **DO NOT** call the example term a sense signal. It measures card-readiness, `example_match` records how the headword matched, and the document never says the sentence illustrates *this* sense.
- **DO NOT** invent morphology beyond item 8: no irregular forms, no stemming library, no external lexicon, no suffix a candidate's part of speech cannot take.
- **DO NOT** open SQLite or import a database or network module — the fetch document is the whole input, and no frequency or norm table is read.
- **DO NOT** iterate a `set` on the output path, emit a float, a timestamp or a random tie-break, or write anything to stdout but the one document.
- **DO NOT** let a candidate's own `edition` escape the check because `index.edition` looks right.
- **DO NOT** rewrite a definition or an example sentence. Selection is not authoring.

## Proof contract

- [ ] `uv run pytest tests/test_disambiguate.py` exits 0 with every case named in the output.
- [ ] The real run: `fetch_word.py --db .cache/index.sqlite --word plant` then `disambiguate.py --fetch <that document> --grade-band k-2` exits 0 and selects candidate 0 (the organism, `pos: noun`, `sense_index: 0`) with `score: 10`, `selected.margin: 0`, `selected.tie: true`, `components` `example: 10`, `example_tokens: 6`, `example_match: "exact"`; all three candidates score 10 (the factory at 7 tokens exact, the verb at 14 tokens `inflected`), and the stderr line names the tied indexes `0, 1, 2`. The commands, the full rank document and its stderr are pasted, with the source document's CC-BY-SA-4.0 provenance noted.
- [ ] **The strict-top counterfactual:** the real *abide* document (verb `sense_index: 0` 10, verb `sense_index: 1` 0 because its example is 19 tokens) selects the same sense with the same `score: 10` and `selected.margin: 10`, `selected.tie: false`, after its `candidates` array is reversed; both `selected` blocks are pasted.
- [ ] **The tie counterfactual, stated as it is:** the reversed *plant* document exits 0 with the same three scores and the same `selected.margin: 0`, records `selected.tie: true`, and selects the **verb** sense (`pos: verb`, `sense_index: 0`) instead of the organism, because a tied top is decided by the array's order. Both documents' `selected` blocks and both stderr lines are pasted; the pair is the proof that the score and margin are order-independent and the pick is not, which is what the contract now claims.
- [ ] **The filter on real data:** the real *abbot* document selects the `noun` (score 0, `example_tokens: null`) and records the `name` candidate in `excluded` with `reasons: ["proper_noun"]`; the real *aahs* document exits 1 with one stderr line naming `form_of` and no stdout. Both runs are pasted.
- [ ] **The measured filter effect**, read-only over the index with the fetch chain reproduced: 32,256 form-of, 3,139 `name` and 122 stub senses of 73,204; the retired score picked one of those classes for **3,318 of 11,877** multi-sense words (2,737 `form_of`, 502 `proper_noun`, 79 `stub`); the new contract selects a definition for **8,868** and refuses **3,009** (25.3%), and of the 3,318 old non-definition picks 309 now select a definition while 3,009 are refused. The command and its full output are pasted, and every figure names the chain it was measured on.
- [ ] **The measured separation, with its basis named:** of the 8,868 rankable multi-sense words the top score is unique for **1,886** (21.3%) and tied for **6,982** (78.7%); margins `{0: 7,818, 10: 1,050}`; top scores `{0: 1,603, 10: 7,265}`; pick basis `{exact: 6,682, inflected: 638, no example match: 158, no example: 1,390}`. The measurement reads the fetch chain, not the dump alone, and the proof says so — the retired 6,740/5,137 figure was dump-only and could not be reproduced from a fetched document (pass-2 R-06).
- [ ] **The measured inflection effect:** 2,711 eligible senses gain the 10 only through a regular inflection, and the rule makes 105 words strict that the exact-token rule would tie; match kinds over eligible candidates are 15,746 `exact` and 2,818 `inflected`; a fixed table of (pos, headword, form) pairs, including the rejections (`planet` for a noun `plant`, `career` for a verb `care`, `potter` for a noun `pot`), is pasted with the test that pins it.
- [ ] Two runs of the real document are byte-identical on **stdout and stderr** (sha256 of each pasted), and a copy with its JSON keys reordered produces the same stdout bytes.
- [ ] The same document ranked under Python 3.10 and 3.12 (`uv run --python 3.10` / `--python 3.12`) produces byte-identical stdout; a divergence would halt the slice and is reported, not passed.
- [ ] `index_kaikki.tokenize` and the ranker's tokeniser return identical tokens for the fixed equivalence table; the table and the pass are pasted.
- [ ] The AST structural test passes over `disambiguate.py`, `lint.py` and `approval_hash.py`: no network, clock or randomness import at any depth and no `os.environ`/`os.getenv` access.
- [ ] An `enwiktionary` fixture under `k-2` exits 0 with `edition.matches: false` and one stderr line, and exits 1 under `--strict-edition`; a fixture whose candidate `edition` differs names that candidate in `mismatched_candidates` (transcript pasted).
- [ ] The measured tag vocabulary: the distinct-tag query over `.cache/index.sqlite` returns 32 values and an exact case-folded match on the six excluded tags returns no rows; both results are pasted, and the mission's metric is read against them (N-01).

## Replan (R-31, 2026-12-31)

The owner answered **A** on the ranker — *"A: honest record, drop the grade claim"* — on row
`qitem-human-answer-910c6d3ffb9bcd1c60b8` (`ranker-verdict: "a"`), in reply to the question row
`qitem-20261231181104-fb7c98a3a65daacf` that carried the second red-team pass. This replan is the
execution of that answer. R-29 (owner answer **B**, the sense-dominance term) is hereby withdrawn: the
second pass measured it and it did not hold, and the mission's trade-off log records R-31 as the row that
supersedes it. Only this unfinished slice changes; slices 01, 02 and 04, the frozen v0.1.0/v0.2.0 artefacts
and the ledger are untouched.

**What the second pass measured, and what this replan does about it.**

- **pass-2 R-03 — one pick in five was not a definition.** 22.7% of the old picks were form-of glosses, 78
  stubs and 502 part-of-speech `name` picks. The answer is item 5: a band-independent validity rule with
  three named reasons, recorded per candidate in `excluded`. It is the substance of the owner's sentence
  — the label comes off *and* the picks stop being non-definitions.
- **pass-2 R-01 — the invariant and the story disagreed.** Reversing an array flips the pick on every tied
  word, which under this contract is 6,982 of 8,868 rankable words. The negative space used to forbid any
  order-dependent pick while US2 permitted a tie to flip. Item 10 and the negative space now state the
  weak invariant the code can keep: score and margin are permutation-invariant, the pick is invariant only
  on a unique top, and a tie is always recorded. The proof carries both halves — `abide` for the strict
  case, `plant` for the flip — so the flip is demonstrated instead of discovered.
- **pass-2 R-05 — the tie-break was unnamed.** `scoring.rules.input_order` now spells out
  `pos asc, etymology_number asc, sense_index asc`, the fetch's own `ORDER BY`, and the document says it is
  a systematic alphabetical preference of part of speech. No content-derived tie key is invented: the
  owner said document the tie-break as it is.
- **pass-2 R-06 — the figures were measured on a different document than the product sees.** Every figure
  in this slice and in mission §1.1 is now measured on the fetch chain (dump example, then Tatoeba, then
  OEWN with the shared `used` set) and the proof item names the basis. The retired 6,740/5,137 figure
  reproduces only dump-only and is not used.
- **pass-2 R-08 — the example term decides picks and rejected inflected forms.** Item 8 accepts a regular
  inflection, pos-gated, and records which matched; measured, that restores the 10 to 2,711 eligible senses
  and makes 105 words strict. The fetch-side order dependence (supplement assignment by the shared `used`
  set) is not fixable here and becomes a named carry-forward: the ranker sees only the built document.
- **pass-2 R-02, R-04, R-07 — the claims about the retired terms.** With `sense_position` and
  `pos_dominance` removed, no document calls either a commonness or grade signal, and "the best default the
  document can support" is gone in favour of a default whose basis is recorded. The mission's §1.1 sample
  row that misreported `spring` and `can` is corrected.
- **pass-2 R-09, R-10, R-11, R-12.** `band_dependent` is `[]` with `band_effects` naming what the band
  actually changes; the score is stated as a two-level ordinal whose margin is a term count; `candidate_count`
  makes a truncated fetch visible; `sense_index` semantics and the fixture-only etymology path are carried
  forward, as before.
- **The residual this replan does not reach, stated rather than hidden.** 25 valid picks still carry a
  redirection gloss outside the form-of family ("a contraction of" 6, "the symbol for" 8, "a short way" 5,
  "another word for" 3, "a shortening" 2, "a form of" 1); the irregular forms of *be* that say "A form of the
  verb be…" are matched by item 5's third pattern and the rest of that class is not; a headword containing
  whitespace or a non-letter matches no token, so 218 multi-sense words record `example_match: null` and
  score their example 0. These are measured, named in the mission's carry-forwards, and not filtered.

**What changed in the seed.** The frontmatter `intent` and `verified`; `## 1. The Confidence Mandate`;
`## Mini-requirements` 5–10 (new validity, refusal, one-term score, the inflection table, the shape and the
tie-break), 14 stays fourteen; the task list; the negative space; the proof contract; this section and
`## Source material`. The slice id, its `depends_on` (`[]`), its touches and its oracle are unchanged. No
code exists yet, so no build was re-run and no finished slice was edited.

## Source material

- `missions/release-0.3.0/SPEC.md` §1.1, §5.3, §5.4, §5.8, §5.12 (R-31; R-29 superseded), §6
- Owner answer row `qitem-human-answer-910c6d3ffb9bcd1c60b8` (`ranker-verdict: "a"`); question row `qitem-20261231181104-fb7c98a3a65daacf`
- `spec/active/RedTeam_Report.md` (second pass) §R-01, §R-03, §R-05, §R-06, §R-08 and "Positive verifications"
- `plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py` (document shape, `build_candidate`, the `ORDER BY`, `select_example`'s shared `used` set)
- `plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py:348-367` (`tokenize`), `:424-440` (`json_array`, `glosses_are_usable`)
- `.cache/index.sqlite` (staged, CC-BY-SA-4.0 by provenance); read-only measurements of 2026-12-31 in `/tmp/vc_measure2/`

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- none
