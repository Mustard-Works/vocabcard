# What was planned

Slice OPR.0.1.0.2 (REUSE licensing layer and data attribution) was compiled with proof
contract 1 stating that `uvx --from 'reuse[charset-normalizer]' reuse lint` exits 0 over
the whole linted tree. Mini-requirement 1 at the same time required `LICENSES/` to hold
five licence texts — MIT, CC-BY-SA-4.0, CC-BY-4.0, CC0-1.0 and Apache-2.0 — while the
path group `plugins/vocabcard/skills/vocab-core/examples/**` was reserved as a CC-BY-SA
4.0 annotation holding no file in v0.1.0.

# What forced the replan

reuse 6.3.0 exits 1 when a text in `LICENSES/` is referenced by no file. At v0.1.0 no
file may reference CC-BY-4.0 (Open English WordNet), CC0-1.0 (Tatoeba) or CC-BY-SA-4.0
(decks): the source dumps are never committed, `examples/**` is reserved and empty, and
the person reserved CC-BY-SA 4.0 for future deck data (row
`qitem-20261231022216-bde6cb0f1a81b1a0`). Dropping the texts was not open either, because
`DATA_ATTRIBUTION.md` asserts the OEWN and Tatoeba obligations. The audit reproduced
reuse 6.3.0 exiting 1 with `Unused licenses:` naming exactly those three texts, and
failed the slice on that item alone while ruling every other mini-requirement met (loop
record `hacf-loop-02-reuse-licensing.md`, verdict FAIL, range `ad9078f..fadb60c`,
item `qitem-20261231060301-ede01a8b`). Exit 0 and the five texts could not both hold.

# What changed

Commit `14f6a05` (`HACF-Replan-Of: OPR.0.1.0.2`) amended proof contract 1 to an allow-list
gate and left every other mini-requirement and proof item unchanged: every `reuse lint`
SUMMARY criterion except the unused-licence notice must be zero, both SPDX fields must be
on every linted file, and `Unused licenses:` may name only the three texts the slice itself
reserves — a new unused text still fails. The proof records reuse 6.3.0, R-21 was logged in
the mission trade-off log with its seed deviation row, and no product file changed: `LICENSE`,
`LICENSES/**`, `REUSE.toml` and `DATA_ATTRIBUTION.md` are byte-identical to `fadb60c`. The
re-execution at `14f6a05` passed the amended gate (reuse 6.3.0 exit 1, every other SUMMARY
criterion zero, 236/236 files carrying both SPDX fields), and the slice passed audit at
`33642c3`.
