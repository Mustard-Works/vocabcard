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
hacf_status: executed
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
- [ ] `git check-ignore --no-index -q /tmp/vocabcard-elsewhere.sqlite` exits 1 (the rules do not over-match).
- [x] `DATA_ATTRIBUTION.md` contains the row id `qitem-20261231070722-e98b036d505d83f7` and the strings `CC-BY-SA-4.0`, `kaikki.org` and `.cache/index.sqlite`.
- [ ] `git diff --name-only` names exactly `pyproject.toml`, `.gitignore` and `DATA_ATTRIBUTION.md`.

## Source material

- `missions/release-0.2.0/SPEC.md` §5.2, §5.13 (R-01, R-03), §5.14, §8 (US10)
- `spec/active/Draft_PRD.md` §5.11 A1–A3
- Person row `qitem-20261231070722-e98b036d505d83f7`, `kaikki-licence: "a"`
- Person row `qitem-20261231070919-2a75362c8b16581c`, `index-location: "b"`

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- (none)
