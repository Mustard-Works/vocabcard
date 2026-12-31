# Progress - 01-preconditions

> Current state and retained outcomes for this slice. `hyper_spec.py progress` regenerates
> "Current state" and appends to "Outcomes"; never rewrite an Outcomes line.

## Current state

<!-- BEGIN HACF GENERATED: current-state -->
- hacf_status: executed
- status: active
- last event: 2026-12-31T07:20:04+00:00 executed
<!-- END HACF GENERATED: current-state -->

## Outcomes

- 2026-12-31T07:17:13+00:00 compiled - created by hyper_scope.py slice create
- 2026-12-31T07:20:03+00:00 executing - escape_tracking: v1 Slice OPR.0.2.0.1 (preconditions) execution started on feature/v0.2.0 from Start f1e0c1b. Files in scope: pyproject.toml, .gitignore, DATA_ATTRIBUTION.md.
- 2026-12-31T07:20:04+00:00 executed - Slice OPR.0.2.0.1 (preconditions) executed on feature/v0.2.0, Start f1e0c1b. Proof runs: job=v020-preconditions-01 rc=0 at=2026-12-31T07:19:43Z (uv run pytest --collect-only -q: 63 tests, tests/ only) job=v020-preconditions-01 rc=0 at=2026-12-31T07:19:45Z (uv run pytest --collect-only -q, repeat with captured rc) job=v020-preconditions-01 rc=0 at=2026-12-31T07:19:48Z (uv run pytest tests/test_schema.py: 63 passed) run=manual rc=0 (git check-ignore --no-index -q .cache/index.sqlite) run=manual rc=128 (git check-ignore --no-index -q /tmp/vocabcard-elsewhere.sqlite: fatal, path outside repository) Deviations for the auditor: 1. Proof "check-ignore /tmp/vocabcard-elsewhere.sqlite exits 1" is malformed: git refuses absolute paths outside the repository with exit 128 ("is outside repository"). Not worked around. 2. "git diff --name-only names exactly three files" names five: two mission SPEC.md files carry another seat's uncommitted prose edits (unstaged, untouched by this slice).
