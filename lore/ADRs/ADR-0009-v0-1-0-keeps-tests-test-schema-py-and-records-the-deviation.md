# v0.1.0 keeps tests/test_schema.py and records the deviation

**Finding:** R-11 (Medium) — the handoff and SPEC §5.2 name `tests/test_schema.py`, while
`.agents/rules/testing.md` puts unit tests under `tests/unit/`; the draft deferred the conflict.

**Decision:** v0.1.0 keeps `tests/test_schema.py` because the milestone's acceptance criterion names
it exactly. The deviation from the `tests/unit/` convention is recorded, and v0.2.0 must either add
a CI/test glob covering both directories or migrate the file.

**Why:** An undecided deviation becomes a permanent exception or a silent loss of test coverage.

**Owner:** resolve (mission trade-off log R-11).
