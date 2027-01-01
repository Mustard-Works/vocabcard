# PROOF - OPR.0.6.0.5 v0.6.0 slice 05 — the 6-8 starter deck

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

**Start `76e1c43`.** Requirements 1–5: the 32-card 6-8 deck built through the chain, silent under the rule
at B=309, presented as one batch with its per-card previews and its provenance reachable by path.
**Nothing is sealed**, and every item that needs the owner's sign-off — the seal, the verify run, G4, the
sheet and its `fit_report.json`, the README — is still open. `proof/05-qa.md` carries the pair table, the
rule run, the preview paths, the provenance pointers, five cards flagged for reading oddly, and the
blast radius.

| Proof contract item | State |
|---|---|
| `validate.py examples/6-8/deck.yaml` exit 0, pasted | **done** — §2, rc 0 with no output |
| `lint.py --allow-draft` before the sign-off and `lint.py --strict` after the seal, both pasted, the second silent | **half** — §2 has the `--allow-draft` run (silent); G4 needs the seal |
| The owner's batch sign-off, quoted verbatim, with its reference — and the previews that preceded it, by path | **pending** — the previews exist (§3); the sign-off is TJ's |
| `approval_hash.py --write` output, and the verify run showing non-null hashes | **pending** — the seal follows the sign-off |
| `fit_report.json` `pass: true` for the rendered sheet, with the widest card's character total beside B=309 | **pending** — after the seal; the widest card today is `vaccine` at 230 of 309 |
| `examples/6-8/README.md`, quoted, with its licence line and its "fits the cell, not 6-8 language" sentence | **pending** — requirement 9 |

## Artifacts

- proof/05-qa.md - qa PASS: Thirty-two 6-8 cards through the chain, validate 0 and lint --allow-draft silent at B=309 with vaccine widest at 230, thirty-two previews rendered before the sign-off, provenance reachable by path with the definition's sense ids kept apart from the example's content match, five odd-reading cards flagged and the radius on starter_decks - nothing sealed.

## Residue / caveats

- **Five cards read oddly and are flagged, not kept silently**: `orbit` picks the political sense,
  `latitude`'s definition is ungrammatical and its example a figurative fragment, `compass`'s definition
  lacks a full stop and its example is figurative, `whisper`'s example uses the verb against a noun
  definition, and `habitat`'s example shifts to a space habitat. The rule is a fit claim; the sign-off is
  where a replacement is chosen, as it was for slice 04.
- **The sense ids recorded are the definitions'.** An example's sense is matched by content — the index's
  `examples` table is keyed by the word and has no sense column — and the artifact says so rather than
  implying a stored link.
- **The previews are outside the repository** (`~/.hacf/vocabcard-hacf/data/proof/OPR.0.6.0.5/`): a
  rendered card carries CC-BY-SA-4.0 Wiktionary text and `REUSE.toml` would annotate a `missions/**` file
  MIT.
- **The sheet cannot be rendered before the seal**, and the refusal is the correct behaviour.
- **The ref minted by `hyper_spec.py proof` does not hold the artifact** (it snapshots first); the ref at
  this slice's commit, named in the hand-back, does.
