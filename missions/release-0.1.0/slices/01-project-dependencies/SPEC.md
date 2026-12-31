---
id: OPR.0.1.0.1
slice: 01-project-dependencies
mission: release-0.1.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Pin the locked Python environment and point every gate at it, on the declared 3.10 floor."
depends_on: []
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: compiled
node_id: project_dependencies
parent: vocabcard
hacf_touches: [pyproject.toml, uv.lock, ".gitignore"]
hacf_oracle: [[uv, sync, "--locked"], [uv, run, ruff, check, .], [uv, run, ruff, format, "--check", .], [uv, run, "--python", "3.10", python, "-c", "import jsonschema, ruamel.yaml"]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: Project dependencies and locked gates

## Intent

Pin the locked Python environment and point every gate at it, on the declared 3.10 floor.

## Covers

US5

## 1. The Confidence Mandate

**Score: 9/10.** The shape is fixed by `docs/handoff/v0.1.0.md`, the person's Q1/Q2 answers and three always-on rules. Pillow's MIT-CMU/HPND is approved by the person (mission R-01), so the dev group pins it here as the handoff requires; the builder records the locked version and licence. Everything else is a transcription.

## Mini-requirements

1. `pyproject.toml` exists with `requires-python = ">=3.10"`, runtime dependencies `jsonschema` and `ruamel.yaml`, a dev dependency group `pytest`, `ruff`, `Pillow`, `Playwright`, and `[tool.ruff]` exactly as `.agents/rules/python.md` gives it (line-length 100, select E/F/W/I/D, google docstrings, double quotes).
2. `uv.lock` is committed and `uv sync --locked` succeeds.
3. `.gitignore` gains `.venv/`, `__pycache__/`, `.pytest_cache/`, `.ruff_cache/`, `.coverage`, `dist/`, `*.egg-info/`, `.claude/` **outside** the HACF managed block; the managed block's bytes are unchanged.
4. The 3.10 floor resolves the runtime dependencies: `uv run --python 3.10 python -c "import jsonschema, ruamel.yaml"` exits 0.
5. No `requirements.txt` or `requirements-dev.txt` exists.

## 3. Implementation Plan (Task List)

- [ ] Record the pre-build `git status --porcelain` baseline in the proof.
- [ ] Write `pyproject.toml` per the rules; no requirements files.
- [ ] Run `uv sync`; commit the generated `uv.lock`.
- [ ] Append the ignore lines outside the managed block; verify its bytes are unchanged.
- [ ] Run the four commands in the proof contract and record each exit code.
- [ ] Re-record the locked versions and licences per the mission's §5.8 table.

## 4. The Negative Space (Constraints)

- **DO NOT** create `requirements.txt` or `requirements-dev.txt` (Q2).
- **DO NOT** edit the HACF managed `.gitignore` block.
- **DO NOT** name SUBTLEX-US anywhere (Q3).
- **DO NOT** add `reuse` to `pyproject.toml`; it is an external `uvx` tool.
- **DO NOT** create `.python-version`; the 3.10 floor is exercised with `uv run --python 3.10`.
- **DO NOT** import Pillow or Playwright; they are pinned, not used, in v0.1.0.

## Proof contract

- [ ] `uv sync --locked` exits 0; the proof records the command and exit code.
- [ ] `uv run ruff check .` exits 0.
- [ ] `uv run ruff format --check .` exits 0.
- [ ] `uv run --python 3.10 python -c "import jsonschema, ruamel.yaml"` exits 0.
- [ ] `git diff -- .gitignore` shows only additions outside the managed block; the managed block is byte-identical.
- [ ] `git status --porcelain` equals the recorded baseline plus exactly the §5.2 files.
- [ ] `test ! -e requirements.txt -a ! -e requirements-dev.txt`.
- [ ] `pyproject.toml` records the locked versions and licences in the mission's §5.8 table with the read date.

## Source material

- `missions/release-0.1.0/SPEC.md` §5.2, §5.8, §5.10, §5.12
- `docs/handoff/v0.1.0.md` ("Reuse / Dependency Boundaries")
- `.agents/rules/python.md`, `.agents/rules/testing.md`, `.agents/rules/package-management.md`
- Person answer rows `qitem-20261231014616-53f8108615169fd7`, `qitem-20261231021010-7e84abba55f52bb5`

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- (none)
