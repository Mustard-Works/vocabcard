# Every gate runs through the locked uv environment on the 3.10 floor

**Finding:** R-05 (High) — the gates were bare `pytest`/`ruff`, not `uv run pytest`/`uv run ruff`,
so the milestone could test an environment the lock does not describe, and nothing exercised the
declared 3.10 floor.

**Decision:** Every gate is `uv run …`; the floor is exercised with
`uv run --python 3.10 pytest tests/test_schema.py`; `uv sync --locked` proves the lock; no
`.python-version` file is created.

**Why:** `.agents/rules/testing.md` and `package-management.md` are binding and always on; a bare
`pytest` may be a global install with different package versions than `uv.lock`.

**Owner:** resolve (mission trade-off log R-05).
