# What was planned

Slice OPR.0.2.0.1 (`01-preconditions`) was compiled with proof contract item 4 asserting that
`git check-ignore --no-index -q /tmp/vocabcard-elsewhere.sqlite` exits 1, as the negative control
for the new `.cache/` ignore rules, and item 6 asserting that `git diff --name-only` names exactly
the three product files the slice writes.

# What forced the replan

Neither item could pass as written. git refuses a path outside the worktree before it consults the
ignore rules (`'/tmp/...' is outside repository`, exit 128), so no `.gitignore` content could
satisfy item 4. Item 6 was a pre-commit assertion: once the slice's own commit exists,
`git diff --name-only` prints an empty list with exit 0. The audit failed OPR.0.2.0.1 on those two
items alone and ruled every mini-requirement, task box, negative-space item and the other five
proof items met (loop record `hacf-loop-01-preconditions.md`, range `f1e0c1b..6f9adc9`).

# What changed

Commit `4a37cf6` (`HACF-Replan-Of: OPR.0.2.0.1`) reworded both items and changed no product file.
Item 4 now proves the non-over-match in-repo — `README.md` exits 1 while `.cache/index.sqlite`
exits 0 — and states git's exit 128 for an out-of-repo path rather than pretending it is a match
result. Item 6 is restated against the fixed range `f1e0c1b..6f9adc9`, which names the three
product files plus this slice's six framework bookkeeping writes and nothing else. The reworded
proof passed audit at `41af4a3`, and R-25 is logged in the mission trade-off log with its
seed-deviation row.
