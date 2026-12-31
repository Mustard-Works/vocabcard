---
id: OPR.0.2.0.5
slice: 05-fetch-lookup
mission: release-0.2.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Build fetch_word.py: a read-only, deterministic lookup that prints one JSON document with schema-ready definition and example provenance for each candidate sense, or an explicit needs_agent_draft signal."
depends_on: [OPR.0.2.0.2, OPR.0.2.0.3, OPR.0.2.0.4]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: executed
node_id: word_lookup
parent: vocabcard
hacf_touches: [plugins/vocabcard/skills/vocab-core/scripts/fetch_word.py, tests/test_fetch_word.py]
hacf_oracle: [[uv, run, pytest, tests/test_fetch_word.py, "-k", "fetch or chain or failure"]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: Read-only lookup and the provenance-carrying fallback chain

## Intent

Build `fetch_word.py`: a read-only, deterministic lookup that prints one JSON document with schema-ready definition and example provenance for each candidate sense, or an explicit `needs_agent_draft` signal when the chain is empty.

## Covers

US3, US4, US5

## 1. The Confidence Mandate

**Score: 9/10.** The document shape, the chain order, the ordering keys and the four failure classes are fully specified and each has a test. The one behaviour a reader might question — reusing no supplement sentence within one fetch (R-19) — is a deliberate, tested choice rather than an accident, and the deck mapping is mechanical.

## Mini-requirements

1. The database is opened read-only with a URI (`mode=ro`), so a typo'd `--db` creates no file.
2. Four failure classes each exit 1 with one stderr line: missing file, non-SQLite file, `user_version` ≠ 1, and SQLite without a `senses` table.
3. A word absent from the index exits 0 with `found: false` and `candidates: []`.
4. Candidates are emitted in document order `source_edition, pos, etymology_number, sense_index`; `--limit 0` returns all; `--edition` defaults to `any` and filters when `simple` or `full`.
5. The fallback chain is dump example → Tatoeba → OEWN → `needs_agent_draft`, with the ordering keys in mission §5.6, and each outcome carries its own source, id, licence and attribution.
6. Within one fetch, a supplement sentence is selected at most once; a later candidate that would reuse it falls through to the next chain step.
7. `definition` carries `text` (never empty), `source`, `dump_date`, `url` (entry-level, spaces as underscores, fully percent-encoded), `license` and `attribution`; `etymology_number` is emitted as JSON `null` when the stored value is `-1`.
8. The document carries `schema` (`vocabcard.fetch/v1`), `word` (the stripped input), `word_key`, `found`, `index` (`path`, `edition`, `dump_date`), `sources` (the index's source rows) and `candidates`; it is written with `sort_keys=True` and one trailing newline on stdout, with failures only on stderr.
9. `--index-digest` adds `index.sha256`; it is off by default.
10. Exit codes: 0 for any successful read, 1 for the four failure classes, 2 for usage.

## 3. Implementation Plan (Task List)

- [x] Write the CLI, the read-only URI open and the four failure classes.
- [x] Write the candidate query, the document order and the `-1 → null` mapping.
- [x] Write the chain with attribution, the no-reuse rule and the length/id ordering.
- [x] Write the JSON document assembly, the word echoes and the URL encoder.
- [x] Write cases 16–20 in `tests/test_fetch_word.py` and a `found: false` case.
- [x] Run the slice's tests and the structural no-network test from slice 04.

## 4. The Negative Space (Constraints)

- **DO NOT** open the index read-write, or create it when it is missing.
- **DO NOT** import a network module in this file, at module level or inside a function.
- **DO NOT** stem, lower-case beyond `casefold`, or fuzzy-match the lookup key.
- **DO NOT** rank, filter by grade band, or claim a sense is appropriate.
- **DO NOT** emit an empty `definition.text`, a source string for an unread example, or an attribution for a source with no `sources` row.
- **DO NOT** translate field names: the deck copies `definition.{source,dump_date,url,license}` and `example.{source,id,license,modified,modifications}` unchanged.
- **DO NOT** add `--index-digest` output to the default document.
- **DO NOT** write to stdout on an error path, or to stderr on a success path.

## Proof contract

- [x] `uv run pytest tests/test_fetch_word.py -k "fetch or chain or failure"` exits 0 (cases 16–20 and the `found: false` case).
- [x] A fetch against a synthetic index prints one document that parses as JSON, ends with one newline and has `sort_keys` order; the proof pastes it.
- [x] The four failure classes each exit 1 with exactly one stderr line; a typo'd `--db` leaves no file (asserted with `not path.exists()`).
- [x] Each of the four chain outcomes is exercised, and each asserted against its licence string.
- [x] Two senses with one Tatoeba sentence: the second falls through rather than reusing it.
- [x] A word with a space and a slash produces a fully percent-encoded `url`.
- [x] The structural no-network test from slice 04 passes against this file.

## Source material

- `missions/release-0.2.0/SPEC.md` §5.5, §5.6, §5.8, §5.13 (R-01, R-04, R-06, R-12, R-18, R-19, R-20, R-21)
- `plugins/vocabcard/skills/vocab-core/schemas/deck.schema.json` (`provenance` required fields)
- `spec/active/RedTeam_Report.md` R-07, R-12, R-18, R-19, R-20, R-21

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- OPR.0.2.0.2
- OPR.0.2.0.3
- OPR.0.2.0.4
