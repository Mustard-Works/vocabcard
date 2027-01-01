# PROOF - OPR.0.6.0.7 v0.6.0 slice 07 — the college starter deck

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

**Start `188ba54`.** Requirements 1–5: the 40-card college deck built through the chain, silent under the
rule at B=293, presented as one batch with its per-card previews and its provenance reachable by path — and
with **every example attributed to the surface it came from** (28 from the definition's own sense row, 12
from the word-keyed table). **Nothing is sealed**; the seal, verify, G4, sheet and README wait on the owner.
`proof/07-qa.md` carries the pair table, the rule run, the preview paths, the surface attribution, fourteen
flagged cards and the blast radius.

| Proof contract item | State |
|---|---|
| `validate.py examples/college/deck.yaml` exit 0, pasted | **done** — §2, rc 0 with no output |
| `lint.py --allow-draft` before the sign-off and `lint.py --strict` after the seal, both pasted, the second silent | **half** — the `--allow-draft` run is silent; G4 needs the seal |
| The owner's batch sign-off, quoted verbatim, with its reference — and the previews that preceded it, by path | **pending** — the previews exist (§3); the sign-off is TJ's |
| `approval_hash.py --write` output, and the verify run showing non-null hashes | **pending** |
| `fit_report.json` `pass: true`, with the widest card's character total beside B=293 | **pending** — the widest today is `empirical` at 223 of 293 |
| `examples/college/README.md`, quoted, with its licence line and its "fits the cell, not college language" sentence | **pending** |

**Round 2 closes the slice.** TJ answered `a` at `2027-01-01T10:52Z` on
`qitem-20270101105259-19efbd0f5fed3a91`, and `proof/07-qa-r2.md` carries the five reselections with their
sense ids, the nine named as unfixable by any source row (one follow-up question, not nine), the first seal
on 40 cards with 40 of 40 matches, G4 silent, and the sheet's own figures: `pass: true`, `pages: 10`,
`colophon_clearance_in: 0.2422` against the report's `0.2` floor, `empirical` widest at 223 of 293. The batch
is `present_deck.py`'s stdout — 40 lines — and supersedes a hand-typed presentation that carried 41 lines
for 40 cards. **Each hash belongs to one deck state**: `c87cf0a` (the batch) `cd341dfb…`, `21943b5` (after
the five fixes) `46629bd2…`, `31f91d1` (after the nine swaps, this deck) `eaf6c99e…`; the record round
corrected an earlier line that attached `46629bd2` to "the batch".

**Round 3 closes the nine.** TJ answered `A` at `2027-01-01T10:58Z` on
`qitem-20270101105816-d4a766fc3670df69`, and `proof/07-qa-r3.md` carries the nine swaps verified
independently of the dispatch (sense ids, example surfaces, no duplicates), the word list moved in place,
a **pre-check that proved only the nine `n` values would move before `--re-approve` ran**, the re-seal
(9 stamped, 31 untouched, 40 verify), G4 silent, the sheet's own figures (`pass: true`, 8 pages after the page-division fix,
`colophon_clearance_in: 0.2448` against the report's `0.2` floor, `qualitative` widest at 225 of 293), and
the generated presentation — 40 lines, sha256 `eaf6c99e…`.

**Round 4 restores the contract's page division.** The deck was 8 cards a page over 5 weeks under a 2x5
grid; it is now **10 a page over 4 weeks**, as the slice intent, its Confidence Mandate and mission §5.7 fix.
`proof/07-qa-r4.md` carries the print block before and after, the check that **no approval hash moved** (forty
stored values diffed and forty digests recomputed), G4 silent, the sheet re-rendered at **8 pages / 4
sheets** with `qualitative` widest at 225 of 293, and `present_deck.py` still printing 40 lines and
`eaf6c99e…` — the check that the card list itself did not change.

## Artifacts

- proof/07-qa.md - qa PASS: Forty college cards through the chain, validate 0 and lint --allow-draft silent at B=293 with empirical widest at 223, forty previews before the sign-off, and every example attributed to its surface - 28 from senses.examples_json, 12 from the word-keyed table, none unattributed. Fourteen odd-reading cards are flagged by shape, from derivative's sense mismatch to induction's circular gloss and four source-grammar defects; nothing sealed.
- proof/07-qa-r2.md - qa PASS: TJ's 'a' is quoted verbatim; five cards fixed by selection with sense ids 44145/13008/63609/4047/31776, nine named as unfixable by any source row for one follow-up question, a first seal stamping forty cards, forty matches, G4 silent, and a sheet gating true (ten pages then, eight after the page-division correction) with empirical widest at 223/293. The presentation is present_deck.py stdout after the five fixes (21943b5), 40 lines, sha256 46629bd2.
- proof/07-qa-r3.md - qa PASS: TJ's 'A' is quoted verbatim; nine swaps verified independently of the dispatch with sense ids and example surfaces, the word list moved in place, a pre-check proved only the nine n values would move before --re-approve ran (9 stamped, 31 untouched, 40 verify), G4 silent, the sheet gating true on eight pages (the page division corrected in the record round) with qualitative widest at 225/293, and the batch is present_deck.py stdout, 40 lines, sha256 eaf6c99e.
- proof/07-qa-r4.md - qa PASS: The page division returns to the contract: cards_per_page 10 and weeks 1-4 under the 2x5 grid, with twenty stored hashes and forty recomputed digests showing nothing moved, G4 silent, and the sheet re-rendered at eight pages and four sheets, qualitative widest at 225/293. present_deck.py still prints 40 lines and eaf6c99e.
- proof/08-qa.md - qa PASS: Auditor's close: the college deck is 10 cards a page over 4 weeks (4 sheets, 8 pages, every 2x5 cell filled, no empty row), no approval_hash moved, present_deck.py still eaf6c99e, G4 silent, REUSE 587/587/587, starter_decks clean with five decks.

## Residue / caveats

- **Fourteen of the forty cards pass the rule and read oddly**, grouped by shape in `07-qa.md` §5: a wrong
  sense (`derivative`), a figurative fragment (`threshold`), a circular gloss and fragment (`induction`), four
  fragment examples, four source-grammar or punctuation defects (`caveat`, `substantiate`, `synthesis`,
  `pragmatic`), two loose glosses (`pedagogy`, `validity`), a mis-tagged part of speech (`underlying`) and a
  four-word example (`taxonomy`). The sign-off is where fixes are chosen; a few may need a word swap, which
  is the owner's call.
- **Every example is attributed to its surface** — sense row or word-keyed table — because the two are
  different provenance and the dispatch asked for them separately.
- **The previews are outside the repository**; the sheet cannot precede the seal.
- **The ref minted by `hyper_spec.py proof` does not hold the artifact** (it snapshots first); the ref at
  this slice's commit does.
