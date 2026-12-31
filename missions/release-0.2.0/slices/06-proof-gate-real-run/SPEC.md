---
id: OPR.0.2.0.6
slice: 06-proof-gate-real-run
mission: release-0.2.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Make the real-data claim enforceable: split the metric, fail rather than skip under the proof profile, and run the suite against a real Simple English index bound to digests and hand-recorded ground truth."
depends_on: [OPR.0.2.0.2, OPR.0.2.0.3, OPR.0.2.0.5, OPR.0.2.0.7]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: executed
node_id: lexical_contract_tests
parent: vocabcard
hacf_touches: [tests/test_fetch_word.py]
hacf_oracle: [[uv, run, pytest, tests/test_fetch_word.py]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: Fail-closed proof gate and the licence-cleared real-data run

## Intent

Make the real-data claim enforceable: split the metric, make the gated case fail rather than skip under the proof profile, and run the suite against a real Simple English index bound to digests and hand-recorded ground truth.

## Covers

US7, US8

## 1. The Confidence Mandate

**Score: 9/10.** The mechanism is entirely specified and each part has a test. What this slice cannot guarantee from inside its own text is the availability of the real archive on the executing machine; if it is absent, the slice stops and reports rather than softening the gate, and audit cannot PASS without the digest-bound proof or a person-signed waiver naming the rows.

## Mini-requirements

1. Case 22 exists in `tests/test_fetch_word.py`: the inline 20-word list spanning k-2 → gre, skipped with a reason naming the dump row only when `VOCABCARD_INDEX` is unset **and** `VOCABCARD_PROOF` is not `1`.
2. With `VOCABCARD_PROOF=1` and `VOCABCARD_INDEX` unset the case **fails** (non-zero), and a separate test asserts that behaviour so it cannot regress silently.
3. When `VOCABCARD_GROUND_TRUTH` names a JSON object of `word → expected gloss substring`, every entry must be found in the fetched candidate set; a missing entry fails the case.
4. The case asserts, for every candidate of every one of the 20 words, that `definition` carries source, dump date, URL, licence and attribution, and that any example carries source, id (nullable), licence and attribution.
5. The suite still reads no fixture directory and writes nothing under `tests/`; the ground-truth file lives outside the repository or in `tests/fixtures/` only if the person promotes it.
6. A real index is built from the Simple English dump — fetched through `--download` or read from a local path — into `.cache/index.sqlite`, and its build summary is recorded.
7. The proof file records: the dump `sha256` and its date, the index `sha256`, the exact build and test commands, the full JSON output for the 20 words, peak RSS, and a hand-recorded ground-truth sample of at least three words read from the dump at review time.
8. `git status --porcelain` after the run shows no dump, archive or index.

## 3. Implementation Plan (Task List)

- [x] Write case 22 with the skipif condition, the fail-closed branch and the ground-truth assertion.
- [x] Write the test that `VOCABCARD_PROOF=1` with no index fails.
- [x] Obtain the archive (`--download kaikki` or a local path), build `.cache/index.sqlite` and record the summary.
- [x] Pick three or more words, read their glosses from the dump, and write the ground-truth JSON outside the repository.
- [x] Run `VOCABCARD_PROOF=1 VOCABCARD_INDEX=… VOCABCARD_GROUND_TRUTH=… uv run pytest tests/test_fetch_word.py` and record the output.
- [x] Hand the digests, commands and output to audit for the proof file.

## 4. The Negative Space (Constraints)

- **DO NOT** convert a skip into a pass in the summary, the proof or the mission status.
- **DO NOT** commit the dump, the index, the ground-truth file or the 20-word JSON output; they are evidence, not fixtures.
- **DO NOT** promote any output into `tests/fixtures/`; only the person may.
- **DO NOT** weaken the ground-truth assertion to a presence check when a recorded expectation is missing.
- **DO NOT** record a digest that was not computed from the artefact the command actually read.
- **DO NOT** write the proof into a slice other than this one.
- **DO NOT** claim the real-data run happened if the archive could not be obtained; stop and report the blocker with its command and error.

## Proof contract

- [ ] `uv run pytest tests/test_fetch_word.py` exits 0 with all non-gated cases passing and case 22 reported as a skip with its reason.
- [ ] `env -u VOCABCARD_INDEX VOCABCARD_PROOF=1 uv run pytest tests/test_fetch_word.py` exits non-zero at case 22, and its own regression test asserts the same.
- [ ] `VOCABCARD_PROOF=1 VOCABCARD_INDEX=.cache/index.sqlite VOCABCARD_GROUND_TRUTH=<file> uv run pytest tests/test_fetch_word.py` exits 0 against the real index.
- [ ] The proof records the dump `sha256`, the dump date, the index `sha256`, both commands, peak RSS and the full 20-word JSON output.
- [ ] At least three ground-truth gloss substrings, hand-read from the dump, are found by the fetch; the proof pastes them beside the emitted text.
- [ ] `git status --porcelain` shows no dump, archive or index file.
- [ ] The build summary line from the real run is pasted, with `senses=` and `skipped_no_gloss=` non-zero.

## Amendment (R-27, 2026-12-31)

`depends_on` gains `OPR.0.2.0.7`, in the frontmatter and in `## Dependencies`, so the real-run gate
cannot pass while a supplement reader is known broken on the published archive. The audit of
`OPR.0.2.0.4` (`qitem-20261231082419-4e3fdd5a`) measured the Tatoeba CC0 export's fourth column and
OEWN's zipped keyed-object JSON, ruled that no open slice owned supplement-reader conformance, and
recommended a new slice; this slice is unfinished, so only its seed changed and no requirement,
task, constraint or proof item does. Mission trade-off log: **R-27**.

## Source material

- `missions/release-0.2.0/SPEC.md` §5.8, §5.12, §5.13 (R-05, R-01), §8
- `spec/active/RedTeam_Report.md` §8 ("The 20-word gate: verdict"), R-05, R-16
- Person row `qitem-20261231070722-e98b036d505d83f7` (`data-source: "a"`, `kaikki-licence: "a"`)

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- OPR.0.2.0.2
- OPR.0.2.0.3
- OPR.0.2.0.5
- OPR.0.2.0.7
