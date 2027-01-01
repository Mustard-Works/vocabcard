# PROOF - OPR.0.6.0.3 v0.6.0 slice 3 — the k-2 starter deck

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

**Start `e791fb6`** on `feature/v0.6.0`; the presented batch was `c8c2048`, and this round starts
there. The evidence is `proof/03-qa.md`, one section per proof-contract item, every command's exit
code read from the process, and the render taken through the host runner.

**TJ chose B**, recorded verbatim as *"Option B"* against
`qitem-20270101042809-766099e3afa14d06` at `2027-01-01T07:48:48Z` (Slack ts `1798789723.404419`):
the 20-card deck is signed off as compliant, and `water` and `hat` take different examples before the
seal. Both replacements are **another Simple Wiktionary sentence under the same sense** — no repair of
the old text, no sentence written by us — so their nine provenance fields are unchanged and neither
card is a human edit. Each new pair was re-linted at its new total before it was written.

| Proof contract item | Where it is answered |
|---|---|
| `validate.py examples/k-2/deck.yaml` exit 0, pasted | §3: rc 0, no output |
| `lint.py --allow-draft` before the sign-off and `lint.py --strict` after the seal, both pasted, the second silent | §3: both rc 0 with no output |
| The owner's batch sign-off, quoted verbatim, with its reference | §1: "Option B", the row, its timestamp and Slack ts |
| `approval_hash.py --write` output: 20 cards stamped, and the verify run showing 20 non-null hashes | §3: 20 `null` lines, then 20 `match`; 20 non-null, 20 unique |
| `fit_report.json` `pass: true`, with the widest card's character total beside B=369 | §4: `pass: true`, ten pages, `max_overflow_px 0`; `door` 201 of 369, margin 168 |
| `examples/k-2/README.md`, quoted, with its licence line and its "fits the cell, not k-2 language" sentence | §5, and the file itself |

The order the slice and the mission fix held: the rule before the human (the batch was lint-silent
when it was shown), the sign-off before the seal, and the seal before G4 and the sheet. Route A —
the sheet after the seal — was the lead's ruling, and the batch went to the owner **as text only**:
the twenty previews had been rendered but were never attached, and the provenance was in the deck and
the builder's hand-back rather than reachable from the presentation. That is requirement 5's failure,
corrected in `proof/03-qa.md` §4 and in the deck README, and the requirement itself was amended at
`30e3178` to say what a presentation must carry.

## Withdrawn for this slice

Mirrored from `SPEC.md:56` and `SPEC.md:76` (`b91fac8`, the second reason restated at `fcd5bb5`) so the two documents can be checked against
each other by eye: struck through, unticked, the same reason and the same tail, binding from slice 04.

- [ ] ~~Render the per-card previews before the sign-off and attach them to the batch presentation;
  render the sheet after the seal, and paste both where the proof looks.~~ **withdrawn for this
  slice** — it was presented before the amendment; recorded in `examples/k-2/README.md` and
  `proof/03-qa.md` §4; binding from slice 04.
- [ ] ~~The owner's batch sign-off, quoted verbatim, with its queue or transcript reference — and the
  previews that preceded it, by path.~~ **withdrawn for this slice** — the sign-off itself is in
  `PROOF.md`; the previews existed, rendered at `2026-12-31T20:26:21-0800` and before the `23:48:48`
  answer, and what the amendment added was the **requirement to attach them**; binding from slice 04.

## Artifacts

- proof/03-qa.md - qa PASS: TJ's Option B is quoted verbatim; water and hat take different Simple Wiktionary examples under the same senses, re-linted at 133/369 and 107/369; validate 0, twenty cards sealed with twenty unique hashes all matching, G4 silent, fit_report pass:true on a ten-page sheet with door widest at 201/369.
- proof/03-qa-r2.md - qa PASS: Iteration 2 corrects two sentences that described a presentation that did not happen: the batch was text only, the provenance was not reachable from it, and the twenty previews were rendered but never attached and came from the pre-replacement deck.
- proof/03-qa-r3.md - qa PASS: Iteration 3 fixes three checked facts: the interval is three and a half hours with both stamps, the provenance citation moves to the batch checkpoint row b03aff74 and the hand-off file, and the withdrawn box's reason matches SPEC.md:76 word for word.
- proof/04-qa.md - qa PASS: Auditor's close: requirement 5 judged against the pre-amendment text, the three corrected facts and four refs checked with --full and git cat-file, REUSE 561/561/561 read last, and the ledger reconciled at starter_decks.

## Residue / caveats

- **The rendered sheet is outside the repository**
  (`~/.hacf/vocabcard-hacf/data/proof/OPR.0.6.0.3/render/`): it carries Wiktionary text under
  CC-BY-SA-4.0 and `REUSE.toml` would annotate a `missions/**` file MIT. Which licence the rendered
  sheets ship under is the owner's decision; the fix is one REUSE block, which requirement 10 forbids
  here.
- **The budget is a fit claim, not a reading-level claim.** `door`'s definition is thirty words and
  accurate; the deck README says so in the owner-facing sentence.
- **Requirement 5 was amended after this deck shipped** (`30e3178`): the batch must carry the cards as
  text **and** as per-card previews, with the nine provenance fields reachable by naming the deck file
  and the artefact that prints them. This deck's presentation did neither of the latter two, which is
  the audit's failure and what this iteration corrects. The slice SPEC's checkboxes are the replan's,
  not this round's, and are left as resolve wrote them.
- **No other file changed** (requirement 10): this round's diff is `examples/k-2/**` and the slice's
  own tracking files.
- **Where the two corrected sentences landed.** They were written in this round's worktree and swept
  into `0773e20` — spec-resolve's replan commit — before this seat committed, so the README, this
  file, `proof/03-qa.md` and `proof/03-qa-r2.md` all arrive there rather than in a commit of this
  seat's own. Nothing about the content is wrong and nothing was rewritten; the attribution is, and
  the two state events plus this note are what this seat's own commit carries.
