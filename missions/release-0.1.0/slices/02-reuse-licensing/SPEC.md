---
id: OPR.0.1.0.2
slice: 02-reuse-licensing
mission: release-0.1.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Declare every linted path's licence and copyright, and state the attribution the product owes, so reuse lint passes and no annotation asserts something false."
depends_on: [OPR.0.1.0.1]
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: audit_failed
node_id: reuse_licensing
parent: vocabcard
hacf_touches: [LICENSE, LICENSES/, REUSE.toml, DATA_ATTRIBUTION.md]
hacf_oracle: [[uvx, "--from", "reuse[charset-normalizer]", reuse, lint]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: REUSE licensing layer and data attribution

## Intent

Declare every linted path's licence and copyright, and state the attribution the product owes, so `reuse lint` passes and no annotation asserts something false.

## Covers

US1

## 1. The Confidence Mandate

**Score: 9/10.** The path groups, licences and copyright lines are fixed by mission §5.7 and were read from the tree (HACF's MIT, the OpenRig `NOTICE`'s Apache-2.0, the person's Q4). The attribution checks are recorded with URL and date. The CC-BY-SA 4.0 deck reservation is approved by the person as an exception to the safe list (mission R-04, `ccbysa-decks: "a"`).

## Mini-requirements

1. `LICENSE` holds the MIT text; `LICENSES/` holds MIT, CC-BY-SA-4.0, CC-BY-4.0, CC0-1.0 and Apache-2.0 verbatim, copied from SPDX or the local `NOTICE`/`LICENSE` texts, not rewritten by hand.
2. `REUSE.toml` (version 1) carries the mission §5.7 path groups, each `[[annotations]]` block with **both** `SPDX-FileCopyrightText` and `SPDX-License-Identifier`.
3. `.agents/schemas/openrig/**` (including its `NOTICE`) is annotated **Apache-2.0**, `Copyright 2026 Mike Schwarz`; the rest of `.agents/**`, `AGENTS.md`, `CLAUDE.md`, `HACF-uninstall.sh`, `.agentignore`, `.gitignore` is MIT, `2026 Thomas Mustard`.
4. The product, `docs/handoff/**` and project-state groups are MIT, `2026 VocabCard contributors`; `plugins/vocabcard/skills/vocab-core/examples/**` is reserved `CC-BY-SA-4.0`.
5. `DATA_ATTRIBUTION.md` states the Wiktionary, OEWN and Tatoeba obligations with the checked source URL and date (mission §5.7), and says the dumps are never committed.

## 3. Implementation Plan (Task List)

- [x] Write `LICENSE` and the five `LICENSES/*.txt` texts.
- [x] Write `REUSE.toml` with one block per §5.7 path group, copyright in each.
- [x] Confirm the `.agents/schemas/openrig/NOTICE` and `.claude/plugins/openrig-core/LICENSE` texts agree on Apache-2.0 before copying.
- [x] Write `DATA_ATTRIBUTION.md` from the recorded checks; do not add a claim without a check.
- [x] Run `reuse lint`; if it reports a path, add it to the correct group rather than a catch-all.
- [x] Record the reuse version and command in the proof.

## 4. The Negative Space (Constraints)

- **DO NOT** use a `path = "**"` catch-all that would later mislabel the CC-BY-SA deck data.
- **DO NOT** declare `.agents/schemas/openrig/**` MIT; its `NOTICE` says Apache-2.0.
- **DO NOT** add `reuse` as a project dependency.
- **DO NOT** commit any third-party dump (kaikki, WordNet, Tatoeba); only derived decks are committed.
- **DO NOT** assert an attribution licence without the recorded check (R-14).
- **DO NOT** edit the HACF managed `.gitignore` block.

## Proof contract

- [ ] The licence gate is `uvx --from 'reuse[charset-normalizer]' reuse lint` at the repository root, and it passes when the SUMMARY reads `Bad licenses: 0`, `Deprecated licenses: 0`, `Licenses without file extension: 0`, `Missing licenses: 0`, `Read errors: 0`, `Invalid SPDX License Expressions: 0`, `Files with copyright information` and `Files with license information` each equal the linted file count (236 / 236 at the build under audit, `fadb60c`), and its only non-zero line is `Unused licenses:` naming texts drawn from the allow-list `CC-BY-4.0`, `CC0-1.0`, `CC-BY-SA-4.0` — the three reserved for OEWN, Tatoeba and deck data that no v0.1.0 file may consume; reuse 6.3.0 exits 1 on an unused text, so that exit 1 is the expected outcome. Any other unused licence text, any other failing criterion, or any file missing either SPDX field fails the gate. The proof records reuse **6.3.0** and the exact command.
- [ ] Every `[[annotations]]` block in `REUSE.toml` has both SPDX fields; `reuse lint` shows zero unlicensed and zero ambiguous.
- [ ] `LICENSES/` holds five texts; `LICENSE` is MIT.
- [ ] `REUSE.toml` names `.agents/schemas/openrig/**` Apache-2.0 with `Copyright 2026 Mike Schwarz`.
- [ ] `DATA_ATTRIBUTION.md` lists Wiktionary (CC-BY-SA 4.0), OEWN (CC BY 4.0, plus Princeton WordNet), Tatoeba (CC0 1.0), each with URL and read date, and states the dumps are never committed.
- [ ] The reserved `examples/**` block is CC-BY-SA 4.0 and holds no file in v0.1.0.

## Replan (R-21, 2026-12-31)

Proof contract 1 was amended because its first wording — "`reuse lint` exits 0" — could not hold
together with mini-requirement 1, proof contract 6 and the negative space. reuse 6.3.0 exits 1
when a text in `LICENSES/` is referenced by no file, and no v0.1.0 file may consume `CC-BY-4.0`
(OEWN), `CC0-1.0` (Tatoeba) or `CC-BY-SA-4.0` (decks): the dumps are never committed, and
`plugins/vocabcard/skills/vocab-core/examples/**` is reserved and empty. The audit recorded that
contradiction as the slice's only unmet item and ruled mini-requirements 1–5 met — loop file
`~/.hacf/vocabcard-hacf/loops/hacf-loop-02-reuse-licensing.md` (verdict FAIL, range
`ad9078f..fadb60c`, item `qitem-20261231060301-ede01a8b`). Dropping the texts is not open: the
person reserved CC-BY-SA 4.0 for deck data (row `qitem-20261231022216-bde6cb0f1a81b1a0`,
`ccbysa-decks: "a"`) and `DATA_ATTRIBUTION.md` asserts the OEWN (CC BY 4.0) and Tatoeba (CC0 1.0)
obligations, so mini-requirement 1 keeps all five texts.

The amendment therefore narrows the gate, it does not remove it: every `reuse lint` SUMMARY
criterion except the unused-licence notice must be zero, and that notice may name only the three
texts the slice itself reserves — a **new** unused text still fails. Every other mini-requirement
and proof item is unchanged and is re-judged as written. Mission trade-off log: **R-21**.

## Source material

- `missions/release-0.1.0/SPEC.md` §5.7, §5.12
- `.agents/schemas/openrig/NOTICE` (Apache-2.0, Copyright 2026 Mike Schwarz)
- `.claude/plugins/openrig-core/LICENSE` (Apache-2.0 text)
- `https://en.wiktionary.org/wiki/Wiktionary:Copyrights`, `https://raw.githubusercontent.com/globalwordnet/english-wordnet/main/LICENSE.md`, `https://tatoeba.org/en/downloads` (read 2026-12-31)
- Person answer row `qitem-20261231021010-7e84abba55f52bb5` (`reuse-toolchain: "a"`)
- Person answer row `qitem-20261231022216-bde6cb0f1a81b1a0` (`ccbysa-decks: "a"`)
- Loop record `~/.hacf/vocabcard-hacf/loops/hacf-loop-02-reuse-licensing.md` (audit FAIL,
  `ad9078f..fadb60c`); mission §5.11 R-21

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- OPR.0.1.0.1
