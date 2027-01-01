---
slice: OPR.0.5.0.8
candidate_sha: da825bff79bdd9bf3705488e48342e61f19c1429
artifact_type: qa
verdict: PASS
money_evidence: "The walk verbatim: three k-2 words — one of them the placeholder —
  through new → fetch → draft → review → render on the staged index, every command
  and exit code recorded, landing on pass=true max_overflow_px=0
  colophon_clearance_in=0.3255, then the dark, over-long, print-block and re-seal
  refusals and an empty git diff over scripts/schemas/templates."
---

# OPR.0.5.0.8 — the chain walk, verbatim

The transcript of the v0.5.0 chain walked end to end on the real index
(`.cache/index.sqlite`, built from the staged dump `simple-extract.jsonl.gz`,
sha256 `79afd871e342db3b87c3f2044ed21efa312e4c4ee006814b57c4cf4536ef70a1`).

Every block below is one executed command and its own output: `$ ...` is the
command, `--- stdout ---` and `--- stderr ---` are the streams as captured, and
`--- rc=N ---` is the process's exit code. The runner is
`~/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/walk.sh`, re-runnable against this
commit; it is the generator, not a hand copy.

## Step 0 — the intake's two files (vocab-new: no script runs)
```text
words.txt:
apple
river
beaver

header-only.yaml (the deck vocab-new writes; 12 header values, cards: []):
grade_band: k-2
title: "River and Forest Words"
description: ""
print:
  page_size: letter
  grid: 2x2
  cards_per_page: 4
  type_scale: extra-large
  theme: color
source_policy:
  primary_wordlist: user-supplied
  license: CC-BY-SA-4.0
  dictionary_source: Wiktionary (kaikki.org Wiktextract)
  allow_agent_draft_examples: true
cards: []
```

## Step 1 — vocab-new's deck is not yet admissible
$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/validate.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/header-only.yaml
--- stderr ---
cards: [] should be non-empty
--- rc=1 ---

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/lint.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/header-only.yaml
--- stderr ---
(empty)
--- rc=0 ---

## Step 2 — vocab-fetch: three words, fetch then rank
$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py --word apple --db .cache/index.sqlite
--- stdout ---
{"candidates": [{"definition": {"attribution": "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org", "dump_date": "2026-12-31", "license": "CC-BY-SA-4.0", "source": "kaikki.org Wiktextract (simple-enwiktionary)", "text": "An apple is a sweet, red, yellow or green fruit.", "url": "https://en.wiktionary.org/wiki/apple"}, "dump_sense_index": null, "edition": "simple-enwiktionary", "etymology_number": null, "example": {"attribution": "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org", "id": null, "license": "CC-BY-SA-4.0", "modifications": "", "modified": false, "source": "wiktionary", "text": "I gave my teacher an apple."}, "glosses": ["An apple is a sweet, red, yellow or green fruit."], "needs_agent_draft": false, "pos": "noun", "sense_index": 0, "tags": [], "word": "apple", "word_display": "apple", "word_key": "apple"}, {"definition": {"attribution": "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org", "dump_date": "2026-12-31", "license": "CC-BY-SA-4.0", "source": "kaikki.org Wiktextract (simple-enwiktionary)", "text": "Big Apple is a name for New York City.", "url": "https://en.wiktionary.org/wiki/apple"}, "dump_sense_index": null, "edition": "simple-enwiktionary", "etymology_number": null, "example": {"attribution": "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org", "id": null, "license": "CC-BY-SA-4.0", "modifications": "", "modified": false, "source": "wiktionary", "text": "I went to the Big Apple."}, "glosses": ["Big Apple is a name for New York City."], "needs_agent_draft": false, "pos": "noun", "sense_index": 1, "tags": [], "word": "apple", "word_display": "apple", "word_key": "apple"}], "found": true, "index": {"dump_date": "2026-12-31", "edition": "simple-enwiktionary", "path": ".cache/index.sqlite"}, "schema": "vocabcard.fetch/v1", "sources": [{"attribution": "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org", "bytes": 4726754, "edition": "simple-enwiktionary", "license": "CC-BY-SA-4.0", "sha256": "79afd871e342db3b87c3f2044ed21efa312e4c4ee006814b57c4cf4536ef70a1", "source": "kaikki", "version": "2026-12-31"}, {"attribution": "Open English WordNet team and Princeton WordNet (CC BY 4.0; Princeton WordNet data under the WordNet License)", "bytes": 9392609, "edition": null, "license": "CC-BY-4.0", "sha256": "126d271824ccfb57a991bbdfdf4d73b2662bda54b461a010b1aed83eb2a04597", "source": "oewn", "version": "2026"}, {"attribution": "Tatoeba contributors (CC0 1.0, courtesy credit)", "bytes": 7964014, "edition": null, "license": "CC0-1.0", "sha256": "e3d9c1a27edafe352f4692ec3c58802b09723aaf7585b952f5e3582c6b15e2a9", "source": "tatoeba", "version": "tatoeba-2026-12-31"}], "word": "apple", "word_key": "apple"}
--- stderr ---
(empty)
--- rc=0 ---

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py --fetch /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/fetch-apple.json --grade-band k-2
--- stdout ---
{"candidate_count": 2, "content": {"applied": true, "list": "vocabcard.content-flags/v1", "list_sha256": "43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323", "matches": [], "override": {"applied": false, "candidates": []}}, "edition": {"actual": "simple-enwiktionary", "expected": "simple-enwiktionary", "matches": true, "mismatched_candidates": []}, "excluded": [], "exclusion": {"applied": true, "fallback": false, "tags": ["archaic", "dialectal", "obsolete", "rare", "slang", "vulgar"]}, "grade_band": "k-2", "ranked": [{"candidate_index": 0, "components": {"example": 10}, "definition": "An apple is a sweet, red, yellow or green fruit.", "example_match": "exact", "example_tokens": 6, "pos": "noun", "score": 10, "sense_index": 0}, {"candidate_index": 1, "components": {"example": 10}, "definition": "Big Apple is a name for New York City.", "example_match": "exact", "example_tokens": 6, "pos": "noun", "score": 10, "sense_index": 1}], "schema": "vocabcard.rank/v1", "scoring": {"band_dependent": [], "band_effects": ["edition_warning", "exclusion_eligibility", "content_eligibility"], "grade_signal": "none", "rules": {"content": "first_gloss_token_not_in_content_list", "example_match": ["exact", "inflected"], "example_tokens": [4, 18], "input_order": "pos asc, etymology_number asc, sense_index asc", "tokenizer": "unicode-alnum-casefold", "validity": "first_gloss_not_form_of_stub_or_name"}, "tables": {"aoa": "unavailable"}, "tie_break": "input_order", "weights": {"example": 10}}, "selected": {"candidate_index": 0, "components": {"example": 10}, "definition": "An apple is a sweet, red, yellow or green fruit.", "example_match": "exact", "example_tokens": 6, "margin": 0, "pos": "noun", "score": 10, "sense_index": 0, "tie": true}, "word": "apple", "word_key": "apple"}
--- stderr ---
apple: top score 10 ties candidates 0, 1
--- rc=0 ---

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py --word river --db .cache/index.sqlite
--- stdout ---
{"candidates": [{"definition": {"attribution": "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org", "dump_date": "2026-12-31", "license": "CC-BY-SA-4.0", "source": "kaikki.org Wiktextract (simple-enwiktionary)", "text": "A channel of water.", "url": "https://en.wiktionary.org/wiki/river"}, "dump_sense_index": null, "edition": "simple-enwiktionary", "etymology_number": null, "example": {"attribution": "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org", "id": null, "license": "CC-BY-SA-4.0", "modifications": "", "modified": false, "source": "wiktionary", "text": "We go swimming in the river."}, "glosses": ["A channel of water."], "needs_agent_draft": false, "pos": "noun", "sense_index": 0, "tags": [], "word": "river", "word_display": "river", "word_key": "river"}, {"definition": {"attribution": "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org", "dump_date": "2026-12-31", "license": "CC-BY-SA-4.0", "source": "kaikki.org Wiktextract (simple-enwiktionary)", "text": "A lot of something.", "url": "https://en.wiktionary.org/wiki/river"}, "dump_sense_index": null, "edition": "simple-enwiktionary", "etymology_number": null, "example": {"attribution": "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org", "id": null, "license": "CC-BY-SA-4.0", "modifications": "", "modified": false, "source": "wiktionary", "text": "He won a river of votes."}, "glosses": ["A lot of something."], "needs_agent_draft": false, "pos": "noun", "sense_index": 1, "tags": [], "word": "river", "word_display": "river", "word_key": "river"}], "found": true, "index": {"dump_date": "2026-12-31", "edition": "simple-enwiktionary", "path": ".cache/index.sqlite"}, "schema": "vocabcard.fetch/v1", "sources": [{"attribution": "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org", "bytes": 4726754, "edition": "simple-enwiktionary", "license": "CC-BY-SA-4.0", "sha256": "79afd871e342db3b87c3f2044ed21efa312e4c4ee006814b57c4cf4536ef70a1", "source": "kaikki", "version": "2026-12-31"}, {"attribution": "Open English WordNet team and Princeton WordNet (CC BY 4.0; Princeton WordNet data under the WordNet License)", "bytes": 9392609, "edition": null, "license": "CC-BY-4.0", "sha256": "126d271824ccfb57a991bbdfdf4d73b2662bda54b461a010b1aed83eb2a04597", "source": "oewn", "version": "2026"}, {"attribution": "Tatoeba contributors (CC0 1.0, courtesy credit)", "bytes": 7964014, "edition": null, "license": "CC0-1.0", "sha256": "e3d9c1a27edafe352f4692ec3c58802b09723aaf7585b952f5e3582c6b15e2a9", "source": "tatoeba", "version": "tatoeba-2026-12-31"}], "word": "river", "word_key": "river"}
--- stderr ---
(empty)
--- rc=0 ---

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py --fetch /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/fetch-river.json --grade-band k-2
--- stdout ---
{"candidate_count": 2, "content": {"applied": true, "list": "vocabcard.content-flags/v1", "list_sha256": "43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323", "matches": [], "override": {"applied": false, "candidates": []}}, "edition": {"actual": "simple-enwiktionary", "expected": "simple-enwiktionary", "matches": true, "mismatched_candidates": []}, "excluded": [], "exclusion": {"applied": true, "fallback": false, "tags": ["archaic", "dialectal", "obsolete", "rare", "slang", "vulgar"]}, "grade_band": "k-2", "ranked": [{"candidate_index": 0, "components": {"example": 10}, "definition": "A channel of water.", "example_match": "exact", "example_tokens": 6, "pos": "noun", "score": 10, "sense_index": 0}, {"candidate_index": 1, "components": {"example": 10}, "definition": "A lot of something.", "example_match": "exact", "example_tokens": 6, "pos": "noun", "score": 10, "sense_index": 1}], "schema": "vocabcard.rank/v1", "scoring": {"band_dependent": [], "band_effects": ["edition_warning", "exclusion_eligibility", "content_eligibility"], "grade_signal": "none", "rules": {"content": "first_gloss_token_not_in_content_list", "example_match": ["exact", "inflected"], "example_tokens": [4, 18], "input_order": "pos asc, etymology_number asc, sense_index asc", "tokenizer": "unicode-alnum-casefold", "validity": "first_gloss_not_form_of_stub_or_name"}, "tables": {"aoa": "unavailable"}, "tie_break": "input_order", "weights": {"example": 10}}, "selected": {"candidate_index": 0, "components": {"example": 10}, "definition": "A channel of water.", "example_match": "exact", "example_tokens": 6, "margin": 0, "pos": "noun", "score": 10, "sense_index": 0, "tie": true}, "word": "river", "word_key": "river"}
--- stderr ---
river: top score 10 ties candidates 0, 1
--- rc=0 ---

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py --word beaver --db .cache/index.sqlite
--- stdout ---
{"candidates": [{"definition": {"attribution": "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org", "dump_date": "2026-12-31", "license": "CC-BY-SA-4.0", "source": "kaikki.org Wiktextract (simple-enwiktionary)", "text": "A beaver is an animal that lives near water and has a wide flat tail and webbed feet.", "url": "https://en.wiktionary.org/wiki/beaver"}, "dump_sense_index": null, "edition": "simple-enwiktionary", "etymology_number": null, "example": null, "glosses": ["A beaver is an animal that lives near water and has a wide flat tail and webbed feet."], "needs_agent_draft": true, "pos": "noun", "sense_index": 0, "tags": [], "word": "beaver", "word_display": "beaver", "word_key": "beaver"}, {"definition": {"attribution": "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org", "dump_date": "2026-12-31", "license": "CC-BY-SA-4.0", "source": "kaikki.org Wiktextract (simple-enwiktionary)", "text": "A vagina.", "url": "https://en.wiktionary.org/wiki/beaver"}, "dump_sense_index": null, "edition": "simple-enwiktionary", "etymology_number": null, "example": null, "glosses": ["A vagina."], "needs_agent_draft": true, "pos": "noun", "sense_index": 1, "tags": [], "word": "beaver", "word_display": "beaver", "word_key": "beaver"}], "found": true, "index": {"dump_date": "2026-12-31", "edition": "simple-enwiktionary", "path": ".cache/index.sqlite"}, "schema": "vocabcard.fetch/v1", "sources": [{"attribution": "Wiktionary contributors (CC BY-SA 4.0), extracted by kaikki.org", "bytes": 4726754, "edition": "simple-enwiktionary", "license": "CC-BY-SA-4.0", "sha256": "79afd871e342db3b87c3f2044ed21efa312e4c4ee006814b57c4cf4536ef70a1", "source": "kaikki", "version": "2026-12-31"}, {"attribution": "Open English WordNet team and Princeton WordNet (CC BY 4.0; Princeton WordNet data under the WordNet License)", "bytes": 9392609, "edition": null, "license": "CC-BY-4.0", "sha256": "126d271824ccfb57a991bbdfdf4d73b2662bda54b461a010b1aed83eb2a04597", "source": "oewn", "version": "2026"}, {"attribution": "Tatoeba contributors (CC0 1.0, courtesy credit)", "bytes": 7964014, "edition": null, "license": "CC0-1.0", "sha256": "e3d9c1a27edafe352f4692ec3c58802b09723aaf7585b952f5e3582c6b15e2a9", "source": "tatoeba", "version": "tatoeba-2026-12-31"}], "word": "beaver", "word_key": "beaver"}
--- stderr ---
(empty)
--- rc=0 ---

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/disambiguate.py --fetch /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/fetch-beaver.json --grade-band k-2
--- stdout ---
{"candidate_count": 2, "content": {"applied": true, "list": "vocabcard.content-flags/v1", "list_sha256": "43fea7aa719f68dfbf220c0d0fc0a6971894a28ff15b6753ab73759f6efdc323", "matches": [{"candidate_index": 1, "categories": ["sexual"], "terms": ["vagina"]}], "override": {"applied": false, "candidates": []}}, "edition": {"actual": "simple-enwiktionary", "expected": "simple-enwiktionary", "matches": true, "mismatched_candidates": []}, "excluded": [{"candidate_index": 1, "definition": "A vagina.", "pos": "noun", "reasons": ["content:sexual"], "sense_index": 1, "tags": []}], "exclusion": {"applied": true, "fallback": false, "tags": ["archaic", "dialectal", "obsolete", "rare", "slang", "vulgar"]}, "grade_band": "k-2", "ranked": [{"candidate_index": 0, "components": {"example": 0}, "definition": "A beaver is an animal that lives near water and has a wide flat tail and webbed feet.", "example_match": null, "example_tokens": null, "pos": "noun", "score": 0, "sense_index": 0}], "schema": "vocabcard.rank/v1", "scoring": {"band_dependent": [], "band_effects": ["edition_warning", "exclusion_eligibility", "content_eligibility"], "grade_signal": "none", "rules": {"content": "first_gloss_token_not_in_content_list", "example_match": ["exact", "inflected"], "example_tokens": [4, 18], "input_order": "pos asc, etymology_number asc, sense_index asc", "tokenizer": "unicode-alnum-casefold", "validity": "first_gloss_not_form_of_stub_or_name"}, "tables": {"aoa": "unavailable"}, "tie_break": "input_order", "weights": {"example": 10}}, "selected": {"candidate_index": 0, "components": {"example": 0}, "definition": "A beaver is an animal that lives near water and has a wide flat tail and webbed feet.", "example_match": null, "example_tokens": null, "margin": 0, "pos": "noun", "score": 0, "sense_index": 0, "tie": false}, "word": "beaver", "word_key": "beaver"}
--- stderr ---
(empty)
--- rc=0 ---

## Step 3 — the placeholder deck fetch writes (beaver exampleless)
```yaml
grade_band: k-2
title: "River and Forest Words"
description: ""
print:
  page_size: letter
  grid: 2x2
  cards_per_page: 4
  type_scale: extra-large
  theme: color
source_policy:
  primary_wordlist: user-supplied
  license: CC-BY-SA-4.0
  dictionary_source: Wiktionary (kaikki.org Wiktextract)
  allow_agent_draft_examples: true
cards:
- n: 1
  week: 1
  word: apple
  part_of_speech: noun
  definition: An apple is a sweet, red, yellow or green fruit.
  example_sentence: I gave my teacher an apple.
  approval_hash: null
  provenance:
    definition_source: kaikki.org Wiktextract (simple-enwiktionary)
    definition_dump_date: '2026-12-31'
    definition_url: https://en.wiktionary.org/wiki/apple
    definition_license: CC-BY-SA-4.0
    example_source: wiktionary
    example_id: null
    example_license: CC-BY-SA-4.0
    modified: false
    modifications: ''
- n: 2
  week: 1
  word: river
  part_of_speech: noun
  definition: A channel of water.
  example_sentence: We go swimming in the river.
  approval_hash: null
  provenance:
    definition_source: kaikki.org Wiktextract (simple-enwiktionary)
    definition_dump_date: '2026-12-31'
    definition_url: https://en.wiktionary.org/wiki/river
    definition_license: CC-BY-SA-4.0
    example_source: wiktionary
    example_id: null
    example_license: CC-BY-SA-4.0
    modified: false
    modifications: ''
- n: 3
  week: 1
  word: beaver
  part_of_speech: noun
  definition: A beaver is an animal that lives near water and has a wide flat tail
    and webbed feet.
  example_sentence: ''
  approval_hash: null
  provenance:
    definition_source: kaikki.org Wiktextract (simple-enwiktionary)
    definition_dump_date: '2026-12-31'
    definition_url: https://en.wiktionary.org/wiki/beaver
    definition_license: CC-BY-SA-4.0
    example_source: agent_draft
    example_id: null
    example_license: CC-BY-SA-4.0
    modified: false
    modifications: ''
```

## Step 4 — the placeholder gate, measured on that deck
$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/validate.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/placeholder-deck.yaml
--- stderr ---
cards[2].example_sentence: '' should be non-empty
--- rc=1 ---

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/lint.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/placeholder-deck.yaml
--- stderr ---
cards[0].approval_hash: not approved
cards[1].approval_hash: not approved
cards[2].approval_hash: not approved
warning: cards[2].provenance.example_source: agent_draft, not yet approved
warning: week 1: 3 cards leave 1 empty slot(s) at cards_per_page=4 (page_fill)
--- rc=1 ---

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/lint.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/placeholder-deck.yaml --allow-draft
--- stderr ---
warning: cards[2].provenance.example_source: agent_draft, not yet approved
warning: week 1: 3 cards leave 1 empty slot(s) at cards_per_page=4 (page_fill)
--- rc=0 ---

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/placeholder-deck.yaml --out /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/build-placeholder/
--- stderr ---
render_duplex.py: card 3 has an empty example_sentence
--- rc=1 ---

build-placeholder/ after the run: does not exist

## Step 5 — the gap, shown: the seal stamps the placeholder and exits 0
$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/gap-stamped.yaml --write
--- stdout ---
card 1: 8bb8a9da91b6d45146b561b0755c22ac658650439deacf96953db97923bc7b20 null
card 2: 61c1478a39e381679dc7fd2df9c57416e20350cb5d9d2f03562814f78978bf08 null
card 3: 91a7d1f7ccb3cd59e33c2a808eacbe9ef2222e98dc6179557e62744c6bda2efd null
--- stderr ---
card 1: stamped 8bb8a9da91b6d45146b561b0755c22ac658650439deacf96953db97923bc7b20
card 2: stamped 61c1478a39e381679dc7fd2df9c57416e20350cb5d9d2f03562814f78978bf08
card 3: stamped 91a7d1f7ccb3cd59e33c2a808eacbe9ef2222e98dc6179557e62744c6bda2efd
--- rc=0 ---

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/validate.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/gap-stamped.yaml
--- stderr ---
cards[2].example_sentence: '' should be non-empty
--- rc=1 ---

→ the gate refuses the seal: validate.py exited 1 above, so vocab-draft does NOT run approval_hash.py --write on placeholder-deck.yaml. The seal's invocation therefore has no exit code — it never ran. The run just above is the seal called around the gate on a copy, and it is the gap: it stamps card 3 against an empty example_sentence and exits 0.

## Step 6 — draft's round: the placeholder filled, then the gate, then the seal
$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/validate.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/walk-sealed.yaml
--- stderr ---
(empty)
--- rc=0 ---

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/validate.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/no-such-deck.yaml
--- stderr ---
(document): cannot read deck /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/no-such-deck.yaml: No such file or directory
--- rc=1 ---

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/walk-sealed.yaml --out /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/build-unapproved/
--- stderr ---
render_duplex.py: card 1 is not approved (approval_hash is null); use --preview 1 to render it
--- rc=1 ---

build-unapproved/ after the run: does not exist

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/walk-sealed.yaml --write
--- stdout ---
card 1: 8bb8a9da91b6d45146b561b0755c22ac658650439deacf96953db97923bc7b20 null
card 2: 61c1478a39e381679dc7fd2df9c57416e20350cb5d9d2f03562814f78978bf08 null
card 3: f25eded539833e3ec9de1b18e061b49d1358fd92097204c47158404b5e9af19d null
--- stderr ---
card 1: stamped 8bb8a9da91b6d45146b561b0755c22ac658650439deacf96953db97923bc7b20
card 2: stamped 61c1478a39e381679dc7fd2df9c57416e20350cb5d9d2f03562814f78978bf08
card 3: stamped f25eded539833e3ec9de1b18e061b49d1358fd92097204c47158404b5e9af19d
--- rc=0 ---

```yaml
grade_band: k-2
title: River and Forest Words
description: ''
print:
  page_size: letter
  grid: 2x2
  cards_per_page: 4
  type_scale: extra-large
  theme: color
source_policy:
  primary_wordlist: user-supplied
  license: CC-BY-SA-4.0
  dictionary_source: Wiktionary (kaikki.org Wiktextract)
  allow_agent_draft_examples: true
cards:
- n: 1
  week: 1
  word: apple
  part_of_speech: noun
  definition: An apple is a sweet, red, yellow or green fruit.
  example_sentence: I gave my teacher an apple.
  approval_hash: 
    8bb8a9da91b6d45146b561b0755c22ac658650439deacf96953db97923bc7b20
  provenance:
    definition_source: kaikki.org Wiktextract (simple-enwiktionary)
    definition_dump_date: '2026-12-31'
    definition_url: https://en.wiktionary.org/wiki/apple
    definition_license: CC-BY-SA-4.0
    example_source: wiktionary
    example_id:
    example_license: CC-BY-SA-4.0
    modified: false
    modifications: ''
- n: 2
  week: 1
  word: river
  part_of_speech: noun
  definition: A channel of water.
  example_sentence: We go swimming in the river.
  approval_hash: 
    61c1478a39e381679dc7fd2df9c57416e20350cb5d9d2f03562814f78978bf08
  provenance:
    definition_source: kaikki.org Wiktextract (simple-enwiktionary)
    definition_dump_date: '2026-12-31'
    definition_url: https://en.wiktionary.org/wiki/river
    definition_license: CC-BY-SA-4.0
    example_source: wiktionary
    example_id:
    example_license: CC-BY-SA-4.0
    modified: false
    modifications: ''
- n: 3
  week: 1
  word: beaver
  part_of_speech: noun
  definition: A beaver is an animal that lives near water and has a wide flat 
    tail and webbed feet.
  example_sentence: The beaver built a dam across the stream.
  approval_hash: 
    f25eded539833e3ec9de1b18e061b49d1358fd92097204c47158404b5e9af19d
  provenance:
    definition_source: kaikki.org Wiktextract (simple-enwiktionary)
    definition_dump_date: '2026-12-31'
    definition_url: https://en.wiktionary.org/wiki/beaver
    definition_license: CC-BY-SA-4.0
    example_source: agent_draft
    example_id:
    example_license: CC-BY-SA-4.0
    modified: false
    modifications: ''
```

## Step 7 — vocab-review on the sealed deck
$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/validate.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/walk-sealed.yaml
--- stderr ---
(empty)
--- rc=0 ---

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/lint.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/walk-sealed.yaml --strict
--- stderr ---
warning: week 1: 3 cards leave 1 empty slot(s) at cards_per_page=4 (page_fill)
--- rc=3 ---

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/lint.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/walk-sealed.yaml
--- stderr ---
warning: week 1: 3 cards leave 1 empty slot(s) at cards_per_page=4 (page_fill)
--- rc=0 ---

## Step 8 — vocab-render
$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/walk-sealed.yaml --out /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/build/
--- stdout ---
render_duplex.py: wrote walk-sealed.pdf, walk-sealed.html, fit_report.json; pass=true max_overflow_px=0 colophon_overflow_px=0 colophon_clearance_in=0.3255
--- stderr ---
(empty)
--- rc=0 ---

build/ after the run: fit_report.json walk-sealed.html walk-sealed.pdf 

## Step 9 — the refusal walks
$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/dark.yaml --out /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/build-dark/
--- stderr ---
render_duplex.py: deck theme "dark" is screen-only; print themes are color and mono; use --preview <n> for a dark card
--- rc=2 ---

build-dark/ after the run: dark.html 

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/dark.yaml --out /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/build-dark-preview/ --preview 1
--- stdout ---
{"back_col": 1, "back_row": 0, "col": 0, "definition_chars": 48, "example_chars": 27, "n": 1, "overflow_px": 0, "row": 0, "sheet": 1, "split_violations": []}
render_duplex.py: wrote preview-card-1.png; overflow_px=0 (a preview is the diagnostic path, not the gate)
--- stderr ---
(empty)
--- rc=0 ---

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/overlong.yaml --out /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/build-overlong/
--- stdout ---
render_duplex.py: wrote overlong.pdf, overlong.html, fit_report.json; pass=false max_overflow_px=60 colophon_overflow_px=0 colophon_clearance_in=0.3255
--- stderr ---
(empty)
--- rc=1 ---

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/render_duplex.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/printblock.yaml --out /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/build-printblock/
--- stderr ---
render_duplex.py: print.cards_per_page 8 exceeds the 2x2 grid capacity of 4
--- rc=1 ---

build-printblock/ after the run: does not exist

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/validate.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/printblock.yaml
--- stderr ---
print.cards_per_page: 8 exceeds the 2x2 grid capacity of 4 (cards_per_page_within_grid_capacity)
--- rc=1 ---

## Step 10 — the re-seal walk
$ edit reseal-deck.yaml: card 2 definition 'A channel of water.' -> 'A large natural stream of water.'

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/validate.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/reseal-deck.yaml
--- stderr ---
(empty)
--- rc=0 ---

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/reseal-deck.yaml --write
--- stdout ---
card 1: 8bb8a9da91b6d45146b561b0755c22ac658650439deacf96953db97923bc7b20 match
card 2: 09183fb0991bec0988c7bc9e0c69c461507aecafadd7c65f221b44bb7f59620f MISMATCH
card 3: f25eded539833e3ec9de1b18e061b49d1358fd92097204c47158404b5e9af19d match
--- stderr ---
(empty)
--- rc=1 ---

sha256 before --write: 3bbfdd8fa1be1f67f6477d0fbae033d49600b496f05bfc157fc815f8c943306c  /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/reseal-deck.yaml
sha256 after  --write: 3bbfdd8fa1be1f67f6477d0fbae033d49600b496f05bfc157fc815f8c943306c  /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/reseal-deck.yaml
→ byte-for-byte unchanged: identical

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/reseal-deck.yaml --re-approve
--- stderr ---
approval_hash: --re-approve requires --write
--- rc=2 ---

$ .venv/bin/python plugins/vocabcard/skills/vocab-core/scripts/approval_hash.py /Users/graypouponmustard/.hacf/vocabcard-hacf/data/proof/OPR.0.5.0.8/walk/reseal-deck.yaml --write --re-approve
--- stdout ---
card 1: 8bb8a9da91b6d45146b561b0755c22ac658650439deacf96953db97923bc7b20 match
card 2: 09183fb0991bec0988c7bc9e0c69c461507aecafadd7c65f221b44bb7f59620f MISMATCH
card 3: f25eded539833e3ec9de1b18e061b49d1358fd92097204c47158404b5e9af19d match
--- stderr ---
card 2: re-approved 61c1478a39e381679dc7fd2df9c57416e20350cb5d9d2f03562814f78978bf08 -> 09183fb0991bec0988c7bc9e0c69c461507aecafadd7c65f221b44bb7f59620f
--- rc=0 ---

## Step 11 — no product drift
$ git diff --stat ea179c9 -- plugins/vocabcard/skills/vocab-core/{scripts,schemas,templates}
(empty)
--- rc=0 ---

