---
slice: OPR.0.5.0.8
candidate_sha: da825bff79bdd9bf3705488e48342e61f19c1429
artifact_type: qa
verdict: PASS
money_evidence: "Licence gate: 494/494 files carry both SPDX fields, no MISSING
  COPYRIGHT section, only the three allow-listed texts unused; exit 1 is the
  amended gate, read from the counts."
---

# Audit — OPR.0.5.0.8 licence gate (run last, after the QA artifact)

- **Verdict:** PASS (licence gate).
- **Range judged:** `ea179c9..da825bf` on `feature/v0.5.0`; the QA artifact
  `proof/08-qa.md` existed before this run, and the close-out commit follows this file.
- **Command:** `hacf-host.py job run --job reuse-audit-08-audit -- uvx --with charset-normalizer
  reuse lint --json` (bare `uvx reuse` is broken on this host without `charset-normalizer`).

```text
job=reuse-audit-08-audit rc=? at=2027-01-01T03:00:42Z      run=manual rc=1
summary: files_total 494 · files_with_copyright_info 494 · files_with_licensing_info 494
used licenses: Apache-2.0, MIT, OFL-1.1
non_compliant: bad_licenses [] · deprecated_licenses [] · missing_licenses [] · read_errors []
               unused_licenses ['CC-BY-4.0', 'CC-BY-SA-4.0', 'CC0-1.0']
               missing_copyright_info [] · missing_licensing_info []
"MISSING COPYRIGHT" appears in the report: no
```

**The assertion, read from the counts, never from the exit code** (`licence_gate.py`, rc=0):

- **494 / 494 files carry copyright information**, and **494 / 494 carry licence information**.
- There is **no `MISSING COPYRIGHT` section**: `missing_copyright_info` and `missing_licensing_info`
  are both empty and the string does not occur in the report.
- The only non-zero line is the three allow-listed texts unused (CC-BY-4.0, CC-BY-SA-4.0, CC0-1.0 —
  the same three the slice-06 and slice-07 gates recorded), so **exit 1 is the amended gate's
  expected outcome, not a defect**.

**The denominator was read, not assumed.** This slice's own files appear in the report **by name**:
`proof/08-walk.md`, `proof/08-static-checks.md` and `proof/08-qa.md`. Compared file set to file set,
the builder's licence report (493 files, before the QA artifact) and this one (494) differ by exactly
one entry — `proof/08-qa.md` — so a full denominator is not hiding an unwalked new path. This
licence artifact is the one file created **after** this run, so the next `status` walks 495; stated
here so one file is never silently outside the denominator.

The licence check covers this slice's files; it does not re-decide any dependency, dataset or font
licence.
