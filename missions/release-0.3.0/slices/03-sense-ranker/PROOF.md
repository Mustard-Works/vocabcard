# PROOF - OPR.0.3.0.3 v0.3.0 sense selection — definition validity, the content floor, a card-readiness term, and an honest record

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

Started at `c7b25c8` on `feature/v0.3.0`; the build commit is `5e2df0d` and this file follows it.
Every transcript below is this build's, replayed against `.cache/index.sqlite` (83,456,000 bytes,
73,204 senses, 53,891 words) with the project's own `fetch_word.py` (the document builder) and
`disambiguate.py` (the ranker). The fetch chain is the product's: dump example first, then Tatoeba,
then OEWN with the shared `used` set.

| Proof item | Evidence |
|---|---|
| 1. The oracle exits 0 with every case named | Job `v030-exec-03-pytest-disambiguate`: `uv run pytest tests/test_disambiguate.py`, 17 passed, exit 0. |
| 2. The real *plant* run | Item 2 transcript: candidate 0, organism, score 10, margin 0, tie true, 6 tokens `exact`; all three 10; stderr names 0, 1, 2. The factory's 10 is a wrong-sense match (P2-07). |
| 3. The strict-top counterfactual (*abide*) | Item 3: the same sense after reversal, score 10, margin 10, tie false; both `selected` blocks pasted. |
| 4. The tie counterfactual (*plant*) | Item 4: the reversed document selects the verb, same margin 0, tie true; both blocks and both stderr lines pasted. |
| 5. The filter on real data (*abbot*, *aahs*) | Item 5: *abbot* selects the noun with `example_tokens: null` and excludes the `name` as `proper_noun`; *aahs* exits 1 naming `form_of` with no stdout. |
| 6. The measured filter effect | Item 6: the product-code measurement (73,204 senses) and the retired-score comparison (3,318 non-definition picks; 309 now definitions, 3,009 refused). |
| 7. The precedence and the refusal line | Item 7: the unit pins `bibles` at `["proper_noun"]`; the *aahs* line names `form_of 2`; the all-`name` fixture's line names `proper_noun`. |
| 8. The content gate on the three measured picks | Item 8: *johnson* refuses at `k-2` and ranks at `college`; *balls* and *bob* record the flagged candidate and rank another. |
| 9. The operator override | Item 9: `--allow-flagged 2` selects the flagged candidate and records the override; `--allow-flagged 1` and the `college` misuse each exit 2. |
| 10. The content list's shape and its failures | Item 10: 63 entries (52 + 11), digest equal to the documents' `content.list_sha256`; case 17 drives each loader failure to exit 1. |
| 11. The measured content effect | Item 6: 482 senses / 486 category hits / 413 words; 37 school-band refusals, 8,831 rankable, 162 losing a candidate. |
| 12. The measured separation | Item 12: 1,886 unique / 6,982 tied, margins, tops, `example_match` over picks, the 56, the 1,547 split, the 1,432 / 1,255. |
| 13. `example_match` survives a failed window | Item 13: the transcript of the four pasted cases (3-, 19-token, leading space, no headword). |
| 14. The measured inflection effect | Item 6: 2,711 senses, 105 words, 15,749 / 2,818 match kinds; Item 13's (pos, headword, form) table with the rejections. |
| 15. Byte identity and the two interpreters | Item 15: five stdout digests equal; the 3.10/3.12 stdout digest pasted; the stderr difference is uv's own environment banner, shown. |
| 16. The tokeniser equivalence | Case 12 of the suite passes; the table is in `tests/test_disambiguate.py`. |
| 17. The AST structural test | Case 14 of the suite passes over `disambiguate.py`, `lint.py` and `approval_hash.py`. |
| 18. The edition routing transcript | Case 9 of the suite passes; Item 18 runs the fixture cases as processes and pastes them. |
| 19. The measured tag vocabulary | Item 19: 32 distinct tags, 0 rows carrying any of the six. |

### The oracle and the full suite

```console
$ hacf-host.py job run --job v030-exec-03-pytest-disambiguate --ram-mb 2048 --wait-s 600 -- uv run pytest tests/test_disambiguate.py
platform darwin -- Python 3.12.14, pytest-9.2.0, pluggy-1.7.0
tests/test_disambiguate.py .................                             [100%]
17 passed in 0.93s
observed exit: 0

$ hacf-host.py job run --job v030-exec-03-full-pytest --ram-mb 2048 --wait-s 1800 -- uv run pytest
collected 175 items
174 passed, 1 skipped in 7.14s
observed exit: 0
```

The host runner records no exit code (`hyper_spec.py jobs --name v030-exec-03-pytest-disambiguate`
prints `rc=?`); the exit codes above are the observed process exits.

### Item 2 — the real *plant* document, all three at 10

**The organism is candidate 0 and wins on document order; every candidate scores 10 and the record says so.**

```console
$ uv run python plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py --fetch fetch-plant.json --grade-band k-2
--- stdout ---
{"candidate_count": 3, "content": {"applied": true, "list": "vocabcard.content-flags/v1", "list_sha256": "43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323", "matches": [], "override": {"applied": false, "candidates": []}}, "edition": {"actual": "simple-enwiktionary", "expected": "simple-enwiktionary", "matches": true, "mismatched_candidates": []}, "excluded": [], "exclusion": {"applied": true, "fallback": false, "tags": ["archaic", "dialectal", "obsolete", "rare", "slang", "vulgar"]}, "grade_band": "k-2", "ranked": [{"candidate_index": 0, "components": {"example": 10}, "definition": "A plant is something that lives and grows in one place. Plants usually have green leaves and roots. Flowers and trees are plants. Plants and animals are the main kinds of life.", "example_match": "exact", "example_tokens": 6, "pos": "noun", "score": 10, "sense_index": 0}, {"candidate_index": 1, "components": {"example": 10}, "definition": "A plant is a factory.", "example_match": "exact", "example_tokens": 7, "pos": "noun", "score": 10, "sense_index": 1}, {"candidate_index": 2, "components": {"example": 10}, "definition": "To put a seed or plant in soil for it to grow.", "example_match": "inflected", "example_tokens": 14, "pos": "verb", "score": 10, "sense_index": 0}], "schema": "vocabcard.rank/v1", "scoring": {"band_dependent": [], "band_effects": ["edition_warning", "exclusion_eligibility", "content_eligibility"], "grade_signal": "none", "rules": {"content": "first_gloss_token_not_in_content_list", "example_match": ["exact", "inflected"], "example_tokens": [4, 18], "input_order": "pos asc, etymology_number asc, sense_index asc", "tokenizer": "unicode-alnum-casefold", "validity": "first_gloss_not_form_of_stub_or_name"}, "tables": {"aoa": "unavailable"}, "tie_break": "input_order", "weights": {"example": 10}}, "selected": {"candidate_index": 0, "components": {"example": 10}, "definition": "A plant is something that lives and grows in one place. Plants usually have green leaves and roots. Flowers and trees are plants. Plants and animals are the main kinds of life.", "example_match": "exact", "example_tokens": 6, "margin": 0, "pos": "noun", "score": 10, "sense_index": 0, "tie": true}, "word": "plant", "word_key": "plant"}
--- stderr ---
plant: top score 10 ties candidates 0, 1, 2
--- exit 0 ---
```

The rank document, as printed:

```json
{"candidate_count": 3, "content": {"applied": true, "list": "vocabcard.content-flags/v1", "list_sha256": "43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323", "matches": [], "override": {"applied": false, "candidates": []}}, "edition": {"actual": "simple-enwiktionary", "expected": "simple-enwiktionary", "matches": true, "mismatched_candidates": []}, "excluded": [], "exclusion": {"applied": true, "fallback": false, "tags": ["archaic", "dialectal", "obsolete", "rare", "slang", "vulgar"]}, "grade_band": "k-2", "ranked": [{"candidate_index": 0, "components": {"example": 10}, "definition": "A plant is something that lives and grows in one place. Plants usually have green leaves and roots. Flowers and trees are plants. Plants and animals are the main kinds of life.", "example_match": "exact", "example_tokens": 6, "pos": "noun", "score": 10, "sense_index": 0}, {"candidate_index": 1, "components": {"example": 10}, "definition": "A plant is a factory.", "example_match": "exact", "example_tokens": 7, "pos": "noun", "score": 10, "sense_index": 1}, {"candidate_index": 2, "components": {"example": 10}, "definition": "To put a seed or plant in soil for it to grow.", "example_match": "inflected", "example_tokens": 14, "pos": "verb", "score": 10, "sense_index": 0}], "schema": "vocabcard.rank/v1", "scoring": {"band_dependent": [], "band_effects": ["edition_warning", "exclusion_eligibility", "content_eligibility"], "grade_signal": "none", "rules": {"content": "first_gloss_token_not_in_content_list", "example_match": ["exact", "inflected"], "example_tokens": [4, 18], "input_order": "pos asc, etymology_number asc, sense_index asc", "tokenizer": "unicode-alnum-casefold", "validity": "first_gloss_not_form_of_stub_or_name"}, "tables": {"aoa": "unavailable"}, "tie_break": "input_order", "weights": {"example": 10}}, "selected": {"candidate_index": 0, "components": {"example": 10}, "definition": "A plant is something that lives and grows in one place. Plants usually have green leaves and roots. Flowers and trees are plants. Plants and animals are the main kinds of life.", "example_match": "exact", "example_tokens": 6, "margin": 0, "pos": "noun", "score": 10, "sense_index": 0, "tie": true}, "word": "plant", "word_key": "plant"}
```

The source document's provenance is CC-BY-SA-4.0 by the fetch chain (kaikki.org Wiktextract,
simple-enwiktionary). The factory candidate's selected example is a verb use, and its 10 cannot be
distinguished from the organism's exact match: that is the card-readiness term's measured limit
(P2-07), not a clean third example.

### Item 3 — the strict-top counterfactual (*abide*)

**Original document.**

```console
$ uv run python plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py --fetch fetch-abide.json --grade-band k-2
--- stdout ---
{"candidate_count": 2, "content": {"applied": true, "list": "vocabcard.content-flags/v1", "list_sha256": "43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323", "matches": [], "override": {"applied": false, "candidates": []}}, "edition": {"actual": "simple-enwiktionary", "expected": "simple-enwiktionary", "matches": true, "mismatched_candidates": []}, "excluded": [], "exclusion": {"applied": true, "fallback": false, "tags": ["archaic", "dialectal", "obsolete", "rare", "slang", "vulgar"]}, "grade_band": "k-2", "ranked": [{"candidate_index": 0, "components": {"example": 10}, "definition": "If you can't abide something, you really do not like it.", "example_match": "exact", "example_tokens": 4, "pos": "verb", "score": 10, "sense_index": 0}, {"candidate_index": 1, "components": {"example": 0}, "definition": "If you abide by a rule or decision, you follow or accept it.", "example_match": "exact", "example_tokens": 19, "pos": "verb", "score": 0, "sense_index": 1}], "schema": "vocabcard.rank/v1", "scoring": {"band_dependent": [], "band_effects": ["edition_warning", "exclusion_eligibility", "content_eligibility"], "grade_signal": "none", "rules": {"content": "first_gloss_token_not_in_content_list", "example_match": ["exact", "inflected"], "example_tokens": [4, 18], "input_order": "pos asc, etymology_number asc, sense_index asc", "tokenizer": "unicode-alnum-casefold", "validity": "first_gloss_not_form_of_stub_or_name"}, "tables": {"aoa": "unavailable"}, "tie_break": "input_order", "weights": {"example": 10}}, "selected": {"candidate_index": 0, "components": {"example": 10}, "definition": "If you can't abide something, you really do not like it.", "example_match": "exact", "example_tokens": 4, "margin": 10, "pos": "verb", "score": 10, "sense_index": 0, "tie": false}, "word": "abide", "word_key": "abide"}
--- stderr ---
--- exit 0 ---
```

**The same document with its `candidates` array reversed: the same sense, score and margin.**

```console
$ uv run python plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py --fetch abide-reversed.json --grade-band k-2
--- stdout ---
{"candidate_count": 2, "content": {"applied": true, "list": "vocabcard.content-flags/v1", "list_sha256": "43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323", "matches": [], "override": {"applied": false, "candidates": []}}, "edition": {"actual": "simple-enwiktionary", "expected": "simple-enwiktionary", "matches": true, "mismatched_candidates": []}, "excluded": [], "exclusion": {"applied": true, "fallback": false, "tags": ["archaic", "dialectal", "obsolete", "rare", "slang", "vulgar"]}, "grade_band": "k-2", "ranked": [{"candidate_index": 1, "components": {"example": 10}, "definition": "If you can't abide something, you really do not like it.", "example_match": "exact", "example_tokens": 4, "pos": "verb", "score": 10, "sense_index": 0}, {"candidate_index": 0, "components": {"example": 0}, "definition": "If you abide by a rule or decision, you follow or accept it.", "example_match": "exact", "example_tokens": 19, "pos": "verb", "score": 0, "sense_index": 1}], "schema": "vocabcard.rank/v1", "scoring": {"band_dependent": [], "band_effects": ["edition_warning", "exclusion_eligibility", "content_eligibility"], "grade_signal": "none", "rules": {"content": "first_gloss_token_not_in_content_list", "example_match": ["exact", "inflected"], "example_tokens": [4, 18], "input_order": "pos asc, etymology_number asc, sense_index asc", "tokenizer": "unicode-alnum-casefold", "validity": "first_gloss_not_form_of_stub_or_name"}, "tables": {"aoa": "unavailable"}, "tie_break": "input_order", "weights": {"example": 10}}, "selected": {"candidate_index": 1, "components": {"example": 10}, "definition": "If you can't abide something, you really do not like it.", "example_match": "exact", "example_tokens": 4, "margin": 10, "pos": "verb", "score": 10, "sense_index": 0, "tie": false}, "word": "abide", "word_key": "abide"}
--- stderr ---
--- exit 0 ---
```

### Item 4 — the tie counterfactual (*plant*)

**The reversed *plant* document: every score and the margin survive; the pick follows the array.**

```console
$ uv run python plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py --fetch plant-reversed.json --grade-band k-2
--- stdout ---
{"candidate_count": 3, "content": {"applied": true, "list": "vocabcard.content-flags/v1", "list_sha256": "43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323", "matches": [], "override": {"applied": false, "candidates": []}}, "edition": {"actual": "simple-enwiktionary", "expected": "simple-enwiktionary", "matches": true, "mismatched_candidates": []}, "excluded": [], "exclusion": {"applied": true, "fallback": false, "tags": ["archaic", "dialectal", "obsolete", "rare", "slang", "vulgar"]}, "grade_band": "k-2", "ranked": [{"candidate_index": 0, "components": {"example": 10}, "definition": "To put a seed or plant in soil for it to grow.", "example_match": "inflected", "example_tokens": 14, "pos": "verb", "score": 10, "sense_index": 0}, {"candidate_index": 1, "components": {"example": 10}, "definition": "A plant is a factory.", "example_match": "exact", "example_tokens": 7, "pos": "noun", "score": 10, "sense_index": 1}, {"candidate_index": 2, "components": {"example": 10}, "definition": "A plant is something that lives and grows in one place. Plants usually have green leaves and roots. Flowers and trees are plants. Plants and animals are the main kinds of life.", "example_match": "exact", "example_tokens": 6, "pos": "noun", "score": 10, "sense_index": 0}], "schema": "vocabcard.rank/v1", "scoring": {"band_dependent": [], "band_effects": ["edition_warning", "exclusion_eligibility", "content_eligibility"], "grade_signal": "none", "rules": {"content": "first_gloss_token_not_in_content_list", "example_match": ["exact", "inflected"], "example_tokens": [4, 18], "input_order": "pos asc, etymology_number asc, sense_index asc", "tokenizer": "unicode-alnum-casefold", "validity": "first_gloss_not_form_of_stub_or_name"}, "tables": {"aoa": "unavailable"}, "tie_break": "input_order", "weights": {"example": 10}}, "selected": {"candidate_index": 0, "components": {"example": 10}, "definition": "To put a seed or plant in soil for it to grow.", "example_match": "inflected", "example_tokens": 14, "margin": 0, "pos": "verb", "score": 10, "sense_index": 0, "tie": true}, "word": "plant", "word_key": "plant"}
--- stderr ---
plant: top score 10 ties candidates 0, 1, 2
--- exit 0 ---
```

The original *plant* `selected` block is in Item 2; the reversed one selects the verb sense
(`pos: verb`, `sense_index: 0`) with the same `margin: 0` and `tie: true`. That pair is the proof
that the score and margin are order-independent and the pick is not.

### Item 5 — the filter on real data

***abbot*: the noun is selected and the `name` candidate is excluded as `proper_noun`.**

```console
$ uv run python plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py --fetch fetch-abbot.json --grade-band k-2
--- stdout ---
{"candidate_count": 2, "content": {"applied": true, "list": "vocabcard.content-flags/v1", "list_sha256": "43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323", "matches": [], "override": {"applied": false, "candidates": []}}, "edition": {"actual": "simple-enwiktionary", "expected": "simple-enwiktionary", "matches": true, "mismatched_candidates": []}, "excluded": [{"candidate_index": 0, "definition": "Abbot is a surname.", "pos": "name", "reasons": ["proper_noun"], "sense_index": 0, "tags": []}], "exclusion": {"applied": true, "fallback": false, "tags": ["archaic", "dialectal", "obsolete", "rare", "slang", "vulgar"]}, "grade_band": "k-2", "ranked": [{"candidate_index": 1, "components": {"example": 0}, "definition": "An abbot is a man who is the leader of an abbey of monks or monastery.", "example_match": null, "example_tokens": null, "pos": "noun", "score": 0, "sense_index": 0}], "schema": "vocabcard.rank/v1", "scoring": {"band_dependent": [], "band_effects": ["edition_warning", "exclusion_eligibility", "content_eligibility"], "grade_signal": "none", "rules": {"content": "first_gloss_token_not_in_content_list", "example_match": ["exact", "inflected"], "example_tokens": [4, 18], "input_order": "pos asc, etymology_number asc, sense_index asc", "tokenizer": "unicode-alnum-casefold", "validity": "first_gloss_not_form_of_stub_or_name"}, "tables": {"aoa": "unavailable"}, "tie_break": "input_order", "weights": {"example": 10}}, "selected": {"candidate_index": 1, "components": {"example": 0}, "definition": "An abbot is a man who is the leader of an abbey of monks or monastery.", "example_match": null, "example_tokens": null, "margin": 0, "pos": "noun", "score": 0, "sense_index": 0, "tie": false}, "word": "abbot", "word_key": "abbot"}
--- stderr ---
--- exit 0 ---
```

The *abbot* rank document:

```json
{"candidate_count": 2, "content": {"applied": true, "list": "vocabcard.content-flags/v1", "list_sha256": "43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323", "matches": [], "override": {"applied": false, "candidates": []}}, "edition": {"actual": "simple-enwiktionary", "expected": "simple-enwiktionary", "matches": true, "mismatched_candidates": []}, "excluded": [{"candidate_index": 0, "definition": "Abbot is a surname.", "pos": "name", "reasons": ["proper_noun"], "sense_index": 0, "tags": []}], "exclusion": {"applied": true, "fallback": false, "tags": ["archaic", "dialectal", "obsolete", "rare", "slang", "vulgar"]}, "grade_band": "k-2", "ranked": [{"candidate_index": 1, "components": {"example": 0}, "definition": "An abbot is a man who is the leader of an abbey of monks or monastery.", "example_match": null, "example_tokens": null, "pos": "noun", "score": 0, "sense_index": 0}], "schema": "vocabcard.rank/v1", "scoring": {"band_dependent": [], "band_effects": ["edition_warning", "exclusion_eligibility", "content_eligibility"], "grade_signal": "none", "rules": {"content": "first_gloss_token_not_in_content_list", "example_match": ["exact", "inflected"], "example_tokens": [4, 18], "input_order": "pos asc, etymology_number asc, sense_index asc", "tokenizer": "unicode-alnum-casefold", "validity": "first_gloss_not_form_of_stub_or_name"}, "tables": {"aoa": "unavailable"}, "tie_break": "input_order", "weights": {"example": 10}}, "selected": {"candidate_index": 1, "components": {"example": 0}, "definition": "An abbot is a man who is the leader of an abbey of monks or monastery.", "example_match": null, "example_tokens": null, "margin": 0, "pos": "noun", "score": 0, "sense_index": 0, "tie": false}, "word": "abbot", "word_key": "abbot"}
```

***aahs*: refused, one line, no stdout.**

```console
$ uv run python plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py --fetch fetch-aahs.json --grade-band k-2
--- stdout ---
--- stderr ---
aahs: no candidate carries a definition (form_of 2); this entry is out of scope for a base-form common-word list
--- exit 1 ---
```

### Item 6 — the measured filter and content effect

The measurement imports the product's own modules, so it cannot drift from the build. Command:

```console
$ python3 ~/.hacf/vocabcard-hacf/data/proof/OPR.0.3.0.3/measure.py
words 53891
senses 73204
validity (precedence proper_noun > form_of > stub) {'valid': 37687, 'form_of': 32256, 'proper_noun': 3139, 'stub': 122} sum=73204
raw form_of matches (before precedence) 32277
dual-class form_of+proper_noun 21
  first five: ['bibles', 'books of mormon', 'canucks', 'catholics', 'classical manipuri']
content-flagged senses 482 category hits {'sexual': 454, 'sexual-violence': 32} hits=486
content-flagged words 413 of 53891
single-sense name words (outside the multi-sense denominator) 1994
multi-sense words 11877
validity refusals 3009 by class {'inflected': 2553, 'all_name': 366, 'base_form': 90}
  base-form words refused: ['allies', 'appealing', 'attracted', 'bearing', 'becoming', 'bibles', 'binding', 'blooming', 'casting', 'celebrated', 'closer', 'closing', 'coding', 'combs', 'comforted', 'comforting', 'commanding', 'conflicted', 'covering', 'crushing', 'cumming', 'damned', 'damning', 'deceiving', 'defined', 'designed', 'devastated', 'distorted', 'drew', 'elks', 'embarrassing', 'encouraging', 'exercised', 'fatigues', 'flooded', 'franks', 'giving', 'hiring', 'inspired', 'inspiring', 'insulted', 'isolating', 'jacks', 'jarring', 'johns', 'judges', 'lent', 'lesbos', 'lighting', 'listening', 'loaded', 'locked', 'mars', 'masters', 'motivating', 'numbers', 'packed', 'piers', 'polished', 'positioning', 'practiced', 'pressed', 'printing', 'prized', 'punishing', 'reasoned', 'rejected', 'rested', 'retiring', 'ruined', 'rushed', 'schmoe', 'scots', 'screening', 'seasoned', 'shakers', 'smashing', 'spoiled', 'staffing', 'stimulating', 'striking', 'tempered', 'tempering', 'timing', 'trading', 'trusted', 'trusting', 'weighting', 'welcoming', 'whispering']
content refusals at the school band 37  rankable there 8831
rankable words losing >=1 candidate to a flag 162
separation: ties 6982 unique 1886
margins {0: 7818, 10: 1050}  tops {0: 1603, 10: 7265}
example_match over picks {None: 1547, 'exact': 6683, 'inflected': 638}
match yet score 0 56 (window 55, unclean 1)
no match: no example 1390, example without headword 157
ties at top score 0 1432, of them no example 1255
match kinds over eligible candidates {None: 5110, 'exact': 15749, 'inflected': 2818}
eligible senses scoring 10 only through an inflection 2711
words strict only through the inflection rule 105
redirection picks outside the form-of family 57, of them the only eligible candidate 10
distinct tags 32; rows carrying an excluded tag 0
digest 43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323
```

The retired-score comparison, measuring the R-29 score over the same fetch chain and classifying
the candidate it would have picked with the shipped validity rule:

```console
$ python3 /tmp/vc_measure2/old_vs_new.py .cache/index.sqlite
old contract pick classes: {'definition': 8559, 'form_of': 2737, 'proper_noun': 502, 'stub': 79}
new contract pick classes: {'definition': 8868, 'refused': 3009}
words the old contract picked a non-definition for, now: {'refused': 3009, 'definition': 309}
refused words: 3009 of 11877
```

Every pick-level figure reproduces the slice exactly. **Two figures do not, and are reported rather
than adjusted** (see "Residue / caveats"): the refusal split and the wider-redirection residual.

### Item 7 — precedence and the refusal line

The unit in `tests/test_disambiguate.py` case 3 pins the dual-class `name` candidate at
`reasons: ["proper_noun"]` alone, and its four class counts sum to the fixture population (1
`form_of`, 1 `stub`, 2 `proper_noun`, 1 valid). Case 4 pins each refusal line, including the
all-`name` line:

```console
$ uv run pytest tests/test_disambiguate.py -v
============================= test session starts ==============================
platform darwin -- Python 3.12.14, pytest-9.2.0, pluggy-1.7.0 -- /Users/graypouponmustard/PROJECTS/VocabCard/.venv/bin/python
cachedir: .pytest_cache
rootdir: /Users/graypouponmustard/PROJECTS/VocabCard
configfile: pyproject.toml
collecting ... collected 17 items

tests/test_disambiguate.py::test_case_1_organism_beats_factory PASSED    [  5%]
tests/test_disambiguate.py::test_case_2_real_plant_shape_ties PASSED     [ 11%]
tests/test_disambiguate.py::test_case_3_validity_classes_and_precedence PASSED [ 17%]
tests/test_disambiguate.py::test_case_4_refusals_name_the_class PASSED   [ 23%]
tests/test_disambiguate.py::test_case_5_tag_exclusion_is_band_scoped PASSED [ 29%]
tests/test_disambiguate.py::test_case_6_tag_fallback_warns_and_ranks PASSED [ 35%]
tests/test_disambiguate.py::test_case_7_tie_break_is_input_order PASSED  [ 41%]
tests/test_disambiguate.py::test_case_8_determinism_and_reversal PASSED  [ 47%]
tests/test_disambiguate.py::test_case_9_edition_routing PASSED           [ 52%]
tests/test_disambiguate.py::test_case_10_preconditions PASSED            [ 58%]
tests/test_disambiguate.py::test_case_11_example_window_and_match PASSED [ 64%]
tests/test_disambiguate.py::test_case_12_tokenizer_equivalence PASSED    [ 70%]
tests/test_disambiguate.py::test_case_13_validity_and_inflection_units PASSED [ 76%]
tests/test_disambiguate.py::test_case_14_structural_determinism PASSED   [ 82%]
tests/test_disambiguate.py::test_case_15_content_floor_is_band_scoped PASSED [ 88%]
tests/test_disambiguate.py::test_case_16_content_refusal_and_override PASSED [ 94%]
tests/test_disambiguate.py::test_case_17_content_list_shape PASSED       [100%]

============================== 17 passed in 0.91s ==============================
```

### Item 8 — the content gate on the three measured picks

***johnson* at `k-2`: refused on the content path, category named, no document.**

```console
$ uv run python plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py --fetch fetch-johnson.json --grade-band k-2
--- stdout ---
--- stderr ---
johnson: no candidate carries an unflagged definition (content:sexual 1); this entry is out of scope for a school-band deck
--- exit 1 ---
```

***johnson* at `college`: candidate 2 selected, `content.applied: false` (the index is the simple edition, so the edition warning is expected and continues).**

```console
$ uv run python plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py --fetch fetch-johnson.json --grade-band college
--- stdout ---
{"candidate_count": 3, "content": {"applied": false, "list": "vocabcard.content-flags/v1", "list_sha256": "43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323", "matches": [], "override": {"applied": false, "candidates": []}}, "edition": {"actual": "simple-enwiktionary", "expected": "enwiktionary", "matches": false, "mismatched_candidates": []}, "excluded": [{"candidate_index": 0, "definition": "Johnson is a surname.", "pos": "name", "reasons": ["proper_noun"], "sense_index": 0, "tags": []}, {"candidate_index": 1, "definition": "Johnson is a male given name.", "pos": "name", "reasons": ["proper_noun"], "sense_index": 1, "tags": []}], "exclusion": {"applied": false, "fallback": false, "tags": []}, "grade_band": "college", "ranked": [{"candidate_index": 2, "components": {"example": 10}, "definition": "A johnson is another word for a penis.", "example_match": "exact", "example_tokens": 10, "pos": "noun", "score": 10, "sense_index": 0}], "schema": "vocabcard.rank/v1", "scoring": {"band_dependent": [], "band_effects": ["edition_warning", "exclusion_eligibility", "content_eligibility"], "grade_signal": "none", "rules": {"content": "first_gloss_token_not_in_content_list", "example_match": ["exact", "inflected"], "example_tokens": [4, 18], "input_order": "pos asc, etymology_number asc, sense_index asc", "tokenizer": "unicode-alnum-casefold", "validity": "first_gloss_not_form_of_stub_or_name"}, "tables": {"aoa": "unavailable"}, "tie_break": "input_order", "weights": {"example": 10}}, "selected": {"candidate_index": 2, "components": {"example": 10}, "definition": "A johnson is another word for a penis.", "example_match": "exact", "example_tokens": 10, "margin": 0, "pos": "noun", "score": 10, "sense_index": 0, "tie": false}, "word": "johnson", "word_key": "johnson"}
--- stderr ---
johnson: edition mismatch (expected enwiktionary, got simple-enwiktionary); continuing
--- exit 0 ---
```

The *johnson* `college` document:

```json
{"candidate_count": 3, "content": {"applied": false, "list": "vocabcard.content-flags/v1", "list_sha256": "43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323", "matches": [], "override": {"applied": false, "candidates": []}}, "edition": {"actual": "simple-enwiktionary", "expected": "enwiktionary", "matches": false, "mismatched_candidates": []}, "excluded": [{"candidate_index": 0, "definition": "Johnson is a surname.", "pos": "name", "reasons": ["proper_noun"], "sense_index": 0, "tags": []}, {"candidate_index": 1, "definition": "Johnson is a male given name.", "pos": "name", "reasons": ["proper_noun"], "sense_index": 1, "tags": []}], "exclusion": {"applied": false, "fallback": false, "tags": []}, "grade_band": "college", "ranked": [{"candidate_index": 2, "components": {"example": 10}, "definition": "A johnson is another word for a penis.", "example_match": "exact", "example_tokens": 10, "pos": "noun", "score": 10, "sense_index": 0}], "schema": "vocabcard.rank/v1", "scoring": {"band_dependent": [], "band_effects": ["edition_warning", "exclusion_eligibility", "content_eligibility"], "grade_signal": "none", "rules": {"content": "first_gloss_token_not_in_content_list", "example_match": ["exact", "inflected"], "example_tokens": [4, 18], "input_order": "pos asc, etymology_number asc, sense_index asc", "tokenizer": "unicode-alnum-casefold", "validity": "first_gloss_not_form_of_stub_or_name"}, "tables": {"aoa": "unavailable"}, "tie_break": "input_order", "weights": {"example": 10}}, "selected": {"candidate_index": 2, "components": {"example": 10}, "definition": "A johnson is another word for a penis.", "example_match": "exact", "example_tokens": 10, "margin": 0, "pos": "noun", "score": 10, "sense_index": 0, "tie": false}, "word": "johnson", "word_key": "johnson"}
```

***balls* at `k-2`: the flagged candidate is excluded and recorded; candidate 3 is selected.**

```console
$ uv run python plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py --fetch fetch-balls.json --grade-band k-2
--- stdout ---
{"candidate_count": 4, "content": {"applied": true, "list": "vocabcard.content-flags/v1", "list_sha256": "43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323", "matches": [{"candidate_index": 2, "categories": ["sexual"], "terms": ["testicles"]}], "override": {"applied": false, "candidates": []}}, "edition": {"actual": "simple-enwiktionary", "expected": "simple-enwiktionary", "matches": true, "mismatched_candidates": []}, "excluded": [{"candidate_index": 0, "definition": "Balls is a surname.", "pos": "name", "reasons": ["proper_noun"], "sense_index": 0, "tags": []}, {"candidate_index": 1, "definition": "The plural form of ball; more than one (kind of) ball.", "pos": "noun", "reasons": ["form_of"], "sense_index": 0, "tags": []}, {"candidate_index": 2, "definition": "Another word for the testicles.", "pos": "noun", "reasons": ["content:sexual"], "sense_index": 1, "tags": []}], "exclusion": {"applied": true, "fallback": false, "tags": ["archaic", "dialectal", "obsolete", "rare", "slang", "vulgar"]}, "grade_band": "k-2", "ranked": [{"candidate_index": 3, "components": {"example": 10}, "definition": "Another word for someone who is brave.", "example_match": "exact", "example_tokens": 13, "pos": "noun", "score": 10, "sense_index": 2}], "schema": "vocabcard.rank/v1", "scoring": {"band_dependent": [], "band_effects": ["edition_warning", "exclusion_eligibility", "content_eligibility"], "grade_signal": "none", "rules": {"content": "first_gloss_token_not_in_content_list", "example_match": ["exact", "inflected"], "example_tokens": [4, 18], "input_order": "pos asc, etymology_number asc, sense_index asc", "tokenizer": "unicode-alnum-casefold", "validity": "first_gloss_not_form_of_stub_or_name"}, "tables": {"aoa": "unavailable"}, "tie_break": "input_order", "weights": {"example": 10}}, "selected": {"candidate_index": 3, "components": {"example": 10}, "definition": "Another word for someone who is brave.", "example_match": "exact", "example_tokens": 13, "margin": 0, "pos": "noun", "score": 10, "sense_index": 2, "tie": false}, "word": "balls", "word_key": "balls"}
--- stderr ---
--- exit 0 ---
```

The *balls* rank document:

```json
{"candidate_count": 4, "content": {"applied": true, "list": "vocabcard.content-flags/v1", "list_sha256": "43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323", "matches": [{"candidate_index": 2, "categories": ["sexual"], "terms": ["testicles"]}], "override": {"applied": false, "candidates": []}}, "edition": {"actual": "simple-enwiktionary", "expected": "simple-enwiktionary", "matches": true, "mismatched_candidates": []}, "excluded": [{"candidate_index": 0, "definition": "Balls is a surname.", "pos": "name", "reasons": ["proper_noun"], "sense_index": 0, "tags": []}, {"candidate_index": 1, "definition": "The plural form of ball; more than one (kind of) ball.", "pos": "noun", "reasons": ["form_of"], "sense_index": 0, "tags": []}, {"candidate_index": 2, "definition": "Another word for the testicles.", "pos": "noun", "reasons": ["content:sexual"], "sense_index": 1, "tags": []}], "exclusion": {"applied": true, "fallback": false, "tags": ["archaic", "dialectal", "obsolete", "rare", "slang", "vulgar"]}, "grade_band": "k-2", "ranked": [{"candidate_index": 3, "components": {"example": 10}, "definition": "Another word for someone who is brave.", "example_match": "exact", "example_tokens": 13, "pos": "noun", "score": 10, "sense_index": 2}], "schema": "vocabcard.rank/v1", "scoring": {"band_dependent": [], "band_effects": ["edition_warning", "exclusion_eligibility", "content_eligibility"], "grade_signal": "none", "rules": {"content": "first_gloss_token_not_in_content_list", "example_match": ["exact", "inflected"], "example_tokens": [4, 18], "input_order": "pos asc, etymology_number asc, sense_index asc", "tokenizer": "unicode-alnum-casefold", "validity": "first_gloss_not_form_of_stub_or_name"}, "tables": {"aoa": "unavailable"}, "tie_break": "input_order", "weights": {"example": 10}}, "selected": {"candidate_index": 3, "components": {"example": 10}, "definition": "Another word for someone who is brave.", "example_match": "exact", "example_tokens": 13, "margin": 0, "pos": "noun", "score": 10, "sense_index": 2, "tie": false}, "word": "balls", "word_key": "balls"}
```

***bob* at `k-2`: candidate 0 is excluded and recorded; a tied top of 1, 2, 5 remains.**

```console
$ uv run python plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py --fetch fetch-bob.json --grade-band k-2
--- stdout ---
{"candidate_count": 6, "content": {"applied": true, "list": "vocabcard.content-flags/v1", "list_sha256": "43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323", "matches": [{"candidate_index": 0, "categories": ["sexual"], "terms": ["vibrator"]}], "override": {"applied": false, "candidates": []}}, "edition": {"actual": "simple-enwiktionary", "expected": "simple-enwiktionary", "matches": true, "mismatched_candidates": []}, "excluded": [{"candidate_index": 0, "definition": "A short way of saying \"battery-operated boyfriend\"; slang for a vibrator.", "pos": "abbrev", "reasons": ["content:sexual"], "sense_index": 0, "tags": []}, {"candidate_index": 3, "definition": "Bob is a male given name. It is usually short for Robert.", "pos": "name", "reasons": ["proper_noun"], "sense_index": 0, "tags": []}, {"candidate_index": 4, "definition": "In cryptography and physics, Bob is sometimes used as the name for the person or system that receives a message from another person or system, which is usually known as Alice.", "pos": "name", "reasons": ["proper_noun"], "sense_index": 1, "tags": []}], "exclusion": {"applied": true, "fallback": false, "tags": ["archaic", "dialectal", "obsolete", "rare", "slang", "vulgar"]}, "grade_band": "k-2", "ranked": [{"candidate_index": 1, "components": {"example": 10}, "definition": "A short way of saying \"back-of-the-book\"; refers to stamps in a catalog that are not used on mail and are displayed near the end of a catalog.", "example_match": "exact", "example_tokens": 15, "pos": "abbrev", "score": 10, "sense_index": 1}, {"candidate_index": 2, "components": {"example": 10}, "definition": "A short way of saying \"bottom of basket\", often used as a reminder to empty shopping carts.", "example_match": "exact", "example_tokens": 5, "pos": "abbrev", "score": 10, "sense_index": 2}, {"candidate_index": 5, "components": {"example": 10}, "definition": "If something bobs, it moves up and down at a steady speed.", "example_match": "inflected", "example_tokens": 10, "pos": "verb", "score": 10, "sense_index": 0}], "schema": "vocabcard.rank/v1", "scoring": {"band_dependent": [], "band_effects": ["edition_warning", "exclusion_eligibility", "content_eligibility"], "grade_signal": "none", "rules": {"content": "first_gloss_token_not_in_content_list", "example_match": ["exact", "inflected"], "example_tokens": [4, 18], "input_order": "pos asc, etymology_number asc, sense_index asc", "tokenizer": "unicode-alnum-casefold", "validity": "first_gloss_not_form_of_stub_or_name"}, "tables": {"aoa": "unavailable"}, "tie_break": "input_order", "weights": {"example": 10}}, "selected": {"candidate_index": 1, "components": {"example": 10}, "definition": "A short way of saying \"back-of-the-book\"; refers to stamps in a catalog that are not used on mail and are displayed near the end of a catalog.", "example_match": "exact", "example_tokens": 15, "margin": 0, "pos": "abbrev", "score": 10, "sense_index": 1, "tie": true}, "word": "bob", "word_key": "bob"}
--- stderr ---
bob: top score 10 ties candidates 1, 2, 5
--- exit 0 ---
```

The *bob* rank document:

```json
{"candidate_count": 6, "content": {"applied": true, "list": "vocabcard.content-flags/v1", "list_sha256": "43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323", "matches": [{"candidate_index": 0, "categories": ["sexual"], "terms": ["vibrator"]}], "override": {"applied": false, "candidates": []}}, "edition": {"actual": "simple-enwiktionary", "expected": "simple-enwiktionary", "matches": true, "mismatched_candidates": []}, "excluded": [{"candidate_index": 0, "definition": "A short way of saying \"battery-operated boyfriend\"; slang for a vibrator.", "pos": "abbrev", "reasons": ["content:sexual"], "sense_index": 0, "tags": []}, {"candidate_index": 3, "definition": "Bob is a male given name. It is usually short for Robert.", "pos": "name", "reasons": ["proper_noun"], "sense_index": 0, "tags": []}, {"candidate_index": 4, "definition": "In cryptography and physics, Bob is sometimes used as the name for the person or system that receives a message from another person or system, which is usually known as Alice.", "pos": "name", "reasons": ["proper_noun"], "sense_index": 1, "tags": []}], "exclusion": {"applied": true, "fallback": false, "tags": ["archaic", "dialectal", "obsolete", "rare", "slang", "vulgar"]}, "grade_band": "k-2", "ranked": [{"candidate_index": 1, "components": {"example": 10}, "definition": "A short way of saying \"back-of-the-book\"; refers to stamps in a catalog that are not used on mail and are displayed near the end of a catalog.", "example_match": "exact", "example_tokens": 15, "pos": "abbrev", "score": 10, "sense_index": 1}, {"candidate_index": 2, "components": {"example": 10}, "definition": "A short way of saying \"bottom of basket\", often used as a reminder to empty shopping carts.", "example_match": "exact", "example_tokens": 5, "pos": "abbrev", "score": 10, "sense_index": 2}, {"candidate_index": 5, "components": {"example": 10}, "definition": "If something bobs, it moves up and down at a steady speed.", "example_match": "inflected", "example_tokens": 10, "pos": "verb", "score": 10, "sense_index": 0}], "schema": "vocabcard.rank/v1", "scoring": {"band_dependent": [], "band_effects": ["edition_warning", "exclusion_eligibility", "content_eligibility"], "grade_signal": "none", "rules": {"content": "first_gloss_token_not_in_content_list", "example_match": ["exact", "inflected"], "example_tokens": [4, 18], "input_order": "pos asc, etymology_number asc, sense_index asc", "tokenizer": "unicode-alnum-casefold", "validity": "first_gloss_not_form_of_stub_or_name"}, "tables": {"aoa": "unavailable"}, "tie_break": "input_order", "weights": {"example": 10}}, "selected": {"candidate_index": 1, "components": {"example": 10}, "definition": "A short way of saying \"back-of-the-book\"; refers to stamps in a catalog that are not used on mail and are displayed near the end of a catalog.", "example_match": "exact", "example_tokens": 15, "margin": 0, "pos": "abbrev", "score": 10, "sense_index": 1, "tie": true}, "word": "bob", "word_key": "bob"}
```

### Item 9 — the operator override

***johnson* at `k-2` with `--allow-flagged 2`: candidate 2 selected, the match kept, the override recorded.**

```console
$ uv run python plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py --fetch fetch-johnson.json --grade-band k-2 --allow-flagged 2
--- stdout ---
{"candidate_count": 3, "content": {"applied": true, "list": "vocabcard.content-flags/v1", "list_sha256": "43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323", "matches": [{"candidate_index": 2, "categories": ["sexual"], "terms": ["penis"]}], "override": {"applied": true, "candidates": [2]}}, "edition": {"actual": "simple-enwiktionary", "expected": "simple-enwiktionary", "matches": true, "mismatched_candidates": []}, "excluded": [{"candidate_index": 0, "definition": "Johnson is a surname.", "pos": "name", "reasons": ["proper_noun"], "sense_index": 0, "tags": []}, {"candidate_index": 1, "definition": "Johnson is a male given name.", "pos": "name", "reasons": ["proper_noun"], "sense_index": 1, "tags": []}], "exclusion": {"applied": true, "fallback": false, "tags": ["archaic", "dialectal", "obsolete", "rare", "slang", "vulgar"]}, "grade_band": "k-2", "ranked": [{"candidate_index": 2, "components": {"example": 10}, "definition": "A johnson is another word for a penis.", "example_match": "exact", "example_tokens": 10, "pos": "noun", "score": 10, "sense_index": 0}], "schema": "vocabcard.rank/v1", "scoring": {"band_dependent": [], "band_effects": ["edition_warning", "exclusion_eligibility", "content_eligibility"], "grade_signal": "none", "rules": {"content": "first_gloss_token_not_in_content_list", "example_match": ["exact", "inflected"], "example_tokens": [4, 18], "input_order": "pos asc, etymology_number asc, sense_index asc", "tokenizer": "unicode-alnum-casefold", "validity": "first_gloss_not_form_of_stub_or_name"}, "tables": {"aoa": "unavailable"}, "tie_break": "input_order", "weights": {"example": 10}}, "selected": {"candidate_index": 2, "components": {"example": 10}, "definition": "A johnson is another word for a penis.", "example_match": "exact", "example_tokens": 10, "margin": 0, "pos": "noun", "score": 10, "sense_index": 0, "tie": false}, "word": "johnson", "word_key": "johnson"}
--- stderr ---
johnson: content override allowed candidate 2 (content:sexual)
--- exit 0 ---
```

The document:

```json
{"candidate_count": 3, "content": {"applied": true, "list": "vocabcard.content-flags/v1", "list_sha256": "43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323", "matches": [{"candidate_index": 2, "categories": ["sexual"], "terms": ["penis"]}], "override": {"applied": true, "candidates": [2]}}, "edition": {"actual": "simple-enwiktionary", "expected": "simple-enwiktionary", "matches": true, "mismatched_candidates": []}, "excluded": [{"candidate_index": 0, "definition": "Johnson is a surname.", "pos": "name", "reasons": ["proper_noun"], "sense_index": 0, "tags": []}, {"candidate_index": 1, "definition": "Johnson is a male given name.", "pos": "name", "reasons": ["proper_noun"], "sense_index": 1, "tags": []}], "exclusion": {"applied": true, "fallback": false, "tags": ["archaic", "dialectal", "obsolete", "rare", "slang", "vulgar"]}, "grade_band": "k-2", "ranked": [{"candidate_index": 2, "components": {"example": 10}, "definition": "A johnson is another word for a penis.", "example_match": "exact", "example_tokens": 10, "pos": "noun", "score": 10, "sense_index": 0}], "schema": "vocabcard.rank/v1", "scoring": {"band_dependent": [], "band_effects": ["edition_warning", "exclusion_eligibility", "content_eligibility"], "grade_signal": "none", "rules": {"content": "first_gloss_token_not_in_content_list", "example_match": ["exact", "inflected"], "example_tokens": [4, 18], "input_order": "pos asc, etymology_number asc, sense_index asc", "tokenizer": "unicode-alnum-casefold", "validity": "first_gloss_not_form_of_stub_or_name"}, "tables": {"aoa": "unavailable"}, "tie_break": "input_order", "weights": {"example": 10}}, "selected": {"candidate_index": 2, "components": {"example": 10}, "definition": "A johnson is another word for a penis.", "example_match": "exact", "example_tokens": 10, "margin": 0, "pos": "noun", "score": 10, "sense_index": 0, "tie": false}, "word": "johnson", "word_key": "johnson"}
```

**A candidate the list did not flag: exit 2, one line, no stdout.**

```console
$ uv run python plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py --fetch fetch-johnson.json --grade-band k-2 --allow-flagged 1
--- stdout ---
--- stderr ---
disambiguate.py: --allow-flagged 1: the content rule did not flag it
--- exit 2 ---
```

**The flag under `college`: exit 2, one line, no stdout.**

```console
$ uv run python plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py --fetch fetch-johnson.json --grade-band college --allow-flagged 2
--- stdout ---
--- stderr ---
johnson: edition mismatch (expected enwiktionary, got simple-enwiktionary); continuing
disambiguate.py: --allow-flagged does not apply to the college band
--- exit 2 ---
```

### Item 10 — the content list's shape

```console
$ uv run python - content_flags.txt   # sha256 and entry count
43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323
63
```

The digest equals every rank document's `content.list_sha256`. Case 17 of the suite parses the
committed file to 63 entries (52 + 11 categories), sorted and unique with every term one casefolded
token, and drives each loader failure (missing, invalid UTF-8, duplicate, out of order, malformed,
two tokens) to exit 1 with one line and no stdout, naming the file and line.

### Item 12 — the measured separation and inflection effect

The figures are the `measure.out` block of Item 6 and reproduce the slice exactly: 1,886 unique /
6,982 tied; margins `{0: 7818, 10: 1050}`; tops `{0: 1603, 10: 7265}`; over picks `{exact:
6683, inflected: 638, None: 1547}`; 56 match and score 0 (55 window, 1 unclean); 1,547 unmatched =
1,390 with no example + 157 with an example that lacks the headword; 1,432 top-0 ties, 1,255 with no
example; 2,711 eligible senses gain the 10 only through an inflection and 105 words become strict.
Match kinds over eligible candidates are 15,749 `exact` and 2,818 `inflected` — **15,749 against the
slice's 15,746**, recorded in Residue.

### Item 13 — `example_match` survives a failed window

Case 11 of the suite runs nine candidates in one document and pins each: 3 tokens → score 0,
`exact`, `example_tokens: 3`; 4 and 18 → 10; 19 and 20 → score 0, `exact`, 19/20; `Plant` → 10,
`exact`; a leading space and a control character → score 0 with the match and token count still
recorded; a token that is no form of the headword → score 0, `example_match: null`. The suite's
output names all seventeen cases:

```console
$ uv run pytest tests/test_disambiguate.py -v
============================= test session starts ==============================
platform darwin -- Python 3.12.14, pytest-9.2.0, pluggy-1.7.0 -- /Users/graypouponmustard/PROJECTS/VocabCard/.venv/bin/python
cachedir: .pytest_cache
rootdir: /Users/graypouponmustard/PROJECTS/VocabCard
configfile: pyproject.toml
collecting ... collected 17 items

tests/test_disambiguate.py::test_case_1_organism_beats_factory PASSED    [  5%]
tests/test_disambiguate.py::test_case_2_real_plant_shape_ties PASSED     [ 11%]
tests/test_disambiguate.py::test_case_3_validity_classes_and_precedence PASSED [ 17%]
tests/test_disambiguate.py::test_case_4_refusals_name_the_class PASSED   [ 23%]
tests/test_disambiguate.py::test_case_5_tag_exclusion_is_band_scoped PASSED [ 29%]
tests/test_disambiguate.py::test_case_6_tag_fallback_warns_and_ranks PASSED [ 35%]
tests/test_disambiguate.py::test_case_7_tie_break_is_input_order PASSED  [ 41%]
tests/test_disambiguate.py::test_case_8_determinism_and_reversal PASSED  [ 47%]
tests/test_disambiguate.py::test_case_9_edition_routing PASSED           [ 52%]
tests/test_disambiguate.py::test_case_10_preconditions PASSED            [ 58%]
tests/test_disambiguate.py::test_case_11_example_window_and_match PASSED [ 64%]
tests/test_disambiguate.py::test_case_12_tokenizer_equivalence PASSED    [ 70%]
tests/test_disambiguate.py::test_case_13_validity_and_inflection_units PASSED [ 76%]
tests/test_disambiguate.py::test_case_14_structural_determinism PASSED   [ 82%]
tests/test_disambiguate.py::test_case_15_content_floor_is_band_scoped PASSED [ 88%]
tests/test_disambiguate.py::test_case_16_content_refusal_and_override PASSED [ 94%]
tests/test_disambiguate.py::test_case_17_content_list_shape PASSED       [100%]

============================== 17 passed in 0.91s ==============================

```

### Item 15 — determinism and the two interpreters

- `plant-k2` stdout sha256 `34d4995a43d3e341523009811d2054e2f0d5c27ada65016acc9792015f9bdd7f` / stderr sha256 `97bbf86fb7264d20208b4d5666856a258b2eae289ee1fb168fcc3a366ff17d93`
- `plant-k2-second` stdout sha256 `34d4995a43d3e341523009811d2054e2f0d5c27ada65016acc9792015f9bdd7f` / stderr sha256 `97bbf86fb7264d20208b4d5666856a258b2eae289ee1fb168fcc3a366ff17d93`
- `plant-k2-keyreordered` stdout sha256 `34d4995a43d3e341523009811d2054e2f0d5c27ada65016acc9792015f9bdd7f` / stderr sha256 `97bbf86fb7264d20208b4d5666856a258b2eae289ee1fb168fcc3a366ff17d93`
- `plant-k2-py310` stdout sha256 `34d4995a43d3e341523009811d2054e2f0d5c27ada65016acc9792015f9bdd7f` / stderr sha256 `6e514f98d0e7dd7a6fa9426636db782638c9c68b36988a775018aba44288277b`
- `plant-k2-py312` stdout sha256 `34d4995a43d3e341523009811d2054e2f0d5c27ada65016acc9792015f9bdd7f` / stderr sha256 `ee4a9b30028d276a1cc2c38e42f46e3d1774e70315fcfd1ffae25f7caa11563b`

The 3.10 and 3.12 stderr digests differ only because `uv run --python` prints its own environment
banner to stderr; the product's line is byte-identical, shown by `plant-k2-py310.err` ending in
`plant: top score 10 ties candidates 0, 1, 2`. The stdout digests are equal across both
interpreters, which is the property the contract measures.

### Item 18 — the edition routing transcript

Case 9 of the suite covers it: a full-edition document under `k-2` exits 0 with
`edition.matches: false` and one stderr line; `--strict-edition` exits 1 with no stdout; a document
whose second candidate carries a different edition reports `mismatched_candidates: [1]` under
`6-8`. The *johnson* college run in Item 8 shows the same warning on a real document.

### Item 19 — the measured tag vocabulary

The `measure.out` block of Item 6 ends with `distinct tags 32; rows carrying an excluded tag 0`.
The six-tag rule is inert on this index, as the mission's N-01 says; it is kept because it is
correct for a full-edition index and costs five lines.

## Artifacts

None yet. The C1 artifact under `proof/` is written by `/hyper-audit` with `hyper_spec.py proof`;
this file carries the builder's transcripts, which are not C1 artifacts.
- proof/03-qa.md - qa PASS: 17 slice tests and the 174-test suite pass; the real plant, abide, abbot, aahs, johnson, balls and bob runs reproduce the contract, and every measured population figure reproduces except three slice-prose counts (F1-F3) routed to a replan

## Residue / caveats

- **The refusal split does not reproduce.** The slice says 366 all-`name`, 2,633 inflected
  headwords, 10 base-form words. Under the shipped filter the split is **366 all-`name`, 2,553
  all-`form_of`, 90 mixed** (a mix of `name` and `form_of`, e.g. the named words with both a
  surname and an inflected-verb sense). Seven of the slice's ten named base-form words (`are`,
  `did`, `got`, `had`, `shrunk`, `swung`, `were`) are now `form_of`: item 5's third pattern is
  prefix-anchored and their glosses open "A form of the verb be used…", so the filter recognises
  them. The 10 was measured before that anchoring was settled; the published split is a labelling
  the tree cannot reproduce. This is a measurement narrative in the slice, not a behaviour defect.
- **The wider-redirection residual does not reproduce.** The prose rule from P2-01 (contraction /
  short form / shortening / shortened form / another word for / another way of / symbol for /
  abbreviation of|for / `X is short for` / `X is another word for`) plus the report's own examples
  measures **57 picks, 10 of them the only eligible candidate**; the slice says 75 and 19. The
  exact family the pass-2 measurement used is not recorded in the tree, so 75 cannot be reproduced
  from the repository. Every pick-level histogram does reproduce, so the difference is the family
  rule, not the contract.
- **`example_match` over eligible candidates is 15,749 `exact`**, three above the slice's 15,746;
  the `inflected` count (2,818) is exact. The three come from recording the bare token match on
  examples outside the window, which item 11 requires; pick-level counts are unchanged.
- **`scoring.band_effects` order.** Item 12 lists
  `["edition_warning", "exclusion_eligibility", "content_eligibility"]`; the §5.4 sample sorts the
  same three. The build follows item 12's explicit list order. The sample document is stale prose.
- Evidence files — the fetched documents, reversed and key-reordered copies, every captured
  stream and exit code, `measure.py`, `diagnose.py`, `run-proof.sh` and the interpreter runs — live
  at `~/.hacf/vocabcard-hacf/data/proof/OPR.0.3.0.3/`, outside the repository. The rank documents
  are pasted above so the audit does not need them.
- The ledger's `reuse_licensing` node is dirty because a parallel seat's v0.4.0 fonts commit
  (`5dd9a46`) lands between `Start` and this build and changes `REUSE.toml`; no file this slice
  touched maps to it. `sense_ranker` is the node this slice registers.
