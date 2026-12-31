---
id: OPR.0.2.0.3
slice: 03-supplements
mission: release-0.2.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Add the two optional example sources to index_kaikki.py: a token-exact word association rule, Tatoeba and OEWN readers with required version labels and stated memory bounds, an operator denylist, and per-source identity rows."
depends_on: [OPR.0.2.0.2]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: executed
node_id: lexical_index
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py, tests/test_fetch_word.py]
hacf_oracle: [[uv, run, pytest, tests/test_fetch_word.py, "-k", "tatoeba or oewn or exclude or supplement"]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: Supplement ingestion — Tatoeba, OEWN and the matching rule

## Intent

Add the two optional example sources to `index_kaikki.py`: a token-exact word association rule, Tatoeba and OEWN readers with required version labels and stated memory bounds, an operator denylist, and the per-source identity rows that make each build reproducible.

## Covers

US6

## 1. The Confidence Mandate

**Score: 9/10.** The association rule (§5.7), the id forms, the version requirement and the size guard are each decided and tested. The doubt is the real archives' internal layout: the readers are written against the documented layout, and the proof records the observed keys the first time a real supplement is read — which the person's licence answers now permit for all three sources.

## Mini-requirements

1. `--tatoeba` and `--oewn` are independently optional; a build with neither still exits 0 and leaves the `examples` table empty.
2. Supplying `--tatoeba` requires `--tatoeba-version`, and supplying `--oewn` requires `--oewn-version`; either file without its label exits 2 naming the missing flag.
3. A sentence is associated with a word only by the exact-token rule in mission §5.7: single-token casefolded key, maximal `str.isalnum()` tokens, casefolded comparison, membership not substring; a multi-token key receives no supplement sentence.
4. A sentence outside `--min-example-words … --max-example-words`, or containing a `--exclude-words` token, is not indexed; the denylist's path and `sha256` are recorded in `params_json`.
5. Tatoeba `external_id` is the decimal sentence id (a non-numeric id is a bad line under the R-11 rules); OEWN's is `<synset>:<example ordinal>`. `examples` is unique on `(source, external_id, word)`.
6. Tatoeba streams from `tar.bz2` or `.tsv`; OEWN streams from `.jsonl[.gz]` and loads a whole `.json` document only after a size check, refusing over 256 MiB (exit 2) unless `--allow-large-oewn`, whose use is recorded in `params_json`.
7. Each supplied supplement writes exactly one `sources` row with its own `version` (the required label), `license` (`CC0-1.0` / `CC-BY-4.0`), `attribution`, `origin`, `sha256`, `bytes` and `params_json`. The OEWN attribution string names both the Open English WordNet team and Princeton WordNet.
8. `words` is populated before either supplement is read, and supplement ingestion consults it rather than a Python set of every word, so memory stays bounded on the dump pass.

## 3. Implementation Plan (Task List)

- [x] Add the `examples` table and the `words`-first build order; wire the two new flags and the version requirement.
- [x] Implement the tokeniser and the association rule once, and use it for matching and for the denylist.
- [x] Write the Tatoeba reader (tar.bz2 and .tsv), streaming and bounded.
- [x] Write the OEWN reader (.jsonl[.gz] streaming, .json size guard) and the `<synset>:<ordinal>` id form.
- [x] Write the per-source `sources` row and its `params_json` contribution, including the OEWN two-party attribution.
- [x] Write cases 11, 12 and 14 in `tests/test_fetch_word.py`, plus the two-supplement build assertion.

## 4. The Negative Space (Constraints)

- **DO NOT** associate a sentence by substring, stem, inflection table or any linguistic model; that is v0.3.0's scope.
- **DO NOT** default a supplement version to a basename, an mtime or a digest prefix.
- **DO NOT** load a whole OEWN `.json` document without the size check, and never load a Tatoeba archive into memory.
- **DO NOT** write a supplement `sources` row whose `attribution` omits either OEWN party.
- **DO NOT** index a sentence for a word absent from `words`.
- **DO NOT** invent a Tatoeba or OEWN field name: assert the documented layout and record the observed one in the proof.
- **DO NOT** download anything in this slice; slice 04 owns the only network path.

## Proof contract

- [ ] `uv run pytest tests/test_fetch_word.py -k "tatoeba or oewn or exclude or supplement"` exits 0 (cases 11, 12, 14 and the two-supplement build).
- [ ] A build with the dump alone exits 0 and leaves `SELECT count(*) FROM examples` at 0.
- [ ] A build with both supplements shows two `sources` rows whose `attribution` strings are non-empty, and the OEWN one names both `Open English WordNet` and `Princeton WordNet`.
- [ ] `Plants` associates with `plant` and `planted` does not; a phrase key has no supplement row; the proof pastes the query output.
- [ ] `--tatoeba` without `--tatoeba-version` exits 2 and names the flag.
- [ ] A sentence containing a denylisted token is absent from `examples`, and the denylist `sha256` appears in `params_json`.
- [ ] Peak RSS for each supplement is recorded in the proof, with the input it was measured on.

## Source material

- `missions/release-0.2.0/SPEC.md` §5.3, §5.4, §5.7, §5.8, §5.13 (R-02, R-06, R-13, R-14, R-17, R-18, R-19)
- `spec/active/RedTeam_Report.md` R-02, R-06, R-13, R-14, R-17, R-18, R-19
- `DATA_ATTRIBUTION.md` (OEWN two-party obligation; Tatoeba CC0)

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- OPR.0.2.0.2
