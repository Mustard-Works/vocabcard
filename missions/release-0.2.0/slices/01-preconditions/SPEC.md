---
id: OPR.0.2.0.1
slice: 01-preconditions
mission: release-0.2.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Establish the non-code preconditions the index build depends on: pytest collection scoped to tests, derived-data ignore rules covering .cache/, and DATA_ATTRIBUTION.md carrying the kaikki.org licence answer and the derived-index row."
depends_on: []
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: audit_failed
node_id: project_dependencies
parent: vocabcard
hacf_touches: [pyproject.toml, ".gitignore", DATA_ATTRIBUTION.md]
hacf_oracle: [[uv, run, pytest, tests/test_schema.py], [git, check-ignore, "--no-index", "-q", ".cache/index.sqlite"]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: v0.2.0 preconditions — test collection, ignore rules and attribution

## Intent

Establish the three non-code preconditions the index build depends on: pytest collection scoped to `tests`, derived-data ignore rules covering `.cache/`, and `DATA_ATTRIBUTION.md` carrying the kaikki.org licence answer and the derived-index row.

## Covers

US7, US10

## 1. The Confidence Mandate

**Score: 9/10.** All three edits are transcribed from mission §5.2 and §5.14 and the person's `index-location: "b"` answer. The one point of doubt is not what to write but that nothing else in the tree depends on a wider pytest collection; the proof's `--collect-only` run settles it in one command.

## Mini-requirements

1. `pyproject.toml` gains `[tool.pytest.ini_options] testpaths = ["tests"]`; `uv run pytest --collect-only -q` lists modules under `tests/` only and never descends into `.agents/`.
2. `.gitignore` gains, **outside** the HACF managed block, the lines `.cache/`, `*.sqlite`, `*.sqlite-journal`, `*.sqlite-wal`, `*.sqlite.partial` and `*.sqlite.lock`.
3. `git check-ignore --no-index -q .cache/index.sqlite` exits 0, and a database outside the repository (for example `/tmp/x.sqlite`) is **not** ignored by these rules.
4. `DATA_ATTRIBUTION.md` gains a **kaikki.org / Wiktextract** section stating: licence `CC-BY-SA-4.0` by provenance with attribution; that the determination is the person's decision on row `qitem-20261231070722-e98b036d505d83f7` (`kaikki-licence: "a"`), not a licence statement read from kaikki.org; and the obligation to attribute Wiktionary contributors and credit kaikki.org's extraction.
5. The "What this repository holds" table gains the derived SQLite index as `.cache/index.sqlite` — never committed, derived, `CC-BY-SA-4.0`.
6. No product code, dependency or schema change lands in this slice.

## 3. Implementation Plan (Task List)

- [x] Add the pytest `testpaths` block to `pyproject.toml` and confirm `uv run pytest tests/test_schema.py` still passes.
- [x] Add the six ignore lines outside the HACF managed block and confirm `git diff .gitignore` touches only the tail.
- [x] Write the kaikki.org section in `DATA_ATTRIBUTION.md`, quoting the row id and the decision, and stating no site read was performed.
- [x] Add the derived-index row to the holdings table.
- [x] Run the three proof commands and paste their output.

## 4. The Negative Space (Constraints)

- **DO NOT** edit inside the `# BEGIN/END HACF MANAGED BLOCK: gitignore` region; HACF rewrites it.
- **DO NOT** add a broad pattern such as `*.json`, `*.yaml` or `tests/` that could hide a product file.
- **DO NOT** claim a kaikki.org licence check that was not performed. The section records the person's decision and its row id; it does not say the site was read.
- **DO NOT** move the derived index into the "committed decks" row; it is never committed under any answer.
- **DO NOT** touch the dependency lists, ruff configuration or `requires-python`.
- **DO NOT** create `.cache/` in the repository: the ignore rules are the deliverable, not a directory.

## Proof contract

- [x] `uv run pytest --collect-only -q` exits 0 and lists only paths under `tests/`.
- [x] `uv run pytest tests/test_schema.py` exits 0 (no collection regression).
- [x] `git check-ignore --no-index -q .cache/index.sqlite` exits 0.
- [ ] `git check-ignore --no-index -q README.md` exits 1 (the rules do not over-match). An out-of-repository path such as `/tmp/vocabcard-elsewhere.sqlite` exits 128 (`fatal: … is outside repository`): git never consults the ignore rules for a path outside the worktree, so the in-repo pair — `.cache/index.sqlite` exits 0 and `README.md` exits 1 — is what proves both the match and the non-over-match, and no code change can make an out-of-repo path exit 1.
- [x] `DATA_ATTRIBUTION.md` contains the row id `qitem-20261231070722-e98b036d505d83f7` and the strings `CC-BY-SA-4.0`, `kaikki.org` and `.cache/index.sqlite`.
- [ ] `git diff --name-only f1e0c1b..6f9adc9` names exactly nine paths and nothing else: the three product files `pyproject.toml`, `.gitignore` and `DATA_ATTRIBUTION.md`, plus this slice's prescribed framework bookkeeping writes — `missions/release-0.2.0/NOTES.md`, `missions/release-0.2.0/PROGRESS.md`, `missions/release-0.2.0/mission.yaml`, `missions/release-0.2.0/slices/01-preconditions/PROGRESS.md`, `missions/release-0.2.0/slices/01-preconditions/SPEC.md` and `spec/compiled/architecture.yml`. The range is fixed to this build, so the assertion is re-runnable after the commit; a re-execution of the slice fixes `<sha>` at that build's last commit.

## Replan (R-25, 2026-12-31)

Proof contract items 4 and 6 were reworded because both were unsatisfiable as written, whatever the
build did; neither was a build defect. The audit ran the build `f1e0c1b..6f9adc9` (commits `2d80ad1`,
`6f9adc9`) and ruled mini-requirements 1–6, all five task boxes, the negative space and proof items
1, 2, 3 and 5 met, failing the slice on these two items alone — loop record
`~/.hacf/vocabcard-hacf/loops/hacf-loop-01-preconditions.md` (verdict FAIL, Iteration 2 of 5,
`f1e0c1b..6f9adc9`) and audit row `qitem-20261231072417-f290a20c`.

*Item 4* asked that `git check-ignore --no-index -q /tmp/vocabcard-elsewhere.sqlite` exit 1. Git
refuses any path outside the worktree with exit 128 (`… is outside repository`) and never consults
the ignore rules for it, so no `.gitignore` content can make that sentence true. The non-over-match
is proved in-repo instead: `README.md` exits 1 while `.cache/index.sqlite` exits 0, and the 128
behaviour is stated rather than asserted as a pass.

*Item 6* asked that `git diff --name-only` name exactly the three product files. That is a
pre-commit assertion: after the slice commit the same command prints an empty list with exit 0, so
neither the builder's tick nor the audit's re-run could be grounded in it. It is restated against
the fixed build range `f1e0c1b..6f9adc9`, which names the three product files plus the framework's
prescribed bookkeeping writes and nothing else.

The amendments narrow neither requirement's intent: item 4 still requires the ignore rules not to
over-match and item 6 still requires exactly the three product files to have changed. No product
file, mini-requirement or other proof item changes. Mission trade-off log: **R-25**.

## Source material

- `missions/release-0.2.0/SPEC.md` §5.2, §5.13 (R-01, R-03), §5.14, §8 (US10)
- `spec/active/Draft_PRD.md` §5.11 A1–A3
- Person row `qitem-20261231070722-e98b036d505d83f7`, `kaikki-licence: "a"`
- Person row `qitem-20261231070919-2a75362c8b16581c`, `index-location: "b"`
- Loop record `~/.hacf/vocabcard-hacf/loops/hacf-loop-01-preconditions.md` (audit FAIL,
  `f1e0c1b..6f9adc9`); audit row `qitem-20261231072417-f290a20c`; mission §5.13 R-25

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- (none)
