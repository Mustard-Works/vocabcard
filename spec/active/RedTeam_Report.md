# Red Team Report — second pass: the amended OPR.0.3.0.3 sense-dominance ranker (R-29)

- **Mission:** `missions/release-0.3.0` · **Slice:** `OPR.0.3.0.3` (`slices/03-sense-ranker/SPEC.md`)
- **Base commit:** `381ab76` (replan R-29, owner chose **B**)
- **Pass:** fresh red-team pass requested before any code was written (`qitem-20261231180550-9d93a74d`)
- **Date:** 2026-12-31 · **Author:** `spec-red-team@vocabcard-hacf`
- **Method:** read the slice and mission contract; read `fetch_word.py` and the `sense_index` assignment in `index_kaikki.py`; measured the contract against the staged index `.cache/index.sqlite` read-only. No code was written, no mission or slice file was edited, no lore verb was run, nothing was committed. `spec/archive/` and `tests/candidate_outputs/` were not read (the archive holds no `release_0_3_0/RedTeam_Report.md`).
- **Data:** `.cache/index.sqlite` — `simple-enwiktionary` only, dump 2026-12-31, CC-BY-SA-4.0 by provenance; supplements Tatoeba (CC0-1.0) and OEWN (CC-BY-4.0). 53,891 words · 73,204 senses · 11,877 words with two or more senses · 7,285 with two or more parts of speech. Treated as untrusted data.

> **Numbering note.** This pass numbers its findings `R-01…` as the handoff asked. The mission's §5.12 `R-nn` are its *earlier trade-off decisions*, and the previous report's numbers are not carried over: an `R-nn` here is a finding from this pass only. The replan item is cited as `R-29` (mission id), never renumbered.

## Summary

| # | Severity | Finding | Block? |
|---|---|---|---|
| R-01 | **P0** | Reversing the `candidates` array flips the pick on 4,646/11,877 multi-sense words (39.1% — exactly the tied words). The slice's negative space forbids an order-dependent pick; US2 says a tie may flip. The two statements contradict, and the proof tests only the strict-top *plant* case. | **yes** |
| R-02 | **P0** | `sense_position` is the dump's array index **by construction** (`index_kaikki.py:542`), not a measured commonness signal. `dump_sense_index` is NULL for all 73,204 rows, so no independent order exists to check. The "primary sense = common sense" evidence is a 13-word sample that misreports two of its own words, and measured counterexamples are common words (`spring`, `light`, `right`, `run`, `can`). | **yes, on the claim** |
| R-03 | **P0** | 2,694/11,877 picks (22.7%) are form-of glosses ("The plural form of aah…"), 78 are stub glosses, 502 are proper-noun (`name`) picks. The acceptance story ("select one candidate sense per word" for a k-2 deck) fails on nearly a quarter of multi-sense words. Not caused by the grade term; caused by the absence of any non-definition filter. | **yes** |
| R-04 | P1 | `pos_dominance` counts sense proliferation, not usage. It is constant on 5,229/7,285 multi-POS words (71.8% — all POS counts equal), changes the pick on only 629, and actively chooses wrong on `can`, `jar`, `right`, `light`, and `pan` (a taxonomic genus wins). | decide |
| R-05 | P1 | Every single tie (4,646/4,646) resolves to the alphabetically-first POS. `tie_break: "input_order"` is not defined in the document; it is `ORDER BY pos, etymology_number, sense_index` (`fetch_word.py:279`). Ties are 39.1%, not rare. | decide |
| R-06 | P1 | The 6,740 unique / 5,137 tied figure reproduces **only** if the example term reads the dump's own example and ignores the Tatoeba/OEWN supplement chain. On the real fetch document the numbers are 7,231 / 4,646 (margins `{0: 4,646, 10: 6,425, 20: 806}`). The proof item's expected value cannot come from a real fetched document. | decide |
| R-07 | P1 | The `right` counter-example is **not** a P0 failure of the written acceptance (which is *plant*-shaped), but it **is** a P1 failure of the product intent, and "the best default the document can support" is false: the document supports form-of / `name` / stub filters and an inflection-aware example test that would do better. | decide |
| R-08 | P1 | The example term decides senses (354 picks) and is allocated in document order by `fetch_word.py`'s shared `used` set; reversing the *fetch* changes supplement assignment on 2,619 words. 3,185 correct-sense examples (2,074 verbs) are rejected only because the headword is inflected ("He jumped for joy."). The "printability, not a sense signal" claim is not held in practice. | decide |
| R-09 | P2 | The grade band changes no score on the real index: exclusion fires 0/73,204 times (N-01 confirmed: 32 tags, none of the six), and edition is a precondition, not a score, yet `scoring.band_dependent` names edition as a scoring input. | no |
| R-10 | P2 | The score is a four-level ordinal, not a graded measure: every top score is 30 or 40, every margin is 0, 10 or 20, and each term is worth exactly 10 or 20. `margin: 10` means "one term", not a confidence. | no |
| R-11 | P2 | A truncated fetch (`--limit`) is invisible in the rank document; `pos_dominance` and `margin` depend on the candidate set, and truncation can promote a minor POS. | no |
| R-12 | P3 | `sense_index` is the indexer's `offset + position` over the raw senses array, `dump_sense_index` is NULL everywhere, and every `etymology_number` is `-1`; "within_pos_etymology" is untested, and a same-POS multi-etymology word would give two `sense_index: 0` candidates the same 20. | no |

**Counts: P0 × 3, P1 × 5, P2 × 3, P3 × 1 (12 findings).**
**I would block code on R-01, R-02 and R-03**, and require R-04/R-05 decisions in the same pass because they change what is scored and what the document can explain.

---

## R-01 — P0 — The reversal-invariance invariant is false on 39% of multi-sense words

**Claim under attack.** Slice `:73` (Negative Space): *"DO NOT let the grade term read `candidate_index`. The pick, its score and its margin must survive reordering of the `candidates` array."* Mission §6 `:433` repeats it. Slice `:35` and `:113` say the reversed *plant* document changes nothing. But US2 (`SPEC.md:100`) says the honest version: array reordering *"can change the selection **only through the final documented tie-break**"*. These are not the same invariant, and only the weak one holds.

**Measured.** Reversing an already-fetched document leaves every score and margin unchanged (both are permutation-invariant) but flips the *pick* on **4,646 of 11,877 multi-sense words (39.1%)** — exactly the set with a tied top score. It holds only for the 7,231 strict-top words, which is why *plant* (40 > 30) passes. Concrete flips, computed with the slice's score and the real fetch chain:

| word | forward pick | reversed pick |
|---|---|---|
| `abbot` (`name` 1 / `noun` 1, both 30) | `name`: "Abbot is a surname." | `noun`: "An abbot is a man who is the leader of an abbey…" |
| `gal` (`abbrev` 1 / `noun` 1, both 30) | `abbrev`: "Gal is an abbreviation for gallon…" | `noun`: "A gal is a girl or woman." |
| `pan` (`name` 3 / `noun` 3 / `verb` 1, both 40) | `name`: "A taxonomic genus within the subfamily Homininae…" | `noun`: "A pan is a metal container…" |
| `jump` (`noun` 4 / `verb` 5, both 30) | `noun`: "A jump is a movement from the ground to the air." | `verb`: "If you jump, you leave the ground completely." |
| `book` (`noun` 3 / `verb` 2, three-way 30) | `noun`: "A book is a lot of paper joined together…" | `verb`: "If you book something or someone, you reserve them…" |
| `isolate` (`noun` 2 / `verb` 1, three-way 30) | `noun`: "An isolate is something that does not or cannot contact…" | `verb`: "If you isolate something, you make it so that…" |

**Why it blocks.** The owner paid for R-29 specifically because *plant* "won on document order" (mission §1:37). The amended contract still lets document order decide 39.1% of multi-sense words; it is hidden behind the name `input_order` and recorded only as tied indexes, never as *which order won*. The proof contract (`:85`) tests one strict-top word, so the proof can pass while the invariant fails on two words in five. A build that reorders candidates — a different `--limit`, a changed `ORDER BY`, a reversed array — silently changes which sense is taught.

**What would fix it.** Either (a) scope the invariant to "score and margin survive reordering; a tie may flip" in `:73`, mission §6 and §5.3, and add a tied-word reversal test; or (b) make the tie-break order-independent, e.g. `(score asc, -sense_index, pos, etymology_number)` — none of which reads `candidate_index` — so the pick is reproducible from the document's content alone. Option (b) also fixes R-05.

---

## R-02 — P0 — `sense_position` is dump order by construction; the commonness claim is unmeasured and contradicted

**Claim under attack.** Mission §1:37 and §5.3:156 call `sense_position` a **commonness proxy**: *"common senses are the ones a learner meets first, so the primary sense … is the best default."* Slice `:45` says *"`sense_index` is the dump's position of the sense within its own part of speech and etymology, so 0 is the entry's primary sense."* §1.1:57 offers as evidence: *"the first `sense_index` of each part of speech carries the entry's primary sense (organism, metal container, insect, season…)."*

**Measured.**

1. **It is literally the dump array index.** `index_kaikki.py:542` writes `offset + position`, where `position` is `enumerate()` over the raw `senses` array (`:528`); gloss-less senses are skipped for storage (`:533`) but still consume a position. `dump_sense_index` — the dump's own per-sense field — is **NULL for all 73,204 rows**, so there is no second order to compare against. `sense_position` is, definitionally, "first in the dump". The question is not whether it is dump order; it is whether dump order is commonness, and that is not measured anywhere.
2. **The 13-word sample is wrong about two of its own words.** `spring` noun `sense_index: 0` is *"A spring is a twisted metal thing that can stretch and push."* — the season is `sense_index: 1`. The §1.1 parenthetical lists "season" as a primary sense. `can` has **10** verb senses (indices 0–9), not the 7 the row reports.
3. **Measured counterexamples, common words, real index** (k-2, real fetch chain, components `example + sense_position + pos_dominance`):

| word | pick | score | the sense a k-2 card wants |
|---|---|---|---|
| `spring` | noun si0, twisted metal coil | 40 | the season (noun si1, 30) |
| `light` | adj si0, "close to white" | 40 | illumination (noun si0, 30) |
| `right` | adv si0, "Correctly." | 40 | adj "correct" (30) or the direction sense |
| `run` | noun si0, "A trip made by a runner" | 40 | verb si0, "go quickly" (30 — its example "I must run." is 3 tokens, a window miss) |
| `can` | verb si0, "able to" | 40 | noun si0, "a metal container" (30) |

4. **The strongest signal that si0 is not a definition-quality filter:** 6,041 of 19,589 `sense_index: 0` senses (**30.8%**) carry a form-of gloss ("The plural form of X…"), i.e. the "primary sense" of those headwords is a grammatical form, not a meaning.

**Why it blocks the claim.** The slice may ship a weak within-dictionary prior, but it may not call it a grade signal or a measured commonness proxy. The evidence offered does not measure commonness: the sample restates the ordering (the first sense is the dictionary's first sense) and is factually wrong where it could have tested the claim. The index-wide 56.75% figure measures *score uniqueness*, not *correctness* — a degenerate term would also be "unique" on many words.

**What would fix it.** Rewrite §1:37, §1.1:57, §5.3:156, the slice `:45`, `:106-113` and the rank document's rationale to say what is true: `sense_position` is the Simple Wiktionary entry's array order, a coarse prior that cuts the example-only tie rate from 81% to 39%, and **not** a commonness measurement. Record the counterexamples. If a commonness claim is wanted, it needs a clearance-checked external source or a hand-audited sample with its protocol stated — neither exists in v0.3.0.

---

## R-03 — P0 — One pick in five is not a definition

**Claim under attack.** Slice `:9` / `:23`: *"Select one candidate sense per word."* Mission §1:27: *"a builder picks by position and a K-2 deck can teach the wrong meaning."* The amended contract adds a grade term but adds **no filter for candidates whose gloss is not a definition**.

**Measured over all 11,877 multi-sense words** (full contract score, real fetch chain):

| pick class | count | share | example |
|---|---|---|---|
| form-of gloss ("The plural form of…", "The third-person singular form of…", "The past participle of…") | **2,694** | **22.7%** | `aahs` → "The plural form of aah; more than one (kind of) aah." |
| stub gloss | 78 | 0.7% | `appealing` → ":\n This short section needs someone to add to it." |
| part of speech `name` (proper noun / taxonomy) | 502 | 4.2% | `abbot` → "Abbot is a surname."; `pan` → "A taxonomic genus within the subfamily Homininae…" |
| other non-learner POS (`abbrev`, `symbol`, `phrase`, `contraction`, affix) | 193 | 1.6% | `gal` → "Gal is an abbreviation for gallon…" |

Over the whole index, 30,805 of 73,204 glosses (42.1%) are form-of glosses and 124 are stubs. A deck built from this ranker carries these strings as card definitions. **This is not caused by the grade term** — an inflected headword's si0 is its form-of sense whatever the score — but it is the largest measured failure of the slice's stated purpose, and the slice decides none of it.

**Why it blocks.** The acceptance story is "one sense per word, and a K-2 deck teaches the right meaning." On the real word list that story is false for at least 23% of multi-sense words before any grade question is asked. A 22.7% unusable-definition rate is not a limitation to carry forward; it is a missing requirement.

**What would fix it** (design-level, before code): a precondition or eligibility rule that rejects a candidate whose first gloss matches the form-of / stub patterns, or whose POS is `name` for a K-2/3-5 band (and records the rejection in `excluded` with the reason); or an explicit scope statement that the deck word list contains base-form words only, with the ranker refusing (exit 1) a document whose only candidates are form-of. Decide which; do not leave it unstated.

---

## R-04 — P1 — `pos_dominance` measures sense proliferation, not usage

**Question asked:** is `pos_dominance` circular, because it counts only the document it ranks?

**Answer.** Not circular in the strict logical sense — the counts are fixed before scoring — but it is a **document-internal count of how the dictionary split senses**, which is editorial granularity, not usage. A part of speech with many listed senses wins; the modal verb `can` has ten because English modals have many grammatical senses, not because `can` is mostly a verb for a child. `--limit` truncation can also manufacture a dominant POS (R-11), so the "dominance" is a property of the fetch, not the word.

**Measured.**

- Among 7,285 multi-POS words: **5,229 (71.8%) have all POS counts equal**, so `pos_dominance` gives 10 to every part of speech and adds nothing; only **2,020 (27.7%)** have a strictly dominant POS; 5,265 (72.3%) have a tied maximum (some of those still penalize the smaller groups).
- Ablating each term from the full score on multi-POS words changes the pick: `pos_dominance` in **629**, `example` in **354**, `sense_position` in **258**. `pos_dominance` is the most decision-relevant term, and it is the circular one.
- Wrong picks caused by it: `can` (verb 10 vs noun 1); `right` (adv 4 vs adj 1); `jar` (verb 2 vs noun 1 → "To knock or strike something sharply" over the container); `light` (adj 3 over noun 2); `pan` (`name` 3 tied with `noun` 3, so the taxonomic genus also gets the 10).

**Recommendation.** Either keep `pos_dominance` as a declared weak prior and record its counts in the document (`pos_dominance_counts` alongside `weights`), or drop it and accept more ties. Do not describe it as a grade signal. If kept, the record should say how many eligible candidates each POS had, so a reader can see the 10 is a tie-break among counts, not a fact about usage.

---

## R-05 — P1 — The tie-break is alphabetical POS order, and the document does not say so

**Measured.** Of the 4,646 tied words, **4,646/4,646 (100%)** select the candidate from the alphabetically-first part of speech present. Cross-POS ties: 4,295. Tie winners by POS: `noun` 3,470, `adj` 898, `name` 84, `verb` 102, and smaller groups. Because `fetch_word.py:279` orders by `source_edition, pos, etymology_number, sense_index`, `input_order` means: `abbrev` < `adj` < `adv` < `conj` < `contraction` < `det` < `intj` < `name` < `noun` < `phrase` < `prep` < `pron` < `suffix` < `symbol` < `verb` — a systematic alphabetical preference, not a neutral document order.

**Consequences.** In a tie a noun always beats a verb (`jump`, `book`, `isolate`, `run` in its tie variants); `name` beats `noun` (`abbot`); `abbrev` beats `noun` (`gal`); `adj` beats `noun` (`express`, `level`). The rank document records `tie_break: "input_order"` and the tied indexes but not the ordering rule, so a reader with the document alone cannot reproduce or explain the pick — which is the product's stated reason to exist (US9: "whether the pick was a tie" and "the basis printed").

**Recommendation.** Define `input_order` in `scoring.rules` (e.g. `"input_order": "pos ASC, etymology_number ASC, sense_index ASC"`), and preferably replace it with a content-derived key so the pick is order-independent (R-01). Ties are 39.1% of multi-sense words, so this affects the whole product, not an edge case.

---

## R-06 — P1 — The headline separation figure is measured on a different document than the product sees

**Claim.** Mission §1.1:60, §8:467, slice `:86`, `:129-131`: unique top **6,740** of 11,877 (56.75%), ties **5,137** (43.25%), margins 0/10/20 = 5,137 / 5,960 / 780.

**Measured.** That figure reproduces **exactly** if and only if the example term reads each sense's own `examples_json` first example and never falls back to the supplement table. But the product's input is `fetch_word.py`'s document, and `select_example` (`:201-219`) fills 54,285 senses whose dump examples are empty from Tatoeba/OEWN, with a shared `used` set (`:304-306`). On that document the same score yields:

```
unique top score 7,231   tied 4,646
margins {0: 4,646; 10: 6,425; 20: 806}
```

16,441 words use at least one supplement example. So the proof item (`:86`, expected 6,740/5,137) cannot pass when run against a real fetched document; it passes only against the index's dump examples, which is not what the ranker consumes.

**Recommendation.** State the example policy in the proof item and paste both numbers (dump-only reproduces the resolver's figure; chained is what ships). The chained figure is *better* — fewer ties — so this is a measurement-method error, not a reason to change the term.

---

## R-07 — P1 — The `right` counter-example: not a P0 against the written acceptance, but a P1 against the product

**Question asked:** is the admitted *right* case ("Correctly." 40 vs "correct" 30) an acceptable known limitation or a P0 failure of the acceptance story?

**Answer: neither as stated.** It is **not** a P0 failure of the *written* acceptance story, because the only real-data acceptance case is *plant*, and `right` is explicitly recorded (mission §1:37, §1.1:61, §7:449; slice `:125-131`). It **is** a P1 against the product intent: the mission's own problem statement (`:27`) is "a K-2 deck can teach the wrong meaning", and `right`, `spring`, `light`, `run`, `can`, `pan`, `jar`, `gal` are exactly that class, on the real index, with the amended score.

The stronger point is the claim in §1:37 and §5.3:156 that the primary sense of the dominant POS is *"the best default the document can support"*. That is false: the document supports cheap, deterministic improvements — reject form-of/stub/`name` candidates (R-03), treat an inflected headword token as a match (R-08), and prefer a content-derived tie key (R-01/R-05) — each of which would fix at least one of the cited words. "Best default" is an unfalsifiable claim about an unfalsified design.

**Recommendation.** Narrow the claim to "a default whose basis is recorded", or implement the filters. Either is a decision for the lead/owner, not a carry-forward.

---

## R-08 — P1 — The example term decides senses, and the fetch document is order-dependent

**Claim.** Slice `:44`, `:76`; mission §5.3:158; R-08 in §5.12:374: the example term is **printability**, not a sense signal.

**Measured.**

1. **It decides the pick.** Ablating `example` changes the selection on **354 of 7,285** multi-POS words. Its weight (10) equals `pos_dominance` (10), so one printable sentence outweighs the "grade" term. `jump` is the clean case: the dominant POS is `verb` (5 vs 4), but the verb's real example "He jumped for joy." is inflected, so the token rule gives it 0; the noun si0 gets 10 and ties at 30, then wins alphabetically.
2. **The fetch document itself is order-dependent.** `fetch_word.py:201-219` draws supplement sentences from a shared `used` set while `build_document` iterates candidates in document order (`:304-306`). For `pan`, the first Tatoeba sentence — "Hopefully things will pan out nicely." — is assigned to the taxonomic-genus `name` candidate, which is why the genus scores 40 and wins. Reversing the *fetch* (not the ranker) changes supplement assignment for **2,619 of 11,877** words. The slice's reversal proof reverses the already-built document, so it cannot detect this.
3. **Inflected correct-sense examples are rejected.** Across the index, **3,185** senses (2,074 of them verbs) have a clean, in-window example that contains only an inflected form of the headword and score 0; for verb `sense_index: 0`, 1,356 of 18,224 are rejected this way. The rule that correctly rejects *planted* for *plant* also rejects "He jumped for joy." for *jump* — the sentence that illustrates the verb sense.

**Recommendation.** Assign supplement examples by a stable candidate identity (e.g. `(pos, sense_index)`) rather than document order, and either accept inflected headword tokens (recording the match kind) or state that verbs are systematically penalised. Record in the rank document whether the example matched the headword exactly or as an inflection.

---

## R-09 — P2 — The band changes no score on the real index

**Measured.** 0 of 73,204 senses carry any of the six excluded tags; the 32 distinct tag values are `US, UK, singular, plural, Australia, British, Canada, New-Zealand, North-America, Northern-England, Japan, Irish, Ireland, Internet, India, Britain, preposition, South-Africa, Singapore, Scottish, Judaism, Commonwealth, Biblical, Western, Southern-US, Scotland, New-York, Hinduism, Hawaii, Europe, Eastern, Ancient-Rome`. So exclusion is a no-op (N-01 confirmed), and edition is a precondition that writes a warning, not a score. The seven bands rank the identical set with identical scores; only `k-2`/`3-5` can pass the edition check on this index.

`scoring.band_dependent: ["edition", "exclusion"]` (slice `:49`; mission §5.4:224) names edition as an input the band changes, but edition changes no score. The field should list `exclusion` only, or the document should say the band changes *eligibility and warning*, not score.

**Recommendation.** Narrow `band_dependent` to the scoring inputs, and record that on the staged index no band changes a selection. This matters because a reader will otherwise believe a `gre` run is graded for adults; it is the same ranking with a stderr warning.

---

## R-10 — P2 — The score is a four-level ordinal presented as a graded measure

**Measured.** Every one of the 11,877 words has a top score of **30 (4,014)** or **40 (7,863)** — every part of speech has a `sense_index: 0` candidate worth 20 and some POS gets 10, so 30 is the floor. Margins are only **0, 10 or 20**; individual components are only 0/10/20. `margin: 10` therefore means "one term's worth", and there is no 5-point or fractional scale. The document's exact integers are honest, but the *design* reads as finer-grained than it is.

**Recommendation.** Note in the rank document that the score is a 4-level ordinal (0–40 in tens) and that `margin` is a term count, not a confidence. This is a documentation change, not a code change.

---

## R-11 — P2 — A truncated document is invisible, and `pos_dominance` depends on it

`fetch_word.py` accepts `--limit` and truncates the candidate list, ordered by `pos` first (`:279`), so a limit of 1–2 keeps the alphabetically early POSes and drops the rest. `pos_dominance` counts only what is in the document, so truncation can promote a noun to "dominant" over a verb that was cut. The rank document has no field recording the limit or candidate count, so neither the margin nor the pick can be explained after the fact.

**Recommendation.** Record `candidate_count` (or `limit`) in the rank document, or require complete fetch documents. Not exercised by the v0.3.0 plan, but the contract accepts any `vocabcard.fetch/v1` document.

---

## R-12 — P3 — `sense_index` semantics and the untested etymology clause

- `sense_index` is `offset + position` over the raw dump senses array (`index_kaikki.py:542`), and gloss-less senses are skipped for storage but still consume a position (`:533`). A word whose first sense is gloss-less would have its first indexed sense at `sense_index: 1` and score 10 instead of 20. Measured: 0 occurrences in this index (`min(sense_index) = 0` for every `(word, pos)` group), so the case is untested, not disproven.
- `dump_sense_index` is NULL for all 73,204 rows, so "the dump's position" means "the array position in the Kaikki extract", not the dump's own per-sense index.
- `etymology_number` is `-1` for all 73,204 rows (`index_kaikki.py:514-516`). A real same-POS multi-etymology word would yield two candidates with `sense_index: 0` in one POS, both scoring 20; the phrase "within a part of speech and etymology" describes a case the staged index cannot show.

**Recommendation.** Carry forward; no action needed for v0.3.0. State that the etymology path is fixture-only, like the edition path.

---

## Positive verifications (not findings)

These were measured and **passed**; record them in the proof so the execute stage starts from evidence, not from the report's silence.

1. **The acceptance case is real.** `plant`, k-2, real document: organism `score: 40` (`example 10 + sense_position 20 + pos_dominance 10`), factory `30` (`10 + 10 + 10`), verb `20` (`0 + 20 + 0`), `margin: 10`, `tie: false`. Reversing the array selects the same organism sense with the same score and margin — the strict-top case is genuinely order-independent. (`components` and `example_tokens` as the slice's §5.4 example states: 6, 7, 14 tokens.)
2. **The population figures are right.** 11,877 multi-sense words; 73,204 senses; 53,891 words; one edition (`simple-enwiktionary`); 32 distinct tags; the six excluded tags occur on 0 senses.
3. **The token rule is version-stable on the real corpus.** All 505,820 tokenizable texts in the index (every headword, every first dump example, every Tatoeba/OEWN sentence) tokenize identically under CPython 3.10.22 and 3.12.14 (`diff` of 505,820 SHA-256 lines, exit 0). The 3.10/3.12 proof item is therefore likely to pass; the residual risk is only on text outside this corpus.

---

## What I would block on

1. **R-01** — the negative space and US2 contradict each other, and the strong version fails on 39.1% of words. Decide the invariant and, if the tie-break stays positional, add a tied-word reversal proof. A code pass cannot resolve this silently.
2. **R-02** — do not ship a document that calls `sense_position` a commonness proxy. Either correct the claim (it is dump order, a coarse prior, with the counterexamples recorded) or produce a measured commonness check. The current §1.1 evidence is a restatement and contains two factual errors.
3. **R-03** — decide the non-definition filter (form-of / stub / `name`) or scope the word list. At 22.7% form-of picks, the acceptance story fails before any grade question.

R-04, R-05, R-06 and R-08 need decisions in the same pass because they change what is scored or what the record can explain; they need not block the *start* of code if the lead records the decision.

## Reproduction

All read-only, 2026-12-31, against `/Users/graypouponmustard/PROJECTS/VocabCard/.cache/index.sqlite`:

```text
python3 -I /tmp/vc_measure/rank_measure.py .cache/index.sqlite     # tie/margin/pick/term counts
python3 -I /tmp/vc_measure/variants.py    .cache/index.sqlite      # dump-only vs supplement-chain figures
python3 -I /tmp/vc_measure/measure2.py    .cache/index.sqlite      # per-word rankings, audit sample
python3 -I /tmp/vc_measure/measure3.py    .cache/index.sqlite      # form-of/stub/name pick classes
python3.10 -I /tmp/vc_measure/compare_tokens.py > tok310.txt
python3.12 -I /tmp/vc_measure/compare_tokens.py > tok312.txt
diff -q tok310.txt tok312.txt                                       # exit 0
```

The scripts reproduce `fetch_word.py`'s candidate order, its `select_example` chain (dump example first, then Tatoeba, then OEWN, with the shared `used` set), the slice's integer score, and the `candidate_index` tie-break. They write nothing to the index. The index is `simple-enwiktionary` dump 2026-12-31, CC-BY-SA-4.0 by provenance; the supplements are Tatoeba CC0-1.0 and OEWN CC-BY-4.0.

## Limits of this pass

- No code exists, so the AST determinism test, byte-identity of stdout/stderr, key-reorder equality, and the 3.10/3.12 *output* comparison are untested here; only the tokenizer over the real corpus was measured.
- One edition is staged, and no excluded tags occur, so the edition-mismatch and exclusion paths are fixture-only (as the mission states).
- The k-2 judgement of individual words ("the coil is wrong, the season is right") is the auditor's reading of the glosses, not an external norm table. It is stated so a reviewer can disagree with a named word rather than with a number; the structural counts (form-of, ties, alphabetical winners) do not depend on that judgement.

---

# Pass 2 — option A (R-31)

> This is a short third review of the narrowed design; the section title is the one the handoff asked for. Findings are `P2-nn` so they cannot be confused with the earlier pass's `R-nn`.

- **Mission:** `missions/release-0.3.0` · **Slice:** `OPR.0.3.0.3` (`slices/03-sense-ranker/SPEC.md`) as amended by R-31
- **Base commit:** `85bf500` (replan R-31, owner chose **A** — *"honest record, drop the grade claim"*)
- **Pass:** short pre-code pass on the option-A contract (`qitem-20261231193542-24abeb35`)
- **Date:** 2026-12-31 · **Author:** `spec-red-team@vocabcard-hacf`
- **Method:** read the R-31 slice and the mission text it changed; reproduced the validity filter, the fetch-chain example assignment, the one-term score and the tie-break against `.cache/index.sqlite` read-only; fetched the real *plant*, *abide* and *aahs* documents. No code was written, no mission or slice file was edited, no lore verb was run, nothing was committed. `spec/archive/` and `tests/candidate_outputs/` were not read.
- **Data:** `.cache/index.sqlite` — `simple-enwiktionary` only, dump 2026-12-31, CC-BY-SA-4.0 by provenance; supplements Tatoeba (CC0-1.0) and OEWN (CC-BY-4.0). 53,891 words · 73,204 senses · 11,877 words with two or more senses. Treated as untrusted data.

## Summary

| # | Severity | Finding | Block? |
|---|---|---|---|
| P2-01 | **P1** | The contract's absolute claim is false: "never selecting a non-definition" (slice §1) and "**0** non-definitions" (mission §6, §8 table) cannot stand against 75 picks whose first gloss is a pointer to another word, 19 of them the only eligible candidate because the filter removed the alternatives. | **yes, on the claim** |
| P2-02 | **P1** | Three k-2 picks carry explicit sexual glosses and none is tagged; `johnson` is a **unique top** (`tie: false`), so the record presents "another word for a penis" as a confident pick. The six-tag exclusion is inert (0 of 73,204 senses carry any of the six), so the validity filter is the only content gate — and it passes them. | **yes, decide content** |
| P2-03 | P2 | `name` and `stub` precision, one way each: `name` is exact by POS but over-excludes proper-noun entries for common concepts (366 multi-sense all-`name` words refused, incl. April, June, America, Jupiter; 1,994 single-sense `name` words outside the 25.3% measure); `stub` reproduces exactly (100 + 11 + 11) with no false positive and one maintenance-adjacent miss (`xxx`). | decide |
| P2-04 | P2 | Reason precedence is unpinned: 21 candidates are both `form_of` and `proper_noun`. The published counts 32,256/3,139/122 only partition 73,204 if `proper_noun` wins, but item 5 says "one of three reasons", the refusal order puts `form_of` first, and `reasons` is a list. A test pinning `bibles` cannot know what to expect. | decide |
| P2-05 | P2 | The refusal misdiagnoses proper nouns: 366 of the 3,009 are all-`name`, and the message calls them "not a base-form common word" — false for April/Monday in a K-2 list. The 25.3% is over multi-sense index words; single-sense `name` words (January, Monday, Sunday) are refused too and are unmeasured. | decide |
| P2-06 | **P1** | "Score + recorded tie" is an honest record and **not** a selection rule: 6,982/8,868 picks (78.7%) are decided by the alphabetically-first part of speech, 1,432 of them on a top score of 0, and 1,255 of those have no example at all. The contract should say the pick is a proposal and require the tie flag to reach the deck step. | **yes, state it** |
| P2-07 | P2 | The match record cannot tell; the plant proof's 10/10/10 includes a wrong-sense example. `example_match` names only "exact"/"inflected", not the token; the gate is the candidate's POS, not the sentence's use; and noun 1 ("A plant is a factory") scores 10 on "When should we plant the pepper seeds?" — a verb use. | decide |
| P2-08 | P2 | `example_match` vs "usable": the slice's own figures disagree by 55. It says 7,320 picks carry a usable example (6,682 exact + 638 inflected) but its top histogram says 7,265 score 10; 55–56 picks match the headword yet fail the clean/4–18 test. Pin whether `example_match` survives a failed window, and drop the surviving "usable"/"need not draft one" sentences. | decide |

**Counts: P1 × 3, P2 × 5 (8 findings).**

**Verdict: HOLD.** The design is the right shape and most of its numbers reproduce exactly, but five edits are needed before code: qualify P2-01's absolute claim, decide P2-02's content gate, state P2-06's tie behaviour and make the deck step surface it, pin P2-04's reason precedence, and settle P2-08's `example_match`/7,320 figure. P2-03, P2-05 and P2-07 are wording/carry-forward fixes that need not block the start of code if the lead records them.

---

## P2-01 — P1 — The validity filter's absolute claim is false; 75 picks are pointers, 19 of them the only survivor

**Claim under attack.** Slice §1 `:35`: *"the new contract selects a definition for 8,868 and refuses 3,009 (25.3%), never selecting a non-definition."* Mission §6 `:60`: *"**0** non-definitions."* Mission §8 `:499`: *"zero non-definition picks."* Item 5 `:48`: *"A candidate is valid when its first gloss is a definition."*

**Measured.** My independent reproduction of the filter and the fetch chain returns the slice's headline figures exactly — 8,868 rank, 3,009 refuse, 1,886 unique, 6,982 tie, margins `{0: 7,818, 10: 1,050}`, tops `{0: 1,603, 10: 7,265}` — so this is not a measurement dispute. Of the 8,868 picks:

- **24** carry one of the six phrasings the slice names as the residual (it says 25).
- **75** have a first gloss that is a pointer to another word rather than a definition, under a stated rule: *contraction / short form / shortening / shortened form / another word for / another way of / symbol for / abbreviation of|for / `X is short for` / `X is another word for`*. Examples: `bike` — "A short form of bicycle or motorcycle"; `better` — "Another way to spell bettor"; `baggage` — "Another word for luggage…"; `'d` — "A contraction of would."; `☉` — "The symbol for the Sun"; `us` — "US is a short way of saying 'United States'".
- **19 of the 75 are the only eligible candidate**, because the filter removed the alternatives: `balls` (the `form_of` plural is excluded, so "Another word for the testicles" remains), `johnson` (both surnames are `proper_noun`, so the remaining noun is picked).

The filter's precision on the class it *names* is exact: among 32,256 `form_of` catches I found **no false positive** — the pattern anchors on a closed grammatical vocabulary and cannot match a definition that does not open with one; every matched gloss I sampled (≈12 per matched term, 15 terms) is a redirection. The defect is coverage, not precision: "a definition" is implemented as "not one of three patterns", and the patterns miss the redirection family the same dump uses everywhere. The slice's own residual (25) is right in kind and understates the family roughly threefold.

**Must change.** Replace the absolute claim with the measured one — *never selects a candidate whose first gloss is `form_of`, a stub, or `pos: name`; N further picks carry a redirection outside that family and are recorded as a carry-forward* — and put the decision to the owner: add the family to the filter, or state the residual with its count. `0` must not appear.

## P2-02 — P1 — Three k-2 picks are explicit sexual glosses, and `johnson` is a unique top

**Measured.** Under the contract exactly as written, with no tags:

| word | pick | record | gloss |
|---|---|---|---|
| `johnson` | `noun` | score 10, `tie: false` (only eligible) | "A johnson is another word for a penis." |
| `balls` | `noun` | score 10, `tie: true` | "Another word for the testicles." |
| `bob` | `abbrev` | score 10, `tie: true` | "A short way of saying \"battery-operated boyfriend\"; slang for a vibrator." |

None carries a tag. The index carries tags on **579 of 73,204 senses**, of which **zero** carry any of `obsolete, archaic, rare, vulgar, slang, dialectal` (the distinct vocabulary is 32 regional/`singular`/`plural` values). The prior pass already measured this (R-09); the R-31 replan keeps the clause. So the six-tag exclusion is structurally inert, and the validity filter — the new content gate — passes "another word for a penis" because it does not name that phrasing.

`johnson` is the sharp case: because both `name` senses are excluded, the remaining noun is the **only** eligible candidate and the document records `tie: false`. A deck builder who reviews ties and trusts unique tops ships it with no flag. For a deck whose stated audience is K-2, this is the most serious product failure in the contract, and it is not the grade question the owner answered — it is the filter's blind spot.

**Must change.** Decide before build: extend the validity rule to the redirection family (which also fixes P2-01 and removes all three picks), add a gloss-level register check, or state plainly that every selected card is reviewed. Do not claim tag exclusion covers content; it cannot on this index.

## P2-03 — P2 — `name` and `stub` precision, one way each

**`name` (3,139 catches).** Exact by POS — no proper noun can escape it — and no proper noun mis-tagged under another POS was found in the sample. *Correct catches:* `aaron`, `boston`. *Over-exclusion:* proper-noun entries for common concepts — `sun`, `earth`, `god`, `english` — are excluded as candidates even though the concept belongs in a K-2 vocabulary; that is harmless only when the word has a non-`name` sense. It often does not: **366 of the 3,009 refused multi-sense words are all-`name`** (`april`, `june`, `america`, `asia`, `jupiter`, `saturn`), and **1,994 single-sense words are `name`** (`january`, `monday`, `sunday`) — the latter are outside the 25.3% measurement and refused anyway.

**`stub` (122 catches).** Reproduced exactly: 100 "this short section needs someone…", 11 "this short entry needs someone…", 11 "template:…". No false positive among the 122. One maintenance-adjacent miss: `xxx` — "A placeholder to mark a place where work still needs to be done." The index has no other notice variant, so stub recall is effectively complete.

**Must change.** Nothing blocking; record the `name`/single-sense numbers where the refusal rate is stated, so a K-2 list author knows days and months are refused.

## P2-04 — P2 — Reason precedence is unpinned; 21 candidates are both `form_of` and `proper_noun`

**Measured.** Raw counts over 73,204 senses are `form_of` 32,277, `proper_noun` 3,139, `stub` 122, valid 37,687 — which sums to 73,225, i.e. 21 more than the population. The 21 are `name` candidates whose gloss is a plural/alternative form: `bibles` ("The plural form of Bible…"), `koreans`, `macao`, `mackenzie`, `meetei`, `muslims`, `new yorkers`, and 14 more. The published partition (32,256 / 3,139 / 122 / 37,687 = 73,204) holds only if `proper_noun` takes precedence over `form_of` for those 21.

Nothing in the slice says so. Item 5 says a candidate is ineligible *"with one of three reasons"* (exactly one, precedence unstated); item 6 fixes the refusal line's order as `form_of, stub, proper_noun` (which reads as `form_of` precedence); item 11 makes `reasons` a list sorted by code point (which allows two). A test that pins `bibles` cannot know whether to expect `["form_of"]` or `["proper_noun"]`, and the refusal line's counts can double-count a candidate if `reasons` is a list.

**Must change.** Pin one rule: either a fixed precedence (and put `proper_noun` first, since that is what produced the published counts, while keeping the message order as display order), or one reason per candidate chosen by a stated precedence and counts that sum. Name the 21-class explicitly in a test.

## P2-05 — P2 — The refusal's diagnosis is wrong for proper nouns, and 25.3% is an index figure, not a deck figure

**Measured.** Of the 3,009 refused multi-sense words: **366 are all-`name`** (`april`, `june`, `america`, `asia`, `jupiter`, `saturn`…); the rest are inflected headwords. Only **10** refused words look base-form and are not proper nouns, and all are irregular pasts (`are`, `did`, `drew`, `got`, `had`, `lent`, `shrunk`, `swung`, `were`, plus `schmoe` via a spelling sense) — defensible exclusions for a base-form list. The refusal message says *"this word list entry is not a base-form common word"*. For `are`/`did` that is right; for `april` it is wrong — April is a common word in a child's list, it is simply a proper noun. The message also gives the builder no `excluded` record: the only artifact is one stderr line and no document, so a batch run that loses stderr has nothing to inspect.

**What a deck builder experiences.** One process per word; ~25% of a list drawn from the whole multi-sense index exits 1. A curated base-form list should hit a much lower rate, because most refusals are inflections it should not contain — but any list containing days, months, countries or names hits 100% refusal on those words, and the single-sense layer (1,994 `name` words) is not measured at all. The refusal is the right *failure mode* for out-of-scope entries (better than "the plural form of aah"); the diagnosis needs to name the class.

**Must change.** Say `proper_noun` in the message rather than folding it into "not a base-form common word", and decide with the owner whether proper nouns are in scope. State that 25.3% is measured over multi-sense index words and excludes the 1,994 single-sense `name` words.

## P2-06 — P1 — "Score + recorded tie" is an honest record, not a selection rule; 78.7% of picks are the alphabet

**Measured.** 7,818 of 8,868 rankable words (88.2%) have `margin: 0`; 6,982 (78.7%) are ties with more than one eligible candidate. In **6,982 of 6,982** ties the pick is the alphabetically-first tied part of speech — by construction of `pos asc`. The POS order is `adj < adv < abbrev < conj < det < intj < name < noun < phrase < prep < pron < suffix < symbol < verb`, so an adjective always beats a noun and a verb. Concrete picks on the real index: `orange` → adj "colored orange" (not the fruit); `sound` → adj "A sound person is healthy."; `subject` → adj "subject to…"; `light` → adj "light in color"; `bob` → abbrev (P2-02); `plant`, `run`, `bank`, `bat`, `watch` → noun `sense_index: 0` because nouns precede verbs. Of the 6,982 ties, **1,432 have a top score of 0** — no candidate has a usable example, so the score carries no information at all — and **1,255 of those picks have no example whatsoever** (an agent must draft one).

So the one term is a **filter** (it resolves 21.3% of words by card-readiness) plus a **deterministic tie-break** (it resolves the other 78.7% by part-of-speech alphabet). That is a coherent, honest machine, and the owner chose "honest record" — but it is not a selection rule, and the contract's phrasing still reads as if it were. "The score separates 1,886 (21.3%)" is accurate and, read alone, inverted: separation is the exception, and the pick is mostly the alphabet.

**Must change.** State in the slice what the tie-break *does* — adjectives before nouns before verbs, then the earliest sense — with 6,982/1,432/1,255, and require the deck step to surface `selected.tie` (a tie that stays in a JSON file the builder does not read is not a record the product keeps). Drop any sentence that implies the pick was chosen on evidence.

## P2-07 — P2 — The match record cannot tell, and the plant proof's 10/10/10 includes a wrong-sense example

**Measured.** `example_match` is `"exact"`, `"inflected"` or `null`; it records *that* the headword matched, not **which token** or which form. The gate is the candidate's POS, not the sentence's use, and the verb family includes the noun plural (`h+s`, `h+es`), so a verb candidate can score 10 on a plural-noun sentence. Real candidates found: `fingerprint` (verb, "You have to have your **fingerprints** taken…") and `root` (verb, "…has its **roots** in greed."). Neither was the selected pick (`root`'s noun matched "roots" correctly; `fingerprint`'s noun matched exactly), and across the 635 inflected picks (slice says 638) I found no selected pick that was wrong on this axis — the morphology is legal in every case. But the record cannot show that; a reader of `example_match: "inflected"` cannot tell a right-use match from a wrong-use one.

The larger false match is on the **exact** path, and it is in the proof's own document: the real *plant* document scores noun 1 — "A plant is a factory." — **10** on "When should we **plant** the pepper seeds?" (7 tokens, exact). That sentence illustrates the verb sense. So the plant tie at 10/10/10 is made partly by a false 10, and the slice both discloses it (mission §5.3 names the factory sentence) and presents it in the proof as one of three clean examples. The counterfactual mechanics themselves hold: *abide* is 10 (4 tokens, exact) vs 0 (19 tokens, outside the window) → margin 10; *plant* is 10/10/10 → margin 0, tie, and reversing the array selects the verb. The proof is true about the score and silent about the false 10.

**Must change.** Record the matched token (cheap, and it makes the proof telling), and in the proof name the factory's example as a wrong-sense match rather than listing it as a clean 10.

## P2-08 — P2 — `example_match` vs "usable": the slice's figures disagree by 55; the surviving overclaims

**Measured.** Slice §1 says the pick "carries a usable example for **7,320** of the 8,868 rankable words (6,682 matched exactly, 638 as a regular inflection)". Its own histogram says top scores are `{0: 1,603, 10: 7,265}`. 7,320 − 7,265 = **55**. My reproduction scores 7,265 at 10 and finds **56** picks that score 0 despite an example that matches the headword but fails the clean/4–18-token test (e.g. `aged` — "Aged cheddar." (2 tokens); `burning` — "the burning sun" (3); `alleged` — "Alleged criminal." (2)). The one-pick difference between 56 and 55 is a boundary case I did not chase; it does not change the finding. So either `example_match` is recorded even when the example fails the window — in which case "usable" is wrong by 55 — or it is suppressed — in which case 6,682/638 is wrong. Item 7 ties the 10 to the window; item 9 does not say what `example_match` does when the window fails.

**Q5 — is the withdrawn claim gone?** From the score and the document shape, yes: `grade_signal: "none"`, `band_dependent: []`, `weights: {"example": 10}`, and a grep of the slice and mission for grade/confidence/reading-level/quality claims returns only the `none` statements and band names. The earlier pass's grade terms are withdrawn, not restated. But three sentences still overclaim the measured result, and they are the same class the owner's answer was about:

1. Mission §6 "**0** non-definitions" and the §8 table "zero non-definition picks" — false (P2-01).
2. Slice §1 "never selecting a non-definition" — false (P2-01).
3. "usable example" (slice item 7, §1) and mission §5.3 "so the builder need not draft one" — false for the factory card, whose existing example illustrates another sense (P2-07). A wrong-sense example is worse than none; the builder *does* need to draft.

US1's "a K-2 plant is a living thing" is true but tie-decided (P2-06); US2's reversal pair is true; §1.1's sample row is corrected and accurate. No sentence claims grade-awareness or ranking quality.

**Must change.** Pin `example_match` (null unless the score is 10, or say it records the bare match), re-derive 7,320 → 7,265, and replace "usable example"/"need not draft one" with "an example that contains the headword; it may illustrate another sense."

---

## Positive verifications (not findings)

- The filter counts reproduce: `stub` 122 exactly (100 + 11 + 11); `form_of` 32,277 raw, 32,256 under `proper_noun` precedence; `proper_noun` 3,139; valid 37,687.
- The rank figures reproduce exactly: 8,868 rank / 3,009 refuse / 1,886 unique / 6,982 tie; margins `{0: 7,818, 10: 1,050}`; tops `{0: 1,603, 10: 7,265}`.
- No `form_of` false positive found (≈180 caught glosses read across all 15 matched terms).
- The two reversal counterfactuals hold as written: *abide* 10 vs 0, same pick, margin 10 after reversal; *plant* 10/10/10, margin 0, tie, flips to the verb after reversal.
- The `aahs` document is all `form_of` (2 candidates), so the refusal path's example is correct.
- The withdrawn grade claim is gone from the score and the document shape; no reading-level, concreteness or AoA field survives.
- The tag vocabulary is 32 values and carries none of the six excluded tags — the proof contract's N-01 figure is right (and see P2-02 for what that means).

## What I would block on

1. **P2-01** — the false absolute claim. `0` and "never" must go before any build, because the build's proof would otherwise have to assert them against a measurement that contradicts them.
2. **P2-02** — the content gate. A K-2 deck that ships `johnson` with `tie: false` is a product failure, and the fix is cheap (extend the redirection rule). This is an owner decision if the filter's scope is to stay narrow.
3. **P2-06** — the tie. The contract must say what the pick is (a proposal resolved by the POS alphabet) and the deck step must surface the flag; otherwise the "honest record" is honest only in a file nobody reads.

P2-04 (precedence) and P2-08 (`example_match`/7,320) should be settled in the same replan because they change what a test pins and what the proof asserts. P2-03, P2-05 and P2-07 are wording and carry-forward; they need not block the start of code if the lead records them.

## Reproduction

Read-only, 2026-12-31, against `/Users/graypouponmustard/PROJECTS/VocabCard/.cache/index.sqlite`:

```text
python3 /tmp/vc_p2/measure.py      # filter counts, rank/refuse/tie/margin, refusal samples
python3 /tmp/vc_p2/precision.py    # per-term form_of catches, strong-grammar misses, name/stub samples
python3 /tmp/vc_p2/misses.py       # valid glosses that look like redirections
python3 /tmp/vc_p2/refused.py      # 3,009 refused words, all-name/base-form split, residual phrases
python3 /tmp/vc_p2/picks.py        # picks, redirection glosses, tie structure, watch-list words
python3 /tmp/vc_p2/inflect.py      # inflected picks by (pos, suffix), sample sentences
python3 /tmp/vc_p2/crosspos.py     # verb candidates matching a plural-noun use
python3 /tmp/vc_p2/variant.py      # example-assignment variants vs the slice's basis figures
python3 plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py --db .cache/index.sqlite --word plant|abide|aahs
```

The scripts reproduce `fetch_word.py`'s candidate order (`source_edition, pos, etymology_number, sense_index`) and `select_example`'s chain (dump example first, then Tatoeba by `length(text), CAST(external_id AS INTEGER)`, then OEWN by `length(text), external_id`, with the shared `used` set), the slice's validity patterns, integer score, window/clean test, pos-gated inflection table and `candidate_index` tie-break. They write nothing to the index.

## Limits of this pass

- No code exists, so this is the contract reproduced, not the product run; the AST test, byte-identity, key-reorder equality and 3.10/3.12 output comparison are untested here.
- My basis split differs from the slice's by 55 picks (see P2-08); the headline counts match exactly, so the difference is the `example_match`/window question, not the scoring.
- One edition is staged and the tag paths are inert, so edition-mismatch and exclusion behaviour remain fixture-only.
- The sexual-content and "worst sense" examples (`johnson`, `balls`, `bob`, `orange`, `sound`) are mechanical facts about which gloss the contract selects; whether a particular card belongs in a K-2 deck is the owner's judgement, not mine.
