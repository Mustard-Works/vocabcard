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

## Lore capture

- replans: <filled by the lead at mission close>
- stories: <STORY ids proposed by the scribe, or none>
