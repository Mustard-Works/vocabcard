# Progress - 03-supplements

> Current state and retained outcomes for this slice. `hyper_spec.py progress` regenerates
> "Current state" and appends to "Outcomes"; never rewrite an Outcomes line.

## Current state

<!-- BEGIN HACF GENERATED: current-state -->
- hacf_status: audited
- status: done
- last event: 2026-12-31T08:13:12+00:00 audited
<!-- END HACF GENERATED: current-state -->

## Outcomes

- 2026-12-31T07:17:13+00:00 compiled - created by hyper_scope.py slice create
- 2026-12-31T07:57:45+00:00 executing - Start: 33a3ece escape_tracking: v1
- 2026-12-31T08:00:53+00:00 executed
- 2026-12-31T08:05:38+00:00 audit_failed - Slice OPR.0.2.0.3 (03-supplements) audited on 33a3ece..4896792: FAIL — the build meets mini-requirements 1-8, all six task items, the negative space and proof items 1, 2, 3, 5, 6 and 7 (my own host-run uv run pytest tests/test_fetch_word.py -k "tatoeba or oewn or exclude or supplement": 9 passed, rc 0; full uv run pytest: 87 passed, rc 0; uv run ruff check . rc 0; uv run ruff format --check . rc 0; reuse: copyright 297/297 and licence 297/297, no MISSING section, unused exactly CC-BY-4.0/CC-BY-SA-4.0/CC0-1.0; independent exact-token build: "Plants"→plants not plant, "Plant"→plant, "planted"→neither; real-dump RSS 42→43 MiB with both synthetic supplements). Proof item 4 is unsatisfiable as worded — "Plants associates with plant" cannot hold under mini-requirement 3, mission §5.7 and ADR-0016, because casefold("Plants") is "plants", not "plant". The defect is the proof's wording, not the code; route a replan to reword item 4 and mission §5.7's identical prose (and drop .zip from §5.4), no builder fix. No real Tatoeba/OEWN archive exists, so the real-archive observed keys are owed, not fabricated. Loop: ~/.hacf/vocabcard-hacf/loops/hacf-loop-03-supplements.md (Iteration 2 of 5).
- 2026-12-31T08:07:51+00:00 executing - Start: 3f44af1 escape_tracking: v1
- 2026-12-31T08:09:11+00:00 executed
- 2026-12-31T08:13:12+00:00 audited
