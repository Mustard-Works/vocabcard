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

**Round 3 closes the slice.** TJ answered both open questions at `2027-01-01T10:24:22Z` on
`qitem-20270101102428-30a7edce3e920715` — *"1. A"* and *"2. alloy"* — and `proof/05-qa-r3.md` carries the
swap (`latitude` out for `alloy`, sense 30618, 129 of 309, the list moved and the pool recorded both ways),
the first seal on 32 cards, 32 of 32 matches, G4 silent, and the sheet's own figures: `pass: true`,
`pages: 8`, `colophon_clearance_in: 0.2448` against the report's `0.2` floor, `vaccine` widest at 230 of
309. The superseded `10:12:40Z` "A" is cited nowhere.

## Artifacts

- proof/05-qa.md - qa PASS: Thirty-two 6-8 cards through the chain, validate 0 and lint --allow-draft silent at B=309 with vaccine widest at 230, thirty-two previews rendered before the sign-off, provenance reachable by path with the definition's sense ids kept apart from the example's content match, five odd-reading cards flagged and the radius on starter_decks - nothing sealed.
- proof/05-qa-r2.md - qa PASS: Four of the five flagged cards fixed by selection with their sense ids - orbit 10544, whisper 3401, compass 34690, habitat 35729 - each re-linted at 309; latitude escalated because the index has one ungrammatical sense and only a figurative fragment as an example. The A answer has no durable record, so nothing is sealed and no sheet is rendered.
- proof/05-qa-r3.md - qa PASS: TJ's 10:24:22Z answers are quoted verbatim and the 10:12:40Z A is superseded; latitude leaves for alloy (sense 30618) at 129/309 with the list moved and the pool recorded both ways, then a first seal stamping thirty-two cards, thirty-two matches, G4 silent, and a sheet gating true on eight pages with vaccine widest at 230/309 - every README figure read out of its own fit_report.json.
- proof/06-qa.md - qa PASS: Auditor's close: all 32 cards' definitions and examples byte-identical to a sense row or the examples table, a first seal of 32 unique hashes with none carried, G4 silent, the sheet 230/309 on eight pages, REUSE 575/575/575, and starter_decks reconciled with three decks.

## Residue / caveats

- **Five cards read oddly and were flagged; four are now fixed by selection** (`04-qa-r2.md`): `orbit`
  takes the astronomical sense (10544), `whisper` the verb sense (3401), `compass` the instrument sense
  with a directional example (34690), `habitat` the natural-habitat example (35729). **`latitude` is
  escalated, not fixed**: one sense (28464) with an ungrammatical gloss and only a figurative fragment
  as an example, so there is nothing to select — the options are a word swap or dropping the word.
- **Nothing is sealed and no sheet is rendered in this round**, for two reasons that each suffice: the
  "A" answer has no durable record (the owner's row is `blocked` with no answers), and A means fixing all
  five while one cannot be fixed.
- **`compass`'s definition still has no final full stop** — that is the source's own text and its other
  sense shares the shape; adding one would be authoring. The deck README says so beside the card.
- **`latitude` left the deck** by the owner's choice (`alloy`, sense 30618); the word list moved with it and
  `wordlists/README.md` records the exchange both ways.
- **The README's Printing table states each figure is read out of the shipped `fit_report.json`** and names
  the file — the defect slice 04 shipped twice.
- **The sense ids recorded are the definitions'.** An example's sense is matched by content — the index's
  `examples` table is keyed by the word and has no sense column — and the artifact says so rather than
  implying a stored link.
- **The previews are outside the repository** (`~/.hacf/vocabcard-hacf/data/proof/OPR.0.6.0.5/`): a
  rendered card carries CC-BY-SA-4.0 Wiktionary text and `REUSE.toml` would annotate a `missions/**` file
  MIT.
- **The sheet cannot be rendered before the seal**, and the refusal is the correct behaviour.
- **The ref minted by `hyper_spec.py proof` does not hold the artifact** (it snapshots first); the ref at
  this slice's commit, named in the hand-back, does.
