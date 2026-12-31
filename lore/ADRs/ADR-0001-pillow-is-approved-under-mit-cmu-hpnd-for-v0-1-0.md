# Pillow is approved under MIT-CMU/HPND for v0.1.0

**Finding:** R-01 (Blocker) — Pillow's declared licence is MIT-CMU, the Historical Permission
Notice and Disclaimer (HPND), which is on neither the project's safe list nor its unsafe list, so
the licence-first rule made it unsafe until the person said otherwise.

**Decision:** The person accepted MIT-CMU/HPND for Pillow. Pillow stays pinned in the v0.1.0 dev
group and enters `uv.lock`; the safety verdict is the person's, not the builder's.

**Evidence:** Pillow 13.0.0, `license_expression: MIT-CMU`, read from
`https://pypi.org/pypi/Pillow/json` on 2026-12-31. Person answer row
`qitem-20261231021938-3e7cc806a4df34a7`, `pillow-licence: "a"`, answered 2026-12-31T02:22Z.

**Why:** The licence-first rule says anything on neither list is not safe until the person says
otherwise; the draft PRD's claim that every dependency is on the safe list was false. The build
re-records the locked version and licence so no later audit repeats a fabricated check.

**Owner:** person, row `qitem-20261231021938-3e7cc806a4df34a7`.
