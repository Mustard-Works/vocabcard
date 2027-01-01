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

## Artifacts

- proof/06-qa.md - qa PASS: Thirty-two 9-12 cards through the chain, validate 0 and lint --allow-draft silent at B=309 with context widest at 223, thirty-two previews before the sign-off, provenance reachable by path with definition sense ids kept apart from the example content match, and nine odd-reading cards flagged - stimulus a sense mismatch, paradox a dialogue, motive and bias heavy register, plus clumsy source grammar - nothing sealed.

## Residue / caveats

- **Nine cards pass the rule and read oddly**: `stimulus` (definition technical, example economic — a sense
  mismatch), `paradox` (a two-speaker dialogue), `motive` and `bias` (a killing; capital punishment and
  race), `inherit` (a definition that is not a sentence), `prevalent` and `scarce` (clumsy source grammar),
  `context` (a long example with the source's typo), `resilient` (a four-word example). The sign-off is
  where a replacement is chosen, as on slices 03–05.
- **The sense ids recorded are the definitions'**; an example's sense is matched by content, because the
  `examples` table is keyed by the word and has no sense column.
- **The previews are outside the repository** (`~/.hacf/vocabcard-hacf/data/proof/OPR.0.6.0.6/`): a rendered
  card carries CC-BY-SA-4.0 text and `REUSE.toml` would annotate a `missions/**` file MIT.
- **The sheet cannot precede the seal**, and the renderer's refusal is the correct behaviour.
- **The ref minted by `hyper_spec.py proof` does not hold the artifact** (it snapshots first); the ref at
  this slice's commit, named in the hand-back, does.
