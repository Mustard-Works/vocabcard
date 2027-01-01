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
when it was shown), the sign-off before the seal, and the seal before G4 and the sheet. Route A — the
sheet after the seal — was the lead's ruling, and the presentation carried twenty per-card previews
instead of a sheet because `render_duplex.py` refuses an unsealed deck and requirement 10 forbids
changing it.

## Artifacts

- proof/03-qa.md - qa PASS: TJ's Option B is quoted verbatim; water and hat take different Simple Wiktionary examples under the same senses, re-linted at 133/369 and 107/369; validate 0, twenty cards sealed with twenty unique hashes all matching, G4 silent, fit_report pass:true on a ten-page sheet with door widest at 201/369.

## Residue / caveats

- **The rendered sheet is outside the repository**
  (`~/.hacf/vocabcard-hacf/data/proof/OPR.0.6.0.3/render/`): it carries Wiktionary text under
  CC-BY-SA-4.0 and `REUSE.toml` would annotate a `missions/**` file MIT. Which licence the rendered
  sheets ship under is the owner's decision; the fix is one REUSE block, which requirement 10 forbids
  here.
- **The budget is a fit claim, not a reading-level claim.** `door`'s definition is thirty words and
  accurate; the deck README says so in the owner-facing sentence.
- **Task 3's box** ("render the sheet and attach it to the batch presentation") is ticked against the
  route-A arrangement — previews at the presentation, the sheet after the seal — not against a
  pre-seal sheet, which the renderer refuses.
- **No other file changed** (requirement 10): this round's diff is `examples/k-2/**` and the slice's
  own tracking files.
