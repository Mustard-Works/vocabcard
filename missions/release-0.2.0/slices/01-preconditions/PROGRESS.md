# Progress - 01-preconditions

> Current state and retained outcomes for this slice. `hyper_spec.py progress` regenerates
> "Current state" and appends to "Outcomes"; never rewrite an Outcomes line.

## Current state

<!-- BEGIN HACF GENERATED: current-state -->
- hacf_status: audited
- status: done
- last event: 2026-12-31T07:28:18+00:00 audited
<!-- END HACF GENERATED: current-state -->

## Outcomes

- 2026-12-31T07:17:13+00:00 compiled - created by hyper_scope.py slice create
- 2026-12-31T07:20:03+00:00 executing - escape_tracking: v1 Slice OPR.0.2.0.1 (preconditions) execution started on feature/v0.2.0 from Start f1e0c1b. Files in scope: pyproject.toml, .gitignore, DATA_ATTRIBUTION.md.
- 2026-12-31T07:20:04+00:00 executed - Slice OPR.0.2.0.1 (preconditions) executed on feature/v0.2.0, Start f1e0c1b. Proof runs: job=v020-preconditions-01 rc=0 at=2026-12-31T07:19:43Z (uv run pytest --collect-only -q: 63 tests, tests/ only) job=v020-preconditions-01 rc=0 at=2026-12-31T07:19:45Z (uv run pytest --collect-only -q, repeat with captured rc) job=v020-preconditions-01 rc=0 at=2026-12-31T07:19:48Z (uv run pytest tests/test_schema.py: 63 passed) run=manual rc=0 (git check-ignore --no-index -q .cache/index.sqlite) run=manual rc=128 (git check-ignore --no-index -q /tmp/vocabcard-elsewhere.sqlite: fatal, path outside repository) Deviations for the auditor: 1. Proof "check-ignore /tmp/vocabcard-elsewhere.sqlite exits 1" is malformed: git refuses absolute paths outside the repository with exit 128 ("is outside repository"). Not worked around. 2. "git diff --name-only names exactly three files" names five: two mission SPEC.md files carry another seat's uncommitted prose edits (unstaged, untouched by this slice).
- 2026-12-31T07:23:54+00:00 audit_failed - Slice OPR.0.2.0.1 (preconditions) audited on f1e0c1b..6f9adc9: FAIL — two Proof contract items are unmet, both spec-wording defects, neither a build defect. Proof 4 is malformed: git check-ignore refuses any path outside the worktree with exit 128 ("is outside repository") and never returns 1 for it, so the sentence cannot be satisfied by any code change. Proof 6 is pre-commit only: git diff --name-only prints an empty list after the commit (rc 0). The build itself meets mini-requirements 1-6, all five task boxes, the negative space and proofs 1, 2, 3 and 5 on f1e0c1b..6f9adc9 (my own uv run pytest: 63 passed, rc 0; ruff check rc 0; ruff format --check rc 0; managed .gitignore block sha unchanged). Re-spec the two proofs; no builder fix. Loop: ~/.hacf/vocabcard-hacf/loops/hacf-loop-01-preconditions.md (Iteration 2 of 5).
- 2026-12-31T07:28:16+00:00 executing - Re-issued by the audit at close-out, after replan R-25 reworded proof items 4 and 6: the build is unchanged since 6f9adc9 and no code was written. The state machine allows audit_failed -> audited only through executing -> executed (hyper_engine.py records exactly this pair at its proof phase), so the audit records the lifecycle pair while re-attesting the amended proof contract over f1e0c1b..6f9adc9. Not a builder run.
- 2026-12-31T07:28:16+00:00 executed - Re-issued by the audit at close-out, after replan R-25 reworded proof items 4 and 6: the build is unchanged since 6f9adc9 and no code was written. The state machine allows audit_failed -> audited only through executing -> executed (hyper_engine.py records exactly this pair at its proof phase), so the audit records the lifecycle pair while re-attesting the amended proof contract over f1e0c1b..6f9adc9. Not a builder run.
- 2026-12-31T07:28:18+00:00 audited
