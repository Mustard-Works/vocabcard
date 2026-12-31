---
mission: OPR.0.2.0
name: release-0.2.0
created: "2026-12-31"
---

# Notes - release-0.2.0

Context and observations that help the mission but do not change its `SPEC.md` contract or its
`PROGRESS.md` acceptance checklist belong here. `hyper_lore.py note --mission <dir>` appends them.

## Notes

- 2026-12-31 - mission scaffolded.
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.2.0.1) The slice-01 proof "git check-ignore --no-index -q /tmp/x.sqlite exits 1" cannot pass: git refuses any absolute path outside the worktree with exit 128 ("is outside repository"). Non-matching in-repo paths are what exit 1; outside-repo paths are never consulted. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.2.0.1) hyper_ledger.py ensure-node --from-spec on slice 01 skipped DATA_ATTRIBUTION.md ("owned by reuse_licensing") and wrote project_dependencies for pyproject.toml: the attribution edit flags reuse_licensing in the blast radius, not the slice node. .gitignore is mapped to no node and was not reported unmapped. anchors: none
- 2026-12-31 [field-note] (agent:resolve, slice OPR.0.2.0.4) Slice OPR.0.2.0.4 revised before execute reached it: --download is source-keyed with a recorded URL/licence read-date table, not an operator-supplied --url. Mission 5.9, US9, 6-8 and ADR-0028 updated after re-reading draft revision 42a4cfd, which post-dated the copy this seat first read. anchors: ADR-0028
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.2.0.2) The Simple English Wiktextract dump carries 496 hard-redirect records ({"title":…,"redirect":…,"pos":"hard-redirect"}) with no word and no senses; treating them as malformed lines would make every real build need --skip-bad-lines, so iter_entries skips a record that has a redirect and no word, and still fails by default on any other word-less record. anchors: none anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.2.0.2) Neither etymology_number nor sense_index exists anywhere in the Simple English dump (0 of 62247 entries carry either), so every real row gets etymology_number=-1 and dump_sense_index=NULL; sense_index is the builder ordinal alone. The real build: senses=73204 words=51762 skipped_no_gloss=8 skipped_lines=0, 20.56 MB index, sha256 1f22ad0f87c30041c4d9faeb84eb675a479021e996a927eaf323b64aadd7ccdf, peak_rss=41MiB. anchors: none anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.2.0.2) Mission 5.11 planned three nodes (lexical_index, word_lookup, lexical_contract_tests) but slice OPR.0.2.0.2 names only lexical_index with both touches, so tests/test_fetch_word.py landed on lexical_index; deck_validators glob was narrowed to validate.py + tests/test_schema.py per mission 5.12 step 1 (slice 01 left it wide), which is why the updater now reports only lexical_index. anchors: none anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.2.0.3) No real Tatoeba or OEWN archive exists on this machine (only ~/.hacf/vocabcard-hacf/data/simple-extract.jsonl.gz). The Tatoeba reader asserts id<TAB>lang<TAB>text and the OEWN reader asserts a synset array/JSONL of objects with id and examples[].text; both were proven on synthetic fixtures only, so the real archives' observed keys remain owed to the proof as the lead instructed. Peak RSS measured on the real dump plus 200k-line synthetic supplements: dump alone 42 MiB, +Tatoeba 43 MiB, +OEWN 43 MiB, +both 43 MiB. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.2.0.3) The slice proof bullet "Plants associates with plant and planted does not" is unsatisfiable under mini-requirement 3 and mission 5.7: casefold("Plants") is "plants", not the key "plant", and matching is exact-token membership with no stemming. The build therefore associates a sentence token "plant" / "Plant" with key "plant", and does NOT associate "planted" or the plural "plants". A resolve replan of proof item 4 (like R-25) would reword it; the code follows the rule, not the bullet. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.2.0.3) Tatoeba's CC0 export is multilingual while the index holds English keys, so the reader keeps lines whose language field is exactly "eng" and skips the rest; this filter is not stated in the slice text. Mission 5.4's usage line names an OEWN .zip, but the slice mini-requirement 6 and task list name only .jsonl[.gz] and .json, and a zip cannot stream, so .zip is not accepted here; the auditor should rule on whether the mission line needs the same replan treatment. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.2.0.3) The words table column is key, not word: a proof query written SELECT word FROM words fails with "no such column: word"; use SELECT key FROM words. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.2.0.3) The real dump carries the phrase entry "ice cream", so proof item 4's phrase-key case is demonstrable on the real dump: it is a senses key but not a words key (multi-token keys are excluded), and it receives 0 example rows while the same sentence supplies rows for ice and cream. anchors: none

## Lore capture

- replans: <filled by the lead at mission close>
- stories: <STORY ids proposed by the scribe, or none>
