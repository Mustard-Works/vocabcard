# PROOF - OPR.0.6.0.6 v0.6.0 slice 06 — the 9-12 starter deck

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

**Start `cb1adb5`.** Requirements 1–5: the 32-card 9-12 deck built through the chain, silent under the rule
at B=309, presented as one batch with its per-card previews and its provenance reachable by path. **Nothing
is sealed**; the seal, the verify run, G4, the sheet and the README wait on the owner's sign-off.
`proof/06-qa.md` carries the pair table, the rule run, the preview paths, the provenance pointers, nine cards
flagged for reading oddly, and the blast radius.

| Proof contract item | State |
|---|---|
| `validate.py examples/9-12/deck.yaml` exit 0, pasted | **done** — §2, rc 0 with no output |
| `lint.py --allow-draft` before the sign-off and `lint.py --strict` after the seal, both pasted, the second silent | **half** — §2 has the `--allow-draft` run (silent); G4 needs the seal |
| The owner's batch sign-off, quoted verbatim, with its reference — and the previews that preceded it, by path | **pending** — the previews exist (§3); the sign-off is TJ's |
| `approval_hash.py --write` output, and the verify run showing non-null hashes | **pending** — after the sign-off |
| `fit_report.json` `pass: true`, with the widest card's character total beside B=309 | **pending** — after the seal; the widest today is `context` at 223 of 309 |
| `examples/9-12/README.md`, quoted, with its licence line and its "fits the cell, not 9-12 language" sentence | **pending** — requirement 9 |

**Round 2 closes the slice.** TJ answered with the fourth option at `2027-01-01T10:44:17Z` on
`qitem-20270101104423-8224c78f70453d9b` — *"Fix the five, seal the four as they stand"* — and
`proof/06-qa-r2.md` carries the five reselections with their sense ids, `bias`'s political constraint
recorded as a constraint, the four source defects named as shipped, the first seal on 32 cards with 32 of 32
matches, G4 silent, and the sheet's own figures: `pass: true`, `pages: 8`, `colophon_clearance_in: 0.2448`
against the report's `0.2` floor, `cite` widest at 222 of 309.

## Artifacts

- proof/06-qa.md - qa PASS: Thirty-two 9-12 cards through the chain, validate 0 and lint --allow-draft silent at B=309 with context widest at 223, thirty-two previews before the sign-off, provenance reachable by path with definition sense ids kept apart from the example content match, and nine odd-reading cards flagged - stimulus a sense mismatch, paradox a dialogue, motive and bias heavy register, plus clumsy source grammar - nothing sealed.
- proof/06-qa-r2.md - qa PASS: TJ's fourth-option answer is quoted verbatim; five cards reselected from source rows - stimulus at sense 37711, motive 3459, context 2185, resilient Tatoeba 9988290, bias 6132 with its political constraint recorded - then a first seal stamping thirty-two cards, thirty-two matches, G4 silent, and a sheet gating true on eight pages with cite widest at 222/309; four source defects are named as shipped.
- proof/07-qa.md - qa PASS: Auditor's close: the five 9-12 fixes byte-identical to their sense rows (bias in 6132's own examples_json), the four defects named, a first seal of 32 unique hashes with none carried, G4 silent, the sheet 222/309 on eight pages, REUSE 580/580/580, and starter_decks clean with four decks.

## Residue / caveats

- **Five of the nine flagged cards were fixed by selection** (`06-qa-r2.md`): `stimulus` (sense 37711),
  `motive` (3459), `context` (2185), `resilient` (Tatoeba `9988290`) and `bias` (6132).
- **`bias` still carries a political register, by recorded choice**: every source sentence for the word is
  political, the international-centre sentence is the mildest, and the owner chose to ship it rather than
  lose the word. The README states that plainly.
- **Four ship with their defects named**, because the only repair would be authoring: `paradox` (a
  two-speaker argument as the example), `inherit` (a fragment gloss), `prevalent` ("at" for "in"),
  `scarce` (a clumsy gloss).
- **The sense ids recorded are the definitions'**; an example's sense is matched by content, because the
  `examples` table is keyed by the word and has no sense column.
- **The previews are outside the repository** (`~/.hacf/vocabcard-hacf/data/proof/OPR.0.6.0.6/`): a rendered
  card carries CC-BY-SA-4.0 text and `REUSE.toml` would annotate a `missions/**` file MIT.
- **The sheet cannot precede the seal**, and the renderer's refusal is the correct behaviour.
- **The ref minted by `hyper_spec.py proof` does not hold the artifact** (it snapshots first); the ref at
  this slice's commit, named in the hand-back, does.
