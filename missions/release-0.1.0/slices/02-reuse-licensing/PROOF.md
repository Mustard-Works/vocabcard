# PROOF - OPR.0.1.0.2 REUSE licensing layer and data attribution

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

Range re-executed: `14f6a05` (Start, the R-21 replan) to the build commit on `feature/v0.1.0`.
The product files of `fadb60c` are unchanged; this round records the gate under the amended
allow-list contract (SPEC `## Replan (R-21, 2026-12-31)`, mission trade-off R-21).

**The gate.** `uvx --from 'reuse[charset-normalizer]' reuse lint`, run at the repository root
through the host runner as
`python3 "<rig>/bin/hacf-host.py" job run --job v010-reuse-02b -- uvx --from 'reuse[charset-normalizer]' reuse lint`
→ exit **1** (`job=v010-reuse-02b rc=1`). `reuse, version 6.3.0` (`job=v010-reuse-02b-version rc=0`).
Exit 1 is the expected outcome under proof contract 1, which the R-21 replan amended from
"exits 0": reuse 6.3.0 exits 1 whenever a text in `LICENSES/` is unused, and no v0.1.0 file may
consume the three reserved texts.

SUMMARY lines verbatim:

```text
* Bad licenses: 0
* Deprecated licenses: 0
* Licenses without file extension: 0
* Missing licenses: 0
* Unused licenses: CC-BY-4.0, CC-BY-SA-4.0, CC0-1.0
* Used licenses: Apache-2.0, MIT
* Read errors: 0
* Invalid SPDX License Expressions: 0
* Files with copyright information: 236 / 236
* Files with license information: 236 / 236
```

`Unused licenses:` names only the three reserved texts of the allow-list (`CC-BY-4.0`,
`CC0-1.0`, `CC-BY-SA-4.0`); every other criterion is zero and both file counts are the linted
file count, so the amended gate passes.

**Proof contract, item by item** (all boxes ticked in SPEC.md):

1. Gate exit 1 with only the allow-listed unused texts, all other criteria zero, 236 / 236 files
   carrying both SPDX fields; reuse 6.3.0 and the exact command recorded above.
2. `REUSE.toml` has four `[[annotations]]` blocks, each carrying both `SPDX-FileCopyrightText`
   and `SPDX-License-Identifier`; the lint reports `Missing licenses: 0` and
   `Files with license information: 236 / 236`, so no file is unlicensed or ambiguous.
3. `LICENSES/` holds `Apache-2.0.txt`, `CC-BY-4.0.txt`, `CC-BY-SA-4.0.txt`, `CC0-1.0.txt` and
   `MIT.txt`; `LICENSE` opens "MIT License / Copyright (c) 2026 VocabCard contributors".
4. The `.agents/schemas/openrig/**` block is `SPDX-License-Identifier = "Apache-2.0"` with
   `SPDX-FileCopyrightText = "Copyright 2026 Mike Schwarz"`, placed after the broader
   `.agents/**` MIT block because reuse applies the last matching block.
5. `DATA_ATTRIBUTION.md` records Wiktionary (CC BY-SA 4.0), OEWN (CC BY 4.0, derived from
   Princeton WordNet) and Tatoeba (CC0 1.0), each with its source URL and the read date
   2026-12-31, and states that the source dumps are never committed.
6. The reserved block `plugins/vocabcard/skills/vocab-core/examples/**` is `CC-BY-SA-4.0` and
   no file exists at that path in v0.1.0 (`git ls-files` returns 0 paths).

## Artifacts

No C1 artifact yet. This round's evidence is the gate run recorded above; the slice's `qa`
artifact is the audit's, written with `hyper_spec.py proof` when the slice is judged.
- proof/01-qa.md - qa PASS: reuse 6.3.0 lint exits 1 with only the three allow-listed unused texts and 236/236 files carrying both SPDX fields (job=v010-audit-02b rc=1); ruff check, ruff format --check and uv sync --locked all exit 0 on 33642c3.

## Residue / caveats

- The gate exits 1 by contract, not by defect. A future `reuse` release that stops failing on
  unused texts would make the exit code 0 without changing anything else; the SUMMARY numbers
  above, not the exit code alone, are what the contract judges.
- The three reserved licence texts stay unreferenced until OEWN, Tatoeba or deck data is
  committed to the repository (v0.2.0 or later); a *new* unused text would fail the gate.
