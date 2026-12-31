# Scope is measured against a recorded untracked baseline

**Finding:** R-12, R-16 and R-18 — the scope metric was false before the build (`.claude/`, 53
untracked files) and after any test run (`.pytest_cache/`, `.ruff_cache/`, `.venv/`); the
"no network at build or test time" sentence was false because `uv sync` and `uvx reuse` use the
network; and the counts were stale.

**Decision:** Record `git status --porcelain` as the pre-build baseline; extend `.gitignore` outside
the HACF managed block with `.venv/`, `__pycache__/`, `.pytest_cache/`, `.ruff_cache/`, `.coverage`,
`dist/`, `*.egg-info/`, `.claude/`; define scope as "no tracked path outside §5.2 and an unchanged
untracked baseline"; narrow the network constraint to runtime; re-measure counts at audit.

**Why:** A metric that cannot pass as written forces a rushed ignore-list edit or a false audit
failure, and an imprecise network constraint invites the wrong workaround.

**Owner:** resolve (mission trade-off log R-12, R-16, R-18).
