# PROOF - OPR.0.6.0.4 v0.6.0 slice 04 — the 3-5 starter deck

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

**Start `48c0ed0`.** This round is requirements 1–5: the 24-card 3-5 deck built through the chain,
silent under the rule at B=281, presented as one batch with its per-card previews and its provenance
reachable by path. **Nothing is sealed**, and every item that needs the owner's sign-off — the seal,
the verify run, G4, the sheet and its `fit_report.json`, the README — is still open. `proof/04-qa.md`
carries the deck, the rule run, the preview paths, the provenance pointers, five cards flagged for
reading oddly, and the blast radius.

| Proof contract item | State |
|---|---|
| `validate.py examples/3-5/deck.yaml` exit 0, pasted | **done** — §2, rc 0 with no output |
| `lint.py --allow-draft` before the sign-off and `lint.py --strict` after the seal, both pasted, the second silent | **half** — §2 has the `--allow-draft` run (silent); G4 needs the seal |
| The owner's batch sign-off, quoted verbatim, with its reference — and the previews that preceded it, by path | **pending** — the previews exist (§3); the sign-off is TJ's |
| `approval_hash.py --write` output: 20 cards stamped, and the verify run showing non-null hashes | **pending** — the seal follows the sign-off |
| `fit_report.json` `pass: true` for the rendered sheet, with the widest card's character total beside B=281 | **pending** — after the seal; the widest card is `weather` at 200 of 281 |
| `examples/3-5/README.md`, quoted, with its licence line and its "fits the cell, not 3-5 language" sentence | **pending** — requirement 9 |

The batch's provenance is reachable from the presentation by path, as requirement 5 asks: the deck at
`plugins/vocabcard/skills/vocab-core/examples/3-5/deck.yaml`, and the hand-off file's
"PROVENANCE, keyed by word" section — named, not transcribed.

## Artifacts

- proof/04-qa.md - qa PASS: Twenty-four 3-5 cards built through the chain, validate 0 and lint --allow-draft silent at B=281 with weather widest at 200, twenty-four previews rendered before the sign-off, provenance reachable by path, five odd-reading cards flagged, and the radius flagged on starter_decks - nothing sealed.

## Residue / caveats

- **Five cards read oddly and are flagged, not kept silently** (`shadow` picks a political adjective
  sense, `bucket`'s example is the idiom "kicked the bucket", `ladder`'s example is not a sentence,
  `curious`'s example illustrates "strange", `travel`'s definition is circular). The rule is a fit
  claim; the sign-off is where a replacement is chosen, as it was for slice 03's `water` and `hat`.
- **The previews are outside the repository** (`~/.hacf/vocabcard-hacf/data/proof/OPR.0.6.0.4/`): a
  rendered card carries CC-BY-SA-4.0 Wiktionary text and `REUSE.toml` would annotate a `missions/**`
  file MIT.
- **The sheet cannot be rendered before the seal**, and the refusal is the correct behaviour; the deck
  README says so for the owner.
- **The dispatch's start sha was one commit behind** (`a19b8de` is the slice-09 audit close-out;
  `48c0ed0` is HEAD, and the recorded detail names both).
- **The ref minted by `hyper_spec.py proof` does not hold the artifact** (it snapshots first); the ref
  at this slice's commit, named in the hand-back, does.
