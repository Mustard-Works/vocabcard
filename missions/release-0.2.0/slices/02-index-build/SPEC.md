---
id: OPR.0.2.0.2
slice: 02-index-build
mission: release-0.2.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Build index_kaikki.py's build mode: one sniffed, streamed JSONL pass into a locked, batched, atomically published SQLite index of gloss-bearing senses, with the source row and resolved parameters that make the build auditable."
depends_on: [OPR.0.2.0.1]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: executed
node_id: lexical_index
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/scripts/index_kaikki.py, tests/test_fetch_word.py]
hacf_oracle: [[uv, run, pytest, tests/test_fetch_word.py, "-k", "build or index"]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: Index builder — senses, identity and atomic publish

## Intent

Build `index_kaikki.py`'s build mode: one sniffed, streamed JSONL pass into a locked, batched, atomically published SQLite index of gloss-bearing senses, with the source row and resolved parameters that make the build auditable.

## Covers

US1, US2, US6

## 1. The Confidence Mandate

**Score: 9/10.** The key derivation, the `-1` sentinel, the lock protocol and the atomic publish are each specified line by line in mission §5.3–§5.4 and tested in one case each. The remaining uncertainty is the real dump's own field names, which this slice asserts only as documented and the proof records as observed; a missing field degrades to `-1`/`null` without breaking the key.

## Mini-requirements

1. The CLI accepts the build flags in mission §5.4 (`--input`, `--edition`, `--dump-date`, `--out`, `--words`, `--min-example-words`, `--max-example-words`, `--batch`, `--skip-bad-lines`, `--progress-every`) and exits 2 on a usage error, with `argparse`'s message on stderr.
2. The reader decides gzip, bzip2 or plain text from the first bytes (`1f 8b`, `42 5a 68`), never from the suffix, and streams one line at a time.
3. Each entry yields one `senses` row per gloss-bearing sense: `etymology_number` is the dump's number or `-1`; `sense_index` is the builder's ordinal over `(word, source_edition, pos, etymology_number)`; `dump_sense_index` keeps the dump's value when it gives one; no column in the `UNIQUE` key is NULL.
4. A sense whose gloss array is empty or whose first gloss is empty is not indexed, and the build counts it as `skipped_no_gloss`.
5. `words` holds every casefolded single-token sense key; `sources` holds exactly one `kaikki` row carrying `edition`, `version` (the dump date), `license` (`CC-BY-SA-4.0`), `attribution`, `origin` (the path exactly as given), `sha256` of the input bytes as delivered, `bytes`, `filter` and canonical `params_json`.
6. `--dump-date` is a real calendar date within `2000-01-01 … today (UTC)` and is the only source of the date; `--words` keeps only listed words, records the path in `sources.filter` and its digest in `params_json`.
7. The build takes an exclusive non-blocking `flock` on `<out>.lock` (pid written), builds into a `mkstemp` partial in `--out`'s directory, deletes only its own partial on failure, and publishes with `os.replace` on success.
8. Writes are batched (`--batch` rows per transaction); a free-space preflight prints free and required bytes and fails below `2 × input bytes + 256 MiB`; progress lines go to stderr every `--progress-every` lines.
9. One summary line reaches stderr at exit: `senses=`, `skipped_no_gloss=`, `examples[tatoeba]=`, `examples[oewn]=`, `skipped_lines=`, `elapsed=`, `peak_rss=`, `index_bytes=`, `sha256=`.
10. A malformed line fails the build by default with `index_kaikki.py: <input>:<line>: <reason>`; with `--skip-bad-lines` it is counted, reported and recorded in `params_json`.
11. Exit codes: 0 built, 1 input/parse/lock/database failure, 2 usage. The index declares `PRAGMA user_version = 1`, `journal_mode = DELETE`, `synchronous = FULL`.

## 3. Implementation Plan (Task List)

- [x] Write the CLI and the sniffed, streamed reader.
- [x] Write the sense extractor and the key derivation (§5.3), including the gloss skip and the `-1` sentinel.
- [x] Write the schema creation, `sources`/`words`/`senses` population and canonical `params_json`.
- [x] Write the lock, the mkstemp partial, the batched commits, the preflight and the summary.
- [x] Write tests for build cases 1–10, 13 and 15 in `tests/test_fetch_word.py`, each building its input in `tmp_path`.
- [x] Run the slice's tests and `uv run ruff check .` / `uv run ruff format --check .`.

## 4. The Negative Space (Constraints)

- **DO NOT** decide the parser from a filename suffix, and do not `read()` a whole input file.
- **DO NOT** put a nullable column in the `UNIQUE` key, and do not use the dump's `sense_index` as the key.
- **DO NOT** write an index row whose `glosses_json` is `[]` or `[""]`.
- **DO NOT** create `<out>.partial` by name; two builders must never share a partial path.
- **DO NOT** publish, truncate or delete a previous good `--out` on any failure path.
- **DO NOT** record a wall clock, a random value or an absolute path in content, except `sources.origin`.
- **DO NOT** infer a licence from a source name; `KAIKKI_LICENSE` is the one asserted constant and carries the person's row id.
- **DO NOT** write outside `--out` and its own sibling partial, journal and lock.
- **DO NOT** implement `--download`, supplement readers or `--exclude-words`; slices 03 and 04 own them.

## Proof contract

- [ ] `uv run pytest tests/test_fetch_word.py -k "build or index"` exits 0 (cases 1–10, 13, 15).
- [ ] A build from a three-entry synthetic JSONL produces exactly the expected rows; the proof pastes the `SELECT` output.
- [ ] `PRAGMA user_version` on the built index returns `1`.
- [ ] Two builds of the same input compare equal in every table except `sources.origin`, column by column; the proof pastes the comparison.
- [ ] A failed build over an existing index leaves it byte-identical (sha256 before and after) and leaves no partial.
- [ ] A second builder while the lock is held exits 1, names the lock path and pid, and leaves `--out` untouched.
- [ ] The summary line contains every field listed in mini-requirement 9.
- [ ] `uv run ruff check .` and `uv run ruff format --check .` exit 0.

## Source material

- `missions/release-0.2.0/SPEC.md` §5.3, §5.4, §5.8, §5.13 (R-01, R-03, R-04, R-07, R-09, R-10, R-11, R-15, R-22, R-23, R-24)
- `spec/active/RedTeam_Report.md` R-03, R-04, R-07, R-09, R-10, R-11, R-15, R-22, R-23, R-24

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- OPR.0.2.0.1
