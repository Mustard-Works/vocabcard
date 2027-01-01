---
id: OPR.0.3.0.3
slice: 03-sense-ranker
mission: release-0.3.0
status: done
stage: wip
verified: "2026-12-31 against the pass-2 findings (P2-01…P2-08) and the owner's content-gate answer A (R-33)"
created: "2026-12-31"
intent: "Select one candidate sense per word by edition routing, band tag exclusion, a definition-validity filter and a band-scoped content floor, rank the valid candidates by whether a clean 4–18-token example contains the headword exactly or as a regular inflection, and record the pick as a proposal with its one score component, the margin, whether it was a tie, every excluded candidate with its reason and every content flag the list raised — claiming no grade signal."
depends_on: []
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: audited
node_id: sense_ranker
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py, plugins/vocabcard/skills/vocab-core/data/content_flags.txt, tests/test_disambiguate.py]
hacf_oracle: [[uv, run, pytest, tests/test_disambiguate.py]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.3.0 sense selection — a definition-validity filter, a content floor, a card-readiness term, and an honest record

## Intent

Select one candidate sense per word by edition routing, band tag exclusion, a definition-validity filter and a band-scoped content floor, rank the valid candidates by whether a clean 4–18-token example contains the headword exactly or as a regular inflection, and record the pick as a proposal with its one score component, the margin, whether it was a tie, every excluded candidate with its reason and every content flag the list raised — claiming no grade signal.

## Covers

US1, US2, US3, US8, US9, US10

## 1. The Confidence Mandate

**Score: 10/10.** The second red-team pass measured the R-29 grade term and it did not hold: `sense_position` is the dump's array offset by construction (pass-2 R-02), reversing the `candidates` array flips the pick on 39.1% of multi-sense words (pass-2 R-01), and 22.7% of the picks were not definitions at all (pass-2 R-03). The owner answered **A** on row `qitem-human-answer-910c6d3ffb9bcd1c60b8` (*"A: honest record, drop the grade claim"*), so the R-31 replan removed the grade term and put a measured definition-validity filter in its place. A short third pass then read that contract and returned eight findings (P2-01…P2-08, verdict HOLD with five required edits), and R-32 applied them while leaving one decision open — the content gate, P2-02, and it was the owner's. The owner answered it on row `qitem-20261231194218-c10460d684d8fa80`: **block the flagged senses for the school bands and keep the seal**, mapped onto this contract by R-33 in words rather than by the placeholder's own option letters. Nothing is open, so the score is 10/10; what a 10 does not buy is restated at the end of this section.

Every number below was measured against `.cache/index.sqlite` on the real fetch chain — dump example first, then Tatoeba, then OEWN with `fetch_word.py`'s shared `used` set — because the retired 6,740/5,137 figure was measured dump-only and could not be reproduced from a fetched document (pass-2 R-06). The content counts R-33 adds are gloss-side and therefore dump-sourced by construction; the section says which basis each figure has.

**What the filter guarantees, measured.** It has three clauses: 32,256 of 73,204 senses (44.1%) carry a form-of gloss, 3,139 carry a `name` part of speech and 122 are stubs; the old score picked one of those classes for **3,318 of 11,877** multi-sense words (27.9%), and the new contract selects a candidate outside those three classes for **8,868** and refuses **3,009** (25.3%). What it guarantees is exactly that — never a candidate whose first gloss matches one of the three patterns — and not "never a non-definition": **57** picks open with a redirection gloss outside the form-of family, **10** of them the only eligible candidate because the filter removed the alternatives (pass-2 P2-01, re-measured by R-34), and they are a recorded carry-forward, not a claim. The figure is reproducible, which R-32's was not: the family is one case-insensitive search pattern — `^(?:the |an? )?(?:contraction|short(?:ened)? form|shortening|short way|another word|another way|symbol|abbreviation)\b|\b(?:is|are) (?:short for|another word for)\b|\bis a short way of\b` — applied to each pick's normalised first gloss over the 8,868 words the contract ranks at `college`, "only eligible" meaning the pick was the sole entry in `ranked`. R-32's **75 / 19** came from a pass-2 family whose exact rule was never written into the tree, so no reader could reproduce it; R-34 replaces it with this one.

**The content floor, and what it is worth.** The owner's answer adds a third eligibility rule, band-scoped: a candidate whose first gloss carries a word from the project's own content list is ineligible for `k-2`, `3-5`, `6-8` and `9-12`, and remains eligible for `college`, `gre` and `custom`. The list ships in-repo (63 single-token entries, two annotated categories), the rule is a whole-token casefolded match, the exclusion is recorded per candidate with its category, and an operator may allow a named candidate through with `--allow-flagged`, which the document records. Measured over the index: **482 of 73,204** senses (0.66%) carry a listed term in their first gloss, which is **486 category hits** — 454 `sexual` and 32 `sexual-violence`, four senses matching both — and **413 of 53,891** words carry at least one. Of the 11,877 multi-sense words, **37** have every validity-eligible candidate flagged and are refused at the school bands on top of the 3,009 validity refusals (**8,831** rankable there against 8,868 before), and **162** rankable words lose at least one candidate to a flag and still rank. The three picks pass 2 measured change as the owner's answer requires: `johnson` — a `tie: false` unique top under the old contract — is now refused at `k-2`; `balls` loses its testicles sense and ranks the remaining noun; `bob` loses its vibrator sense and ranks another candidate. The list is a **floor, not a content clearance**, and detection is imperfect in both directions; the approval seal is unchanged and remains the human review every card passes.

**The pick is a proposal.** One term remains, `example`, and it is a card-readiness signal, not a grade: **7,321** of the pre-gate 8,868 picks carry an example whose tokens include the headword (6,683 exactly, 638 as a regular inflection), **7,265** of them score 10, and **56** match the headword but fail the clean 4–18-token test. On that same pre-gate population the score separates **1,886** words (21.3%) and ties **6,982** (78.7%) — and on those 6,982 the pick is the alphabetically-first eligible part of speech, **1,432** of them at a top score of 0 and **1,255** with no example at all, so on those the score carries no information. Item 13 says what that means and where the flag must reach.

Whether the pick reads well to a teacher remains measured by the proof's recorded documents and claimed nowhere. What the 10 does not buy: the validity filter's recall, the content list's coverage, and the two-thirds of the tie population the score cannot separate. Those are recorded limits of a stated contract, not uncertainties left in it.

## The content gate — the owner's answer (P2-02)

**STATUS: DECIDED AND IMPLEMENTED. The owner's word, verbatim in the lead's relay: block the flagged senses for the school bands and keep the seal.** The decision is row `qitem-20261231194218-c10460d684d8fa80`; the lead's replan instruction carried it with the note that the option labels in the old placeholder were **this slice's** A/B/C and not the answer's, so the rule below is the answer mapped in words, not an option letter copied across.

**What pass 2 measured.** Three k-2 picks whose first gloss is an explicit sexual gloss, none of them tagged: `johnson` (noun, score 10, **`tie: false`** — the only definition, because both `name` senses are filtered), `balls` ("Another word for the testicles.", `tie: true`) and `bob` (`abbrev`, "…slang for a vibrator.", `tie: true`). The six-tag exclusion is inert on this index — 0 of 73,204 senses carry any of the six tags — so before R-33 the validity filter was the only content gate the contract had, and it passed all three.

**The list.** `plugins/vocabcard/skills/vocab-core/data/content_flags.txt`, list id `vocabcard.content-flags/v1`: a header, SPDX comment lines (`MIT`, and the repository's `plugins/**` REUSE block covers the path), and 63 entries of `<term><TAB><category>` — **`sexual`** and **`sexual-violence`**. Terms are casefolded single tokens, the file is sorted by code point, and a person can read the whole list in one sitting. It is product data, not third-party data: this project authored it, no external list was consulted, and no licence was read for it. It is loaded on every run, and its sha256 is recorded in every rank document as `content.list_sha256`, so a reader can tell which list decided.

**The rule.** A candidate is **content-flagged** when a token of its first gloss — the exact token rule item 16 pins, maximal `str.isalnum()` runs compared after `str.casefold()` — equals a listed term. The match is a **whole token, never a substring**, the same discipline the tag rule uses. The first gloss is the text the card would print, so the rule reads exactly the field the product ships. A flagged candidate is **ineligible for `k-2`, `3-5`, `6-8` and `9-12`** and **remains eligible for `college`, `gre` and `custom`**, which record `content.applied: false` and match nothing — the same shape as tag exclusion. The exclusion is recorded per candidate in `excluded[].reasons` as `content:<category>` (one entry per distinct matched category, sorted by code point) and per word in the top-level `content` object, so it is legible beside the validity exclusions rather than hidden. **There is no fallback**: when the rule leaves no eligible candidate, the word is refused (item 9), because a fallback would reopen exactly the sense the owner asked to block. The three eligibility rules keep three defaults on purpose: tag exclusion falls back with a warning, validity refuses, content refuses.

**The override.** `--allow-flagged <candidate_index>` (repeatable) lets the operator allow one content-flagged candidate through for this word. Every use is recorded, never silent: the allowed index appears in `content.override.candidates`, `content.override.applied` is true, the match stays in `content.matches`, and one stderr line names the candidate and its category. The override applies only where the list applies; an index the list did not flag, an index named twice, an out-of-range index, or the flag under `college`, `gre` or `custom` exits 2 with one line and no document. It overrides nothing else — validity and tag exclusions stay, because the owner's word was about content.

**What it does not claim.** The list is a **floor, not a content clearance**: a gloss that avoids its terms is not thereby suitable for children, a phrase that reduces to none of its tokens is missed, and a legitimate use of a listed word is caught. The **approval hash stays on every card** and the human seal remains the review that decides what prints; the gate narrows what the ranker offers and neither replaces nor widens the seal. The terms themselves live in the data file, the tests and the rank document's record; they are kept out of `README.md`, `CHANGELOG.md` and every public-facing document.

**The three measured cases are the acceptance.** Each is a proof item below: real `johnson` under `k-2` refuses with its category named and no document, and under `college` ranks with `content.applied: false`; real `balls` and `bob` under `k-2` record the flagged candidate in `excluded` with `content:sexual` and in `content.matches`, and rank another candidate; and real `johnson` with `--allow-flagged 2` under `k-2` selects the previously flagged candidate and records the override.

## Mini-requirements

1. `disambiguate.py --fetch <path|-> --grade-band <band> [--strict-edition] [--allow-flagged <index> ...]` reads the document from a path or stdin. Stdin is read as bytes and decoded UTF-8 strictly, and stdout is written through `sys.stdout.buffer`; invalid input bytes exit 1 with one line.
2. Preconditions exit 1 with one stderr line and no stdout: not valid UTF-8, not valid JSON, `schema != "vocabcard.fetch/v1"`, `found` not `true`, `candidates` empty, or a candidate whose `sense_index` is not a non-negative integer or whose `pos` is not a non-empty string (the inputs the score and the filters read). A band outside the seven values, an unreadable path or an invalid `--allow-flagged` value exits 2.
3. Edition routing is a precondition, not a score: `k-2`/`3-5` expect `simple-enwiktionary`, `6-8`/`9-12`/`college`/`gre` expect `enwiktionary`, `custom` expects nothing. `edition.matches` is true only when `index.edition` equals the expectation **and** every candidate's own `edition` equals `index.edition`; the document records `expected`, `actual`, `matches` and `mismatched_candidates` (ascending indexes, `[]` when none). A mismatch prints one stderr line and continues; `--strict-edition` makes it exit 1.
4. Tag exclusion: for `k-2`…`9-12` a candidate is ineligible when any tag, case-folded, is exactly one of `{obsolete, archaic, rare, vulgar, slang, dialectal}` — whole-tag match, never substring. `college`, `gre` and `custom` exclude nothing and record `exclusion` as `{"applied": false, "tags": [], "fallback": false}`. If exclusion would remove every candidate, all become eligible again, `exclusion.fallback` is true, and one warning names the tags in code-point order.
5. **Definition validity, a second and band-independent eligibility rule.** A candidate is ineligible when its first gloss matches one of three measured non-definition classes. Those three classes are what "not a definition" means in this contract: the rule's precision on them is exact and its recall is not complete, so item 9 refuses by naming classes rather than claiming "no definition" in general. The classes are, and the tests and proof pin each:
   - **`form_of`** — after stripping one leading `:` and any surrounding whitespace and collapsing internal whitespace runs to one space, the case-folded first gloss matches a grammatical-form redirection: an optional `the | a | an`, then one of `plural`, `singular`, `third-person singular` (or `third person singular`), `past tense`, `past participle`, `past tense and past participle`, `past and past participle`, `present participle`, `simple past`, `simple present`, `comparative`, `superlative`, `negative`, `alternate`, `alternative`, `misspelling`, then an optional ` form` or ` spelling`, then ` of` (the alternatives are tried longest-first, so `past tense and past participle` matches before `past tense`); **or** it matches `used to form the <one of those grammatical terms> of`; **or** it matches `a|the <optional present-tense or past-tense > form of the verb be`. Measured over the index: 32,256 senses (44.1%).
   - **`stub`** — after the same strip, the first gloss is empty, or begins with a maintenance notice: `this short section needs someone`, `this short entry needs someone`, `template:`. Measured: 122 senses.
   - **`proper_noun`** — the candidate's `pos` is exactly `name`. Measured: 3,139 senses.
   **Exactly one validity reason per candidate, by the fixed precedence `proper_noun` > `form_of` > `stub`.** 21 of the 73,204 senses match both `form_of` and `proper_noun` — a `name` candidate whose gloss is a plural or alternative form: `bibles` ("The plural form of Bible…"), `koreans`, `macao`, `mackenzie`, `muslims`, `new yorkers` and 15 more. `proper_noun` wins because that is the honest class for them and because it is what makes the published partition **32,256 / 3,139 / 122 / 37,687** sum to 73,204; under `form_of` precedence the same senses count 32,277 and 3,118. `stub` overlaps neither, and no candidate matches all three. A test pins `bibles` at `reasons: ["proper_noun"]` and asserts the four counts sum to the population; item 9's count order `form_of`, `stub`, `proper_noun` is a display order and not the precedence.
6. **The content list, a shipped product file.** `disambiguate.py` loads `<its own directory>/../data/content_flags.txt` as bytes, decoded UTF-8 strictly, on every run and for every band, and records `content.list` as `vocabcard.content-flags/v1` and `content.list_sha256` as the SHA-256 of those bytes (64 lowercase hex). The format: a blank line or a line whose stripped form starts with `#` is ignored; every other line has exactly two tab-separated fields, `<term>` and `<category>`; `<term>` is non-empty, `term.isalnum()` is true and `term == term.casefold()` (one token, as the tokeniser below can produce it); `<category>` matches `^[a-z][a-z-]*$`; no term appears twice; the terms are in ascending code-point order; at least one entry exists. A missing or unreadable file, invalid UTF-8, a line that breaks any of those rules, or an empty list exits 1 with one stderr line naming the file and the line number and nothing on stdout. The parser iterates the file in order and builds no `set`.
7. **The content floor, a third and band-scoped eligibility rule.** A candidate is content-flagged when any token of its first gloss (item 16's tokeniser, applied to the raw first gloss) equals a listed term — whole-token comparison after casefold, never a substring — and the candidate is then ineligible for `k-2`, `3-5`, `6-8` and `9-12`. For `college`, `gre` and `custom` the rule does not apply and the document records `content` with `applied: false`, `matches: []` and the list id and digest. **There is no fallback:** when the rule leaves no eligible candidate the word is refused by item 9. The rule runs after tag exclusion and validity; it never removes the one validity reason a candidate carries, and a candidate it flags is recorded in `excluded` with its `content:<category>` entries (one per distinct matched category, sorted by code point) added to its `tag:<tag>` entries and its validity reason, if it has one.
8. **The operator override, recorded when used.** `--allow-flagged <candidate_index>`, repeatable, allows that content-flagged candidate to be eligible again. Each use is recorded: `content.override` is `{"applied": true, "candidates": [...]}` with the indexes ascending and deduplicated by refusal, and one stderr line reads `<word>: content override allowed candidate <i> (content:<category>)`. The match stays in `content.matches`, so a reader sees that the pick was flagged and that the operator allowed it. An index out of range, an index the content rule did not flag for this word, an index named twice, or any `--allow-flagged` when `content.applied` is false exits 2 with one stderr line and no stdout. The override never makes a tag-excluded or validity-ineligible candidate eligible.
9. **Refusal, not a fallback.** After tag exclusion (including its fallback), validity and the content rule, when no candidate is eligible the ranker exits 1 with one stderr line and no stdout. Two lines, and the precedence between them is fixed: **validity first**, because it is band-independent — `<word>: no candidate carries a definition (<reason> <n>, …); this entry is out of scope for a base-form common-word list`, with only non-zero counts, in the fixed order `form_of`, `stub`, `proper_noun`; then **content**, when at least one candidate passed validity and the list removed the rest — `<word>: no candidate carries an unflagged definition (content:<category> <n>, …); this entry is out of scope for a school-band deck`, with only non-zero category counts, sorted by code point. The validity tail is a **scope statement, not a diagnosis** (pass-2 P2-05): the reasons in the same line name the class, so an all-`name` word reads `proper_noun 1` and is not told it is not a common word. Measured, 3,009 of the 11,877 multi-sense words (25.3%) take the validity path, and a school band takes the content path for a further **37**. The population behind the 25.3% is named by candidate class so the scope claim stays true: **366 are all-`name`** (`april`, `june`, `america`, `jupiter`), **2,553 are all-`form_of`** — every candidate is a grammatical-form redirection, which is what an inflected headword overwhelmingly looks like — and **90 are mixed**, carrying both a `name` and a `form_of` candidate (`bibles`, `drew`, `lent`, `schmoe`, …); 366 + 2,553 + 90 = 3,009. R-32's "2,633 inflected headwords / 10 base-form words refused for a gloss the filter does not recognise" was a labelling the tree cannot reproduce, and all ten of its named words are in fact recognised: seven (`are`, `did`, `got`, `had`, `shrunk`, `swung`, `were`) are all-`form_of`, because item 5's third pattern is prefix-anchored and their glosses open "A form of the verb be…", and three (`drew`, `lent`, `schmoe`) carry a `proper_noun` candidate beside a `form_of` one and sit in the mixed 90. R-34 re-derived the split by candidate class, the rule the measurement applies. The **25.3% is measured over multi-sense index words**; the **1,994 single-sense `name` words** (`january`, `monday`, `sunday`) are refused by the same rule and lie outside that denominator (P2-03, P2-05).
10. Score, integer only — **one** term, no float anywhere in the document:
   - **`example`** — every band; **10** when the candidate's selected example is present, clean (strip-equal, no code point below `0x20` or from `0x7F` to `0x9F`), **4–18 whitespace tokens** long (`len(text.split())`), and contains the headword as a token compared after `casefold`, exactly or as a **regular inflection** (item 11); else 0. It is a **card-readiness** signal: a sense whose example contains the headword *may* need no agent-drafted sentence — **may**, because the term cannot say the sentence illustrates *this* sense. Measured on the real *plant* document, the factory-sense candidate ("A plant is a factory.") scores 10 on "When should we **plant** the pepper seeds?", which is a verb use (pass-2 P2-07). A wrong-sense example is worse than none, so the builder still reads the sentence; the term is not a sense signal and not a grade signal.
   - There is no `structural`, `sense_position` or `pos_dominance` term. Both retired terms are named here so a later version cannot reintroduce them quietly: `sense_position` was dump order by construction (pass-2 R-02) and `pos_dominance` counted sense proliferation, not usage (pass-2 R-04). `tables` is `{"aoa": "unavailable"}` and no table is read.
11. **Regular inflections, enumerated and pos-gated.** A token matches a headword `h` (case-folded) exactly, or — when `h` is all-`str.isalpha` and the candidate's `pos` admits the suffix — as a regular inflection built by these rules only:
   - `noun`, `name`: `h+s`, `h+es`, and final `y` after a non-vowel → `ies`;
   - `abbrev`: `h+s`;
   - `verb`: the noun forms, plus `h+ed`, `h+d`, final `y` after a non-vowel → `ied`, `h+ing`, final `e` dropped + `ing`, and the doubled final consonant + `ed`/`ing` when `h` ends consonant-vowel-consonant and that consonant is not `w`, `x` or `y`;
   - `adj`: the verb forms, plus `h+er`, `h+est`, `e`-dropped `er`/`est`, final `y` → `ier`/`iest`, doubled `er`/`est`;
   - `adv`: the comparative/superlative forms only;
   - every other `pos`: exact only.
   The record says which matched: `example_match` is `"exact"`, `"inflected"` or `null`; `"exact"` wins when both are present. **`example_match` is the token comparison whenever an example is present, and it survives a failed window and an unclean example** (pass-2 P2-08): the match is recorded even when the example is 2 tokens, 19 tokens or not strip-equal, and only the score requires the clean 4–18 test. Measured over the 8,868 picks: **7,321** carry a match (6,683 exact, 638 inflected), **7,265** of them score 10, and **56** carry a match and score 0 because the clean/4–18 test fails (55 outside the window, 1 unclean); **1,547** carry no match (1,390 no example at all, 157 an example without the headword). The R-31 basis figure 7,320 suppressed the match on the unclean example; this rule records it, which is the pass-2 reproduction's 56. No irregular form (`go`/`went`, `be`/`was`) and no external lexicon is used. Measured: 2,711 eligible senses gain the 10 only through an inflection and 105 words become strict instead of tied.
12. The rank document is the shape of §5.4: `schema`, `word`, `word_key`, `grade_band`, `candidate_count`, `edition`, `scoring`, `exclusion`, `content`, `selected` (with `margin`, `tie`, `components`, `example_tokens`, `example_match`, `definition`), `ranked` and `excluded`. `scoring.grade_signal` is `"none"`; `scoring.band_dependent` is `[]` (no score input depends on the band, pass-2 R-09) and `scoring.band_effects` is `["edition_warning", "exclusion_eligibility", "content_eligibility"]`; `scoring.weights` is `{"example": 10}`; `scoring.rules` carries `example_tokens: [4, 18]`, `example_match: ["exact", "inflected"]`, `input_order: "pos asc, etymology_number asc, sense_index asc"`, `tokenizer: "unicode-alnum-casefold"`, `validity: "first_gloss_not_form_of_stub_or_name"` and `content: "first_gloss_token_not_in_content_list"` — each rule's name says what it checks, since "first gloss is a definition" was the claim P2-01 refuted. `components` holds exactly `example`, and it equals `score`. `candidate_count` is the number of candidates the document carried, so a truncated `--limit` fetch is visible (pass-2 R-11). `example_match` follows item 11's rule, so a 0 score with a match is a clean-or-window miss and a 0 without one is no token match. `content` is `{"applied", "list", "list_sha256", "matches", "override"}`: `matches` is a list of `{"candidate_index", "categories", "terms"}` sorted by `candidate_index` with both inner lists sorted by code point, holding every flagged candidate including an allowed one; `override` is `{"applied", "candidates"}` with the indexes ascending and `[]` when unused. `excluded[].reasons` holds its `tag:<tag>` entries, **exactly one** validity reason when it has one (item 5), and its `content:<category>` entries (item 7).
13. Tie-break and its record: higher score first, then lower `candidate_index`. `selected.margin` is the selected score minus the next-highest eligible score (`0` when it ties and `0` when it is the only eligible candidate); `selected.tie` is true when `margin` is 0 and more than one candidate is eligible; when it is true, one stderr line names the tied indexes ascending: `<word>: top score <score> ties candidates <i>, <i>`. **The invariant is the weak one, and the document says so:** the score and the margin survive any reordering of `candidates`; the *pick* survives only when the top score is unique, and on a tie it is decided by the array's order. `tie_break: "input_order"` means `pos asc, etymology_number asc, sense_index asc` — the fetch's `ORDER BY`, which groups parts of speech alphabetically — and never "the dictionary's own sense order" (pass-2 R-05).

   **The pick is a proposal, not a selection rule (P2-06).** The score resolves **1,886 of 8,868** rankable words (21.3%); on the other **6,982 (78.7%)** the pick is the alphabetically-first eligible part of speech — an adjective before a noun before a verb, then the earliest sense — and **1,432** of those ties carry a top score of 0, **1,255** of them with no example at all, so on those the score carries no information whatever. The flag must reach the step that builds a card: in v0.3.0 that step does not exist, so the record is `selected.tie: true` / `selected.margin: 0` in the rank document plus the stderr line, and a consumer that does not read `selected.tie` has no record of the tie at all. **v0.5.0's skills chain is the first deck step and must read `selected.tie` and mark the card for review — a tied pick is never auto-accepted**; that is a carry-forward in the mission (§5.13), because v0.3.0's scope ends at the document. A deck builder who reads the document sees, for every tied word, that the document's order decided and how much the top did not separate.
14. Every list order is pinned: `ranked` by (score descending, `candidate_index` ascending), `excluded` by `candidate_index` ascending, `exclusion.tags`, `reasons`, `content.matches` and the fallback warning by code point; each `reasons` list holds its `tag:<tag>` entries, its one validity reason when it has one, and its `content:<category>` entries. No `set` is iterated on the output path. Output is `sort_keys=True`, UTF-8, exactly one trailing newline.
15. Determinism: no `time`, `random`, `datetime`, `uuid`, `os.environ`/`os.getenv` and no network import at module level or inside a function; `tests/test_disambiguate.py` walks the AST of **all three** scripts to prove it. The content list is read from a path derived from the script's own `__file__`, so the working directory does not change the answer.
16. The token rule is a second copy of v0.2.0's (this module may not import `index_kaikki`); `tests/test_disambiguate.py` imports `index_kaikki.tokenize` and asserts the two agree on a fixed table of Unicode, punctuation, hyphenation and case cases.
17. `tests/test_disambiguate.py` covers the **seventeen** cases of mission §5.8, inline only, and the suite reads no fixture directory.
18. The only product files this slice creates are `disambiguate.py`, its test module and `plugins/vocabcard/skills/vocab-core/data/content_flags.txt`; no other product file changes and no dependency is added.

## 3. Implementation Plan (Task List)

- [x] Write the input path (bytes in, strict decode), the preconditions including the `sense_index`/`pos` check, the band table and the edition check including per-candidate editions.
- [x] Implement tag exclusion, the adult-band document shape, the fallback warning, and the eligible set the validity rule then filters.
- [x] Implement definition validity: the three reasons with their pinned patterns, the one-reason precedence `proper_noun` > `form_of` > `stub`, the `reasons` list, and the validity refusal path with its one-line scope message and no stdout.
- [x] Implement the content list: the loader with its format checks and digest, the whole-token flag over the first gloss, the school-band scope with `content.applied`, the content refusal path with no fallback, the `content` object, the per-candidate `content:<category>` reasons, and `--allow-flagged` with its record and its exit-2 cases.
- [x] Implement the token rule, the clean-example test, the 4–18 window, the pos-gated inflection table and `example_match` recorded on the bare token comparison, with `example_tokens`.
- [x] Implement the one-term score, assert `components.example == score` on every entry, and the documented tie-break with `margin`/`tie` and the tied-index stderr line.
- [x] Emit the document with the `scoring` and `content` objects, `candidate_count`, pinned ordering and `sort_keys`, one trailing newline, through `sys.stdout.buffer`.
- [x] Write the seventeen test cases, including the AST structural test, the `index_kaikki.tokenize` equivalence table, the validity units, the inflection table with its cross-pos rejections, and both halves of the reversal invariant.
- [x] Run `uv run pytest tests/test_disambiguate.py`, then the real-data proof items, including the three content-gate cases and the override.

## 4. The Negative Space (Constraints)

- **DO NOT** score gloss count, gloss depth, sense position, part-of-speech dominance or any property the fetch document does not carry; a term withdrawn for want of a measurement does not return under another name without one.
- **DO NOT** call the score, the pick or the document grade-aware: `scoring.grade_signal` is `"none"` and no field claims a reading-level, concreteness or age-of-acquisition measure.
- **DO NOT** select a candidate whose first gloss matches one of item 5's three classes, and **DO NOT** fall back to such a candidate to keep a selection; refuse the document with one named line instead. **DO NOT** restate that as "every selected candidate is a definition": 57 picks carry a redirection gloss outside the family, and the slice records the number rather than the absolute.
- **DO NOT** treat the content floor as a content clearance, and **DO NOT** say a card passed it is suitable for children. The list is a floor: a gloss that avoids its terms is not thereby acceptable, a phrase that reduces to none of its tokens is missed, and a legitimate use of a listed word is caught. Say so wherever the gate is described.
- **DO NOT** fall back to a content-flagged candidate to keep a selection, and **DO NOT** widen `--allow-flagged` past the content rule: it allows a named candidate through that one rule and nothing else. A refusal that the list caused is a refusal, not an empty card.
- **DO NOT** ship the list's terms in `README.md`, `CHANGELOG.md`, a proof pasted into a document or any other public-facing file. The data file, the tests and the rank document's `content.matches` are where they live.
- **DO NOT** let the content list change what an `college`, `gre` or `custom` run selects, or write a document whose `content.applied` disagrees with the band the document names.
- **DO NOT** claim the list was read from, derived from or checked against a third-party data set: this project authored it, and no external list or licence was consulted.
- **DO NOT** claim the approval seal was weakened, widened or replaced by the content gate. The ten-field hash is unchanged and every card still carries it; the gate narrows what the ranker offers.
- **DO NOT** present the pick as chosen on evidence. On 6,982 of 8,868 rankable words it is the alphabetically-first eligible part of speech; the document calls it a proposal, records the tie, and the deck-step requirement is to read that flag (v0.5.0).
- **DO NOT** refuse a word whose candidates are all definitions but all tag-excluded: that is the fallback, and the word still ranks with a warning. The three eligibility rules have deliberately different defaults and the slice states all three.
- **DO NOT** claim the pick survives reordering of the `candidates` array when the top score ties. The score and the margin are permutation-invariant; the pick is invariant only on a unique top, and a tie is always recorded and named on stderr.
- **DO NOT** define `input_order` as "the dictionary's own sense order". It is `pos asc, etymology_number asc, sense_index asc`, a systematic alphabetical preference of part of speech.
- **DO NOT** call the example term a sense signal, and **DO NOT** call the example "usable" or say the builder "need not draft one". It measures card-readiness; `example_match` records that a token matched, not which token and not which use, and the factory-sense *plant* candidate scores 10 on a verb-use sentence.
- **DO NOT** null `example_match` because the window failed or the example was unclean. The match is the token comparison; only the score requires the clean 4–18 test.
- **DO NOT** invent morphology beyond item 11: no irregular forms, no stemming library, no external lexicon, no suffix a candidate's part of speech cannot take.
- **DO NOT** open SQLite or import a database or network module — the fetch document and the shipped content list are the whole input, and no frequency or norm table is read.
- **DO NOT** iterate a `set` on the output path, emit a float, a timestamp or a random tie-break, or write anything to stdout but the one document.
- **DO NOT** let a candidate's own `edition` escape the check because `index.edition` looks right.
- **DO NOT** rewrite a definition or an example sentence. Selection is not authoring.

## Proof contract

- [ ] `uv run pytest tests/test_disambiguate.py` exits 0 with every case named in the output.
- [ ] The real run: `fetch_word.py --db .cache/index.sqlite --word plant` then `disambiguate.py --fetch <that document> --grade-band k-2` exits 0 and selects candidate 0 (the organism, `pos: noun`, `sense_index: 0`) with `score: 10`, `selected.margin: 0`, `selected.tie: true`, `components` `example: 10`, `example_tokens: 6`, `example_match: "exact"`; all three candidates score 10 (the factory at 7 tokens exact, the verb at 14 tokens `inflected`), and the stderr line names the tied indexes `0, 1, 2`. **The proof names the factory's 10 as a wrong-sense match**: its selected example is "When should we plant the pepper seeds?", a verb use, which the record cannot distinguish from a correct exact match — that is the term's measured limit (P2-07), not a clean third example. The commands, the full rank document and its stderr are pasted, with the source document's CC-BY-SA-4.0 provenance noted.
- [ ] **The strict-top counterfactual:** the real *abide* document (verb `sense_index: 0` 10, verb `sense_index: 1` 0 because its example is 19 tokens) selects the same sense with the same `score: 10` and `selected.margin: 10`, `selected.tie: false`, after its `candidates` array is reversed; both `selected` blocks are pasted.
- [ ] **The tie counterfactual, stated as it is:** the reversed *plant* document exits 0 with the same three scores and the same `selected.margin: 0`, records `selected.tie: true`, and selects the **verb** sense (`pos: verb`, `sense_index: 0`) instead of the organism, because a tied top is decided by the array's order. Both documents' `selected` blocks and both stderr lines are pasted; the pair is the proof that the score and margin are order-independent and the pick is not, which is what the contract now claims.
- [ ] **The filter on real data:** the real *abbot* document selects the `noun` (score 0, `example_tokens: null`) and records the `name` candidate in `excluded` with `reasons: ["proper_noun"]`; the real *aahs* document exits 1 with one stderr line naming `form_of` and no stdout. Both runs are pasted.
- [ ] **The measured filter effect**, read-only over the index with the fetch chain reproduced: 32,256 form-of, 3,139 `name` and 122 stub senses of 73,204 under the precedence `proper_noun` > `form_of` > `stub`, whose four counts sum to the population; the 21 senses that match both `form_of` and `proper_noun` are counted once and listed; the retired score picked one of those classes for **3,318 of 11,877** multi-sense words (2,737 `form_of`, 502 `proper_noun`, 79 `stub`); the new contract selects a candidate outside the classes for **8,868** and refuses **3,009** (25.3%), and of the 3,318 old non-definition picks 309 now select a candidate outside the classes while 3,009 are refused. **The residual is counted, not claimed away:** **57** picks open with a redirection gloss outside the form-of family under R-34's recorded pattern, **10** of them the only eligible candidate; the refusal population is split by candidate class into **366** all-`name`, **2,553** all-`form_of` and **90** mixed. The command and its full output are pasted, and every figure names the chain it was measured on.
- [ ] **The precedence and the refusal line, pinned by a unit and a run:** the `bibles` candidate (`pos: name`, "The plural form of Bible…") is ineligible with `reasons: ["proper_noun"]` and not both reasons; the real *aahs* refusal line reads `aahs: no candidate carries a definition (form_of 2); this entry is out of scope for a base-form common-word list`; an all-`name` fixture's line names `proper_noun` rather than claiming the word is not a common one. Both are pasted.
- [ ] **The content gate on the three measured picks.** Real `johnson` under `k-2` exits 1 with one stderr line naming `content:sexual` and writes no document; the same document under `college` exits 0, selects candidate 2 and records `content.applied: false`. Real `balls` under `k-2` exits 0, lists candidate 2 in `excluded` with `reasons` holding `content:sexual`, records it in `content.matches`, and selects candidate 3. Real `bob` under `k-2` exits 0, lists candidate 0 in `excluded` and in `content.matches`, and selects one of candidates 1, 2 and 5. Every command, document and stderr line is pasted, and no term is quoted outside the rank document's own record.
- [ ] **The operator override, on the sharpest case.** Real `johnson` under `k-2` with `--allow-flagged 2` exits 0, selects candidate 2, records `content.override {"applied": true, "candidates": [2]}` while keeping candidate 2's match in `content.matches`, and prints one stderr line naming candidate 2 and its category. On the same document, `--allow-flagged 1` (a `name` candidate the list did not flag) exits 2 with one line and no stdout, and `--allow-flagged 2` under `college` exits 2. All runs are pasted.
- [ ] **The content list's shape and its failures:** the shipped file parses to **63** entries — 52 `sexual`, 11 `sexual-violence` — sorted by code point, unique, every term one casefolded token; its sha256 is pasted and equals the document's `content.list_sha256`; the three measured terms each appear once. A missing file, a duplicate term, an out-of-order line, a malformed line and a term that is not one token each exit 1 with one line and no stdout.
- [ ] **The measured content effect**, read-only over the index: **482 of 73,204** senses (0.66%) carry a listed term in their first gloss — **486 category hits**, 454 `sexual` and 32 `sexual-violence`, four senses matching both — and **413 of 53,891** words carry at least one; of the 11,877 multi-sense words, **37** have every validity-eligible candidate flagged and are refused at the school bands on top of the 3,009 (**8,831** rankable there against 8,868), and **162** rankable words lose at least one candidate to a flag and still rank. The command and its full output are pasted, and the proof states that these counts are gloss-side and therefore dump-sourced by construction, while the score figures above are measured on the fetch chain.
- [ ] **The measured separation, with its basis named (the pre-content-floor population, 8,868):** of the 8,868 rankable multi-sense words the top score is unique for **1,886** (21.3%) and tied for **6,982** (78.7%); margins `{0: 7,818, 10: 1,050}`; top scores `{0: 1,603, 10: 7,265}`; **`example_match` over picks `{exact: 6,683, inflected: 638, null: 1,547}`**, of which **7,321** match the headword, **7,265** score 10, and **56** match yet score 0 because the clean/4–18 test fails (55 outside the window, 1 unclean); the 1,547 unmatched split **1,390 with no example** and **157 with an example without the headword**. Of the 6,982 ties, **1,432** carry a top score of 0 and **1,255** of those picks have no example at all, so the pick on 78.7% of the words is the part-of-speech alphabet. The measurement reads the fetch chain, not the dump alone, and the proof says so — the retired 6,740/5,137 figure was dump-only and could not be reproduced from a fetched document (pass-2 R-06). The R-31 basis figure 7,320 and the 55 it implied came from suppressing the match on the one unclean example; this rule records it and the count is 56.
- [ ] **`example_match` survives a failed window, pinned by a case:** an example that contains the headword but is 3 tokens scores **0** with `example_match: "exact"` and `example_tokens: 3`; one that contains it and is 19 tokens scores **0** with `example_match: "exact"` and `example_tokens: 19`; one with a leading space scores **0** with the match still recorded and `example_tokens` set; one with no headword scores 0 with `example_match: null`. All four are pasted.
- [ ] **The measured inflection effect:** 2,711 eligible senses gain the 10 only through a regular inflection, and the rule makes 105 words strict that the exact-token rule would tie; match kinds over eligible candidates are **15,749** `exact` and **2,818** `inflected`, the three above R-32's 15,746 being exactly the unclean examples item 11 (P2-08) requires the match to be recorded on; a fixed table of (pos, headword, form) pairs, including the rejections (`planet` for a noun `plant`, `career` for a verb `care`, `potter` for a noun `pot`), is pasted with the test that pins it.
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
  order-dependent pick while US2 permitted a tie to flip. Item 13 and the negative space now state the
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
- **pass-2 R-08 — the example term decides picks and rejected inflected forms.** Item 11 accepts a regular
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
  "another word for" 3, "a shortening" 2, "a form of" 1) — pass 2 re-counted this narrow list at 24 and the
  wider family at **75**, which R-32 records in its place; the irregular forms of *be* that say "A form of the
  verb be…" are matched by item 5's third pattern and the rest of that class is not; a headword containing
  whitespace or a non-letter matches no token, so 218 multi-sense words record `example_match: null` and
  score their example 0. These are measured, named in the mission's carry-forwards, and not filtered.

**What changed in the seed.** The frontmatter `intent` and `verified`; `## 1. The Confidence Mandate`;
`## Mini-requirements` 5–10 (new validity, refusal, one-term score, the inflection table, the shape and the
tie-break), 14 stays fourteen; the task list; the negative space; the proof contract; this section and
`## Source material`. The slice id, its `depends_on` (`[]`), its touches and its oracle are unchanged. No
code exists yet, so no build was re-run and no finished slice was edited.

## Replan (R-32, 2026-12-31)

A short third pass read the R-31 contract and returned eight findings — **P1 × 3, P2 × 5**, verdict **HOLD**
with five required edits (`spec/active/RedTeam_Report.md`, "Pass 2 — option A (R-31)"). This replan applies
them; it does not reopen the owner's **A**.

- **P2-01 — the absolute claim.** "Never selecting a non-definition" and "0 non-definitions" are gone. What
  the filter guarantees is stated as the three classes, and **75** picks (**19** the only eligible candidate)
  are recorded as a redirection residual rather than claimed away.
- **P2-02 — the content gate.** **Not decided here.** Three untagged k-2 picks (`johnson`, a unique top;
  `balls`; `bob`) are recorded in `## OPEN — owner decision: the content gate (P2-02)`, whose only content
  is the placeholder and the three options the owner is choosing between.
- **P2-03, P2-05 — `name` precision and the refusal's diagnosis.** The message's tail is now a scope
  statement (`this entry is out of scope for a base-form common-word list`) and the reasons name the class;
  the refused population is split **366** all-`name` / **2,633** inflected / **10** base-form, and the
  **1,994** single-sense `name` words are named as outside the 25.3% denominator.
- **P2-04 — reason precedence.** One validity reason per candidate, `proper_noun` > `form_of` > `stub`; the
  **21** dual-class senses (`bibles`, `koreans`, `macao`, …) take `proper_noun`, the message's count order
  stays a display order, and a test pins `bibles` at `reasons: ["proper_noun"]`.
- **P2-06 — the pick is a proposal.** Item 13 states the **6,982 / 8,868** tie population, the **1,432**
  score-0 ties, the **1,255** with no example, and requires the flag to reach the deck step: the rank
  document today, v0.5.0's skills chain as the mission's carry-forward.
- **P2-07 — the match cannot tell.** Recorded as a measured limit: `example_match` names that a token
  matched, not which token and not in which use; the factory *plant* candidate's 10 on a verb-use sentence is
  named in the proof instead of being listed as a clean 10.
- **P2-08 — `example_match` versus the window.** Pinned: the token comparison is recorded whenever an example
  is present, whatever the window or the cleanliness; the counts are re-derived to **7,321 / 7,265 / 56 /
  1,547**, and "usable example" and "need not draft one" are gone.

**What changed in the seed.** Frontmatter `verified` and `intent`; a new `## OPEN — owner decision` section;
§1; items 5–11; the task list; two negative-space items; four proof items; this section; `## Source
material`. Slice 03 only — its id, `depends_on` (`[]`), touches and oracle are unchanged; slices 01, 02 and
04, the product code, the schema and the ledger are untouched.

## Replan (R-33, 2026-12-31)

The owner answered the one open question: **block the flagged senses for the school bands and keep the
seal** (row `qitem-20261231194218-c10460d684d8fa80`, relayed by the lead with the rule in words:
the project's own content list in-repo, the band scope, the recorded override, the three measured cases and
one PROPOSED lore node). This replan executes that answer. It does not reopen R-31's **A** and it changes
nothing in slices 01, 02 or 04.

- **The placeholder is gone.** `## OPEN — owner decision: the content gate (P2-02)` is replaced by
  `## The content gate — the owner's answer (P2-02)`, which carries the decided rule, and the slice now
  implements it. The answer was read by its words, not by the slice's own A/B/C: the placeholder's option A
  was "extend the validity rule" and the owner's answer is a content list, which is none of the three
  options as written.
- **The list ships.** `plugins/vocabcard/skills/vocab-core/data/content_flags.txt` — `vocabcard.content-flags/v1`,
  63 single-token entries in two categories, SPDX MIT header lines, covered by REUSE.toml's `plugins/**`
  block. Project-authored, no third-party list or licence consulted, loaded on every run, sha256 recorded
  in every document.
- **The rule is band-scoped and has no fallback.** A whole-token casefolded match on the first gloss makes
  a candidate ineligible for `k-2`…`9-12` and leaves `college`, `gre` and `custom` untouched; the exclusion
  is recorded as `content:<category>` beside the validity and tag reasons, and the top-level `content`
  object records the list, its digest, every match and the override. When the rule removes the last
  eligible candidate the word is refused — 37 multi-sense words at the school bands — because a fallback
  would reopen exactly what the owner asked to close.
- **The override is recorded.** `--allow-flagged <candidate_index>` (repeatable) allows one flagged
  candidate through, announces it on stderr, and records it in `content.override`; it changes nothing else
  and exits 2 when it cannot apply.
- **The three measured picks are the acceptance.** Real `johnson` (the `tie: false` unique top) is refused
  at `k-2` and ranks at `college`; `balls` and `bob` lose their flagged candidate and rank another; and
  `johnson --allow-flagged 2` selects the flagged candidate with the override recorded.
- **The limit is stated where the gate is described.** The list is a floor, not a content clearance,
  detection is imperfect in both directions, and the approval seal stays on every card as the human
  review. Its terms live in the data file, the tests and the rank document's record, never in a
  public-facing document.
- **Measured this replan** (read-only, `.cache/index.sqlite`, `/tmp/vc_r33/measure.py`): the validity
  classifier reproduces the published partition exactly — 32,256 / 3,139 / 122 / 37,687 = 73,204, with
  3,009 validity refusals of 11,877 multi-sense words; the content list flags **482 of 73,204** senses
  (454 `sexual`, 32 `sexual-violence`) and **413 of 53,891** words; **37** multi-sense words are refused at
  the school bands on top of the 3,009, leaving **8,831** rankable there, and **162** rankable words lose at
  least one candidate to a flag and still rank.

**What changed in the seed.** Frontmatter `intent`, `verified` and `hacf_touches` (the data file is new);
`## Intent`; `## 1. The Confidence Mandate`; the placeholder section replaced by the decided rule; new
`## Mini-requirements` 6, 7 and 8 with the old 6–15 renumbered to 9–18; the task list; three negative-space
items; five proof items; this section; `## Source material`. Slice 03 only — its id, `depends_on` (`[]`) and
oracle are unchanged; slices 01, 02 and 04, the product code, the schema and the ledger are untouched.

## Replan (R-34, 2026-12-31)

**A prose correction after a verified build.** The audit of OPR.0.3.0.3 passed the build (close-out
`aa03405`, proof `proof/03-qa.md`, verdict PASS) and found that three population counts in this
slice's own prose do not reproduce, while the code that produces them follows items 5 and 11
exactly. It routed those three here rather than failing the build for them. This replan changes
those three counts and the sentences that carry them. It changes no mini-requirement, no code, no
test, no touch and no oracle, and it reopens no owner decision.

- **F1 — the refusal split.** R-32's item 9 sentence said **2,633 inflected headwords** and **10
  base-form words refused for a gloss the filter does not recognise**, naming `are`, `did`, `drew`,
  `got`, `had`, `lent`, `shrunk`, `swung`, `were` and `schmoe`. Measured by candidate class over the
  3,009 refused multi-sense words the split is **366 all-`name` / 2,553 all-`form_of` / 90 mixed**,
  and every one of the ten named words is recognised by item 5: seven are all-`form_of` (their
  glosses open "A form of the verb be…", which item 5's third pattern is prefix-anchored to match)
  and three carry a `proper_noun` candidate beside a `form_of` one. Item 9 now states the split by
  class and drops the two labels the tree cannot reproduce.
- **F2 — the wider-redirection residual.** R-32 recorded **75** picks (**19** sole-eligible) from
  pass 2's family. The pass-2 rule was never written into the tree: the audit measured 57/10 under
  the builder's pattern, 80/20 and 81/20 under two faithful readings of the P2-01 phrase list, and
  75/19 under none. Rather than keep a number nobody can reproduce, §1 now states **57 picks, 10
  sole-eligible** *and* the pattern that produces it — one case-insensitive search over each pick's
  normalised first gloss, written into the contract above so a later reader can re-derive it. The
  named limit is unchanged; only its count and its rule are now recorded.
- **F3 — `example_match` over eligible candidates.** R-32's proof item 14 said **15,746** `exact`;
  the shipped rule records **15,749**, the three being exactly the unclean examples item 11 (P2-08)
  requires the match to survive. `inflected` (2,818) was already right. Item 14 now states 15,749
  and says why the three exist.

**Measured this replan** (read-only, `.cache/index.sqlite`, the builder's own
`~/.hacf/vocabcard-hacf/data/proof/OPR.0.3.0.3/measure.py`, re-run at `feature/v0.3.0`): `validity
refusals 3009 by class {'inflected': 2553, 'all_name': 366, 'base_form': 90}`;
`redirection picks outside the form-of family 57, of them the only eligible candidate 10`;
`match kinds over eligible candidates {None: 5110, 'exact': 15749, 'inflected': 2818}`; and the ten
named words classified with the shipped `validity_reason` — seven `form_of`, three
`proper_noun` + `form_of`. Every other figure in §1, item 9, item 11 and the proof contract
reproduces from the same run, which is what makes these three a prose defect rather than a
measurement drift.

**What changed in the seed.** `## 1. The Confidence Mandate` (the residual sentence and the recorded
pattern); `## Mini-requirements` item 9 (the refusal split by class); one `## 4. The Negative Space`
count; `## Proof contract` items 6 and 14 (counts only; both stay unticked until a builder re-runs
them against this prose); this section; `## Source material`; `## Status`. Slice 03 only — its id,
`depends_on` (`[]`), `hacf_touches`, `hacf_oracle` and its audited build are unchanged, and slices
01, 02 and 04, the mission's v0.4.0 work and the ledger are untouched.

## Source material

- `missions/release-0.3.0/slices/03-sense-ranker/proof/03-qa.md` (the audit's PASS, F1–F3); close-out commit `aa03405`; the lead's replan row `qitem-20270101000104-797ed118`
- `missions/release-0.3.0/SPEC.md` §1.1, §5.3, §5.4, §5.8, §5.12 (R-34; R-33; R-32; R-31; R-29 superseded), §6
- `~/.hacf/vocabcard-hacf/data/proof/OPR.0.3.0.3/measure.py` (the builder's population measurement, whose `REDIRECTION` pattern R-34 writes into §1); re-run read-only by this replan
- Owner answer row `qitem-20261231194218-c10460d684d8fa80` (`content gate: block the flagged senses for the school bands, keep the seal`); lead's replan instruction `qitem-20261231234052-c8881566`
- Owner answer row `qitem-human-answer-910c6d3ffb9bcd1c60b8` (`ranker-verdict: "a"`); question row `qitem-20261231181104-fb7c98a3a65daacf`
- `spec/active/RedTeam_Report.md` (second pass) §R-01, §R-03, §R-05, §R-06, §R-08 and "Positive verifications"
- `spec/active/RedTeam_Report.md` "Pass 2 — option A (R-31)" P2-01…P2-08 and its "Positive verifications"
- `plugins/vocabcard/skills/vocab-core/data/content_flags.txt` (this replan's product data; 63 entries, sha256 `43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323` at replan time)
- `plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py` (document shape, `build_candidate`, the `ORDER BY`, `select_example`'s shared `used` set)
- `plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py:348-367` (`tokenize`), `:424-440` (`json_array`, `glosses_are_usable`)
- `.cache/index.sqlite` (staged, CC-BY-SA-4.0 by provenance); read-only measurements of 2026-12-31 in `/tmp/vc_measure2/` (R-31), `/tmp/vc_p2/`, `/tmp/vc_resolve_r32/` (pass-2 and the R-32 replan) and `/tmp/vc_r33/` (this replan)

## Intent visual

N/A — non-visual slice.

## Status

- compiled
- build note: the content gate is implemented (R-33); its list is a floor, not a content clearance, and the approval seal is unchanged
- replan R-34 (2026-12-31): the audit's PASS routed three prose counts here; they now carry the measured values (2,553 / 90, 57 / 10 with its pattern, 15,749 / 2,818) and no contract, code, test, touch or oracle changed

## Dependencies

- none
