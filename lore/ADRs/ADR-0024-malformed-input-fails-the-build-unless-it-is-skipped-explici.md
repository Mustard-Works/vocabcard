# Malformed input fails the build unless it is skipped explicitly

**Finding:** R-11 (Medium) - one malformed line failed a multi-hour build with no resume or continue option.

**Decision:** The default stays fail-fast with `index_kaikki.py: <input>:<line>: <reason>` and no published index. `--skip-bad-lines` counts and reports skipped lines and records the count in `params_json`. Resume/checkpoint is deferred to v0.3.0, whose owner is a resolve replan, triggered by any move to the full dump.

**Evidence:** Mission OPR.0.2.0 sections 5.4, 5.13 R-11; Red Team R-11.

**Why:** A silent skip is how a partial index becomes a false claim; an explicit flag makes the operator choose, and the answered dump is small enough that resume is not yet worth its machinery.
