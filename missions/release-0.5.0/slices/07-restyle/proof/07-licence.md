---
slice: OPR.0.5.0.7
candidate_sha: 9bc31c7d06ab1c5cbcbe26f228d3647863b58abe
artifact_type: qa
verdict: PASS
money_evidence: "Licence gate: 490/490 files carry both SPDX fields, no MISSING
  COPYRIGHT section, only the three allow-listed texts unused; exit 1 is the
  amended gate, read from the counts."
---

# Audit — OPR.0.5.0.7 licence gate (run last, after the QA artifact)

- **Verdict:** PASS (licence gate)
- **Range judged:** `0e658fd..9bc31c7` on `feature/v0.5.0`; QA artifact `proof/07-qa.md`, close-out commit follows this file.
- **Command:** `hacf-host.py job run --job reuse-audit-07 -- uvx --with charset-normalizer reuse lint --json`
  (bare `uvx reuse` is broken on this host without `charset-normalizer`).

```text
job=reuse-audit-07 rc=? at=2027-01-01T02:51:36Z      run=manual rc=1
summary: files_total 490 · files_with_copyright_info 490 · files_with_licensing_info 490
used licenses: Apache-2.0, MIT, OFL-1.1
non_compliant: bad_licenses [] · deprecated_licenses [] · missing_licenses [] · read_errors []
               unused_licenses ['CC-BY-4.0', 'CC-BY-SA-4.0', 'CC0-1.0']
               missing_copyright_info [] · missing_licensing_info []
"MISSING COPYRIGHT" appears in the report: no
```

**The assertion, read from the counts, not the exit code.**

- **490 / 490 files carry copyright information**, and **490 / 490 carry licence information**.
- There is **no `MISSING COPYRIGHT INFORMATION` section**: `missing_copyright_info` and
  `missing_licensing_info` are both empty, and the string `MISSING COPYRIGHT` does not occur in the
  report.
- The only non-zero line is the three allow-listed texts unused (CC-BY-4.0, CC-BY-SA-4.0, CC0-1.0 —
  the same three the slice-06 gate recorded), so **exit 1 is the amended gate's expected outcome, not
  a defect**.

**What this slice added to the walk.** The new product path
`plugins/vocabcard/skills/vocab-restyle/SKILL.md` is walked like every other file: MIT via
`REUSE.toml`, copyright `SPDX-FileCopyrightText: 2026 VocabCard contributors`. The count moved
487 → 490 across `32a0cdd` (the slice-06 licence proof) and this close-out's own artefacts, and the
denominator was read, not assumed: the new file appears in the report by name, so a full denominator is
not hiding an unwalked path.

The licence check covers this slice; it does not re-decide any dependency, dataset or font licence.
