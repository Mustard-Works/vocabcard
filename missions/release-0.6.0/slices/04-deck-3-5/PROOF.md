# PROOF - OPR.0.6.0.4 v0.6.0 slice 04 — the 3-5 starter deck

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

**Start `48c0ed0`**, with the presented batch at `d9375b3` and TJ's sign-off — verbatim **"A"** on
`qitem-20270101081147-7b58e00e7f68022c`, transition 4232 at `2027-01-01T09:26:09Z` — turning A into
the five flagged cards fixed before the seal. `proof/04-qa.md` covers the build and the presentation;
`proof/04-qa-r2.md` covers the five reselections, the seal, G4 and the sheet.

The five were fixed by **selection**, never authored: two take a different source sense (`shadow` from
the political adjective sense to noun sense 8810; `travel` from the circular "The act of traveling" to
verb sense 7173), and two take a different source example for the card's definition sense (`bucket`
1898, `curious` 23411). Every string is byte-identical to the source row, so `modified` is `false` and
no licence claim rests on text a seat wrote.

**The fifth, `ladder`, left the deck.** No complete-sentence example exists for it in any sense — sense
26228's `examples_json` is empty and every word-keyed row is a lowercase Open English WordNet clause —
so the owner chose **D** at `2027-01-01T09:51:40Z` on `qitem-20270101095147-cef82eaebe028875`: swap the
word, not the shape. `thunder` (sense 1049, 72 of 281) took `ladder`'s slot in the deck and in the
locked list, the card was re-approved with `--write --re-approve`, and the sheet re-rendered.
`proof/04-qa-r3.md` carries that round.

| Proof contract item | State |
|---|---|
| `validate.py examples/3-5/deck.yaml` exit 0, pasted | **done** — `04-qa.md` §2 and `04-qa-r2.md` §1, rc 0 both times |
| `lint.py --allow-draft` before the sign-off and `lint.py --strict` after the seal, both pasted, the second silent | **done** — `04-qa-r2.md` §2: `--allow-draft` silent before, `--strict` silent at G4 after |
| The owner's batch sign-off, quoted verbatim, with its reference — and the previews that preceded it, by path | **done** — "A", row `qitem-20270101081147-7b58e00e7f68022c`, transition 4232, `2027-01-01T09:26:09Z`; twenty-four previews at `~/.hacf/vocabcard-hacf/data/proof/OPR.0.6.0.4/render-preview/` |
| `approval_hash.py --write` output: the cards stamped, and the verify run showing non-null hashes | **done** — `04-qa-r2.md` §2: **24** cards stamped (the SPEC's "20" is the k-2 count carried into this slice's template), 24 unique hashes, 24 `match` |
| `fit_report.json` `pass: true` for the rendered sheet, with the widest card's character total beside B=281 | **done** — `04-qa-r2.md` §3: `pass: true`, 8 pages, `max_overflow_px 0`; `weather` 200 of 281, margin 81 |
| `examples/3-5/README.md`, quoted, with its licence line and its "fits the cell, not 3-5 language" sentence | **done** — `04-qa-r2.md` §4 and the file itself |

The batch's provenance is reachable from the presentation by path, as requirement 5 asks: the deck at
`plugins/vocabcard/skills/vocab-core/examples/3-5/deck.yaml`, and the hand-off file's
"PROVENANCE, keyed by word" section — named, not transcribed.

## Artifacts

- proof/04-qa.md - qa PASS: Twenty-four 3-5 cards built through the chain, validate 0 and lint --allow-draft silent at B=281 with weather widest at 200, twenty-four previews rendered before the sign-off, provenance reachable by path, five odd-reading cards flagged, and the radius flagged on starter_decks - nothing sealed.
- proof/04-qa-r2.md - qa PASS: TJ's A is quoted verbatim; five flagged cards reselected from source rows - two different senses, three different examples - each re-linted at 281, then validate 0, twenty-four cards sealed with twenty-four unique hashes all matching, G4 silent, fit_report pass:true on eight pages with weather widest at 200/281.
- proof/04-qa-r3.md - qa PASS: TJ's D is quoted verbatim; ladder leaves for thunder (sense 1049) through the chain at 72/281, the word list moves with it and the pool exchange is recorded both ways, then a re-approval stamping card 12, twenty-four of twenty-four hashes matching, G4 silent and a re-rendered sheet passing true with weather still widest at 200/281.
- proof/05-qa.md - qa PASS: Auditor's close: the Printing figures read from the shipped fit_report (0.2448 / 0.2 / 8 pages / weather 200 of 281), the residue says ladder is history, executed landed at 09:56:11Z, REUSE 569/569/569, and starter_decks reconciled.

## Residue / caveats

- **The five flagged cards were replaced, not accepted**: TJ chose A, which on this batch meant fixing
  them, and each fix is a source selection recorded with its sense id in `04-qa-r2.md` and the deck
  README.
- **`ladder` is history, not a card.** The A round left it carrying the source's own lowercase clause;
  that shape is what took the word out of the deck when the owner chose D (`04-qa-r3.md`), because **the
  index has no complete-sentence example for `ladder` in any sense**. The deck now carries `thunder` in
  that slot; the clause is recorded here as the finding, not as a card.
- **The SPEC's seal proof item says "20 cards stamped"** — that is the k-2 count carried into the
  template; this deck has 24 and all 24 were stamped and verified.
- **The previews are outside the repository** (`~/.hacf/vocabcard-hacf/data/proof/OPR.0.6.0.4/`): a
  rendered card carries CC-BY-SA-4.0 Wiktionary text and `REUSE.toml` would annotate a `missions/**`
  file MIT.
- **The sheet cannot be rendered before the seal**, and the refusal is the correct behaviour; the deck
  README says so for the owner.
- **The dispatch's start sha was one commit behind** (`a19b8de` is the slice-09 audit close-out;
  `48c0ed0` is HEAD, and the recorded detail names both).
- **The ref minted by `hyper_spec.py proof` does not hold the artifact** (it snapshots first); the ref
  at this slice's commit, named in the hand-back, does.
