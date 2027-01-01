# PROOF - OPR.0.6.0.9 v0.6.0 slice 09 — the batch sign-off paragraph, in the order the chain actually has

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

**Start `a32f67d`.** One paragraph of skill prose, rewritten to the order the chain actually has, and
the renderer's own refusal as the evidence that the old order could not be carried out. `proof/09-qa.md`
carries the paragraph before (`:48–53`) and after (`:48–61`) verbatim, the refusal line and its exit
code, and what was deliberately left alone.

| Proof contract item | Where it is answered |
|---|---|
| The paragraph before and after, with file and line, and the renderer's `card 1 is not approved … use --preview 1` line quoted as the reason the paragraph's old order could not be carried out | `proof/09-qa.md` §"before" / §"after" / §"the renderer's refusal" — the refusal produced against a copy of the k-2 deck with its twenty `approval_hash` values set back to `null`, exit 1, no output directory |

The human-edit licence reading (`vocab-draft/SKILL.md:141`) and the weekly-round rules are untouched,
and the text rule is still `lint.py`'s: the paragraph cites it one above rather than restating it.

## Artifacts

- proof/09-qa.md - qa PASS: The batch sign-off paragraph now says text and previews before the sign-off with the provenance reachable by name, the sheet with fit_report.json after the seal, and that the sheet cannot precede it - with the renderer's own refusal produced against an unsealed copy of the k-2 deck.
- proof/10-qa.md - qa PASS: Auditor's close: the batch paragraph carries requirement 1's four things with the unsealed-deck refusal reproduced by hand, both refs checked with git ls-tree, REUSE 563/563/563, and the radius skill_chain reconciled after the builder left it unflagged.

## Residue / caveats

- **This is a prose slice.** No code, deck, list, schema or `REUSE.toml` change: one paragraph in
  `vocab-draft/SKILL.md`, which is why the artifact is short.
- **The refusal was produced on a copy, and says so.** The only k-2 deck in the tree is sealed; the
  copy at `~/.hacf/vocabcard-hacf/data/proof/OPR.0.6.0.9/k-2-unsealed.yaml` resets the twenty
  `approval_hash` values to `null` and changes nothing else, so the refusal is the renderer's own line
  rather than a claim about it.
- **The proof ref does not hold the artifact.** `refs/hacf/kept/OPR.0.6.0.9-proof09` points at the
  candidate snapshot `ffaece6`, taken by `hyper_spec.py proof --candidate-sha auto` **before** it wrote
  `proof/09-qa.md`, so that tree contains no copy of it. The ref minted at this slice's commit — named
  in the hand-back — is the one that does.
