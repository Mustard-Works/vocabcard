---
slice: OPR.0.5.0.6
candidate_sha: 0e658fd1d11512940f28fbd63b67f22dda20e584
artifact_type: qa
verdict: PASS
money_evidence: "Licence gate: 487/487 files carry both SPDX fields, no MISSING
  COPYRIGHT section, only the three allow-listed texts unused; exit 1 is the
  amended gate, read from the counts."
---

# Audit — OPR.0.5.0.6 licence gate (run last, after the QA artifact)

- **Verdict:** PASS (licence gate)
- **Range judged:** `9c2356c..51a703e` on `feature/v0.5.0`; QA artifact `proof/06-qa.md`, close-out `0e658fd`.
- **Command:** `hacf-host.py job run --job reuse-audit-06 -- uvx --from 'reuse[charset-normalizer]' reuse lint`
  (bare `uvx reuse` is broken on this host without `charset-normalizer`).

```text
job=reuse-audit-06 rc=? at=2027-01-01T02:42:07Z      run=manual rc=1

# SUMMARY
* Bad licenses: 0
* Deprecated licenses: 0
* Licenses without file extension: 0
* Missing licenses: 0
* Unused licenses: CC-BY-4.0, CC-BY-SA-4.0, CC0-1.0
* Used licenses: Apache-2.0, MIT, OFL-1.1
* Read errors: 0
* Invalid SPDX License Expressions: 0
* Files with copyright information: 487 / 487
* Files with license information: 487 / 487
```

**The assertion.** Both SPDX counts are **487 / 487**, and there is **no `MISSING COPYRIGHT INFORMATION` section** — the report's only `#` sections are UNUSED LICENSES, SUMMARY and RECOMMENDATIONS, and `grep -c "MISSING COPYRIGHT"` returns **0**. The only non-zero SUMMARY lines are the three allow-listed unused texts (CC-BY-4.0, CC-BY-SA-4.0, CC0-1.0 — R-21's allow-list). **Exit 1 is the expected outcome of the amended gate, not a defect**; the gate is read from the two counts and the missing-section check, never from the exit code.

**What this slice added to the walk.** `plugins/vocabcard/skills/vocab-render/SKILL.md` is the one product path in the range; it is linted like every other file (487/487 covers it). OFL-1.1 is now a used licence (the v0.4.0 fonts), so the used set is Apache-2.0, MIT, OFL-1.1.

The licence check covers this slice; it does not re-decide any dependency, dataset or font licence.
