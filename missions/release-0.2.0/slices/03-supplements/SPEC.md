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
hacf_status: audit_failed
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
- [ ] `Plant` associates with `plant`; `Plants` associates with `plants` and not `plant` (a plural is not the singular); `planted` associates with neither (a different inflection is not a match); a phrase key has no supplement row; the proof pastes the query output.
- [ ] `--tatoeba` without `--tatoeba-version` exits 2 and names the flag.
- [ ] A sentence containing a denylisted token is absent from `examples`, and the denylist `sha256` appears in `params_json`.
- [ ] Peak RSS for each supplement is recorded in the proof, with the input it was measured on.

## Replan (R-26, 2026-12-31)

Proof contract item 4 was reworded because it was unsatisfiable as written, whatever the build did;
it was not a build defect, and mission §5.7's identical sentence is reworded with it so the mission
and this slice cannot disagree. The audit ran `33a3ece..4896792` and ruled mini-requirements 1–8,
all six task boxes, the negative space and proof items 1, 2, 3, 5, 6 and 7 met, failing the slice on
this item alone — loop record `~/.hacf/vocabcard-hacf/loops/hacf-loop-03-supplements.md` (verdict
FAIL, Iteration 2 of 5, `33a3ece..4896792`) and audit row `qitem-20261231080554-cd2049f3`.

*Item 4* asked that `Plants` associate with `plant` and that `planted` not. The rule this slice must
implement is exact-token membership on the casefolded key, with no stemming (mini-requirement 3,
mission §5.7, ADR-0016), so `Plants` casefolds to `plants` and every sentence token is compared to
the key itself. An independent build yields `Plant`→`plant`, `Plants`→`plants` (not `plant`),
`planted`→neither. The item now states exactly those three outcomes and keeps the rest of its
intent — a plural is not the singular, a different inflection is not a match, a phrase key receives
no supplement row, and the query output is pasted.

The mission's §5.4 usage line is not this slice's wording, but it carried a stale form:
`english-wordnet-2026.zip`, which R-14 and mini-requirement 6 never accepted (`.jsonl[.gz]` streamed;
a whole-document `.json` only behind the 256 MiB check). The `.zip` form is dropped there so the
mission's CLI line and this slice's mini-requirement 6 agree.

Nothing else changes: no product file, mini-requirement, task item or other proof item, and no
builder re-run. The real-archive observed keys remain owed — no real Tatoeba or OEWN archive exists
on this machine, and neither the proof nor this note claims one was read. Mission trade-off log:
**R-26**.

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
