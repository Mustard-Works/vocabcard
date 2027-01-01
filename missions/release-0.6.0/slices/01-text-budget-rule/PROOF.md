# PROOF - OPR.0.6.0.1 v0.6.0 slice 1 — the text-budget rule in `lint.py`, and the renderer's real split term

## The owner's constant, verbatim

> "Make the promised pair impossible with a four-word definition minimum, or withdraw the promise?:
> A: four-word definition minimum — the promise holds (recommended)"

`tj@external`, `2027-01-01T03:45:36.737Z`, question row **`qitem-20270101033638-0f54922a84088905`**
(answer row `qitem-human-answer-ccf5ce22dadd579f956e`, option `a`; the mission records it as
`definition-floor: "a"`). The constant this slice writes is `DEFINITION_MIN_WORDS = 4` in
`lint.py`. The six per-band maxima are not a second choice: they are the exact minima of the
measured curves, recorded as `exact_min_paired_total` in `data/capacity.json`.

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

**Start `0ed307b2bbc7f13ee82221411c7b6134ca2e320d`** on `feature/v0.6.0` (the dispatch named
`2111c07`; `0ed307b` is the docs commit the lead and scribe made on top of it, and it was HEAD
when this build began). The evidence is `proof/01-qa.md`: one document per proof-contract item,
every command with the exit code observed from the process, the heavy runs through the host
runner.

| Proof contract item | Where it is answered |
|---|---|
| The owner's floor answer, verbatim, with its queue row id, at the head of `PROOF.md` | the section above, and `proof/01-qa.md` §0 |
| `python3 -m pytest tests/test_lint.py tests/test_render_duplex.py` — pasted summary, no failures | §4: 34 passed and 44 passed; the project's full check is `233 passed, 1 skipped` |
| `lint.py` on the fixture deck (exit 0) and on six probe decks, each exit 1 naming its rule | §3: the eight runs, pasted |
| The regenerated refusal log, with the command, the constant set and the predicate behind each denominator; the 127-excluded / 18,919 / 484 reconciliation | §6: the run, the three denominators and the predicates, the `[{}]` rows, and the sentence-counter discrepancy against §5.2 |
| The densified `capacity.json` row count and each band's exact minimum paired total, quoted from the file | §5: 398/353/351/351/390/384 points and 369/281/309/309/293/278 |
| `render.split_rule is lint.split_rule` — the assertion, quoted, and its pass | §7: `identity: True`, and the test that asserts it |
| The compatibility note (US6) and the R-10 carry-forward `qitem` id | §8: the five error classes, the fixture edits, the re-seal route, and `qitem-20270101035611-f1596fc91a2f6932` |

The four tests of §5.1 are two rules about the definition (sentences, floor) and two about the
text with the owner's minimum on top; the renderer's `split_violations` and its pass-gate term
come from the linter's own function object, so the gate and the message cannot drift.

## Artifacts

- proof/01-qa.md - qa PASS: The full check is 233 passed / 1 skipped and eight lint.py runs paste the rule; the four-word minimum and the shared maximum are two rules, 483 senses refuse the minimum, and render.split_rule is lint.split_rule with split.applied true on every report.
- proof/02-qa.md - qa PASS: Auditor re-run: 78 targeted and 233 full pytest pass; the definition minimum and the floor refuse different texts, the split term fails alone at max_overflow_px 0, and the sentence refusals (221/205) were re-derived from the index.
- proof/03-qa.md - qa PASS: REUSE: 546/546 files carry SPDX licence and copyright, missing_copyright_info 0; the only non-compliance is three unused LICENSES texts, untouched by this range.

## Residue / caveats

- **The mission's §5.2 sentence count is not reproduced, and the rule does not change to make it
  so.** The draft counted terminator runs; §5.1 says every non-empty segment is one sentence, and
  the linter implements §5.1. The net effect is +3 refusals on 73,204 (221 against 218, 4 senses
  crossing up and 1 down) and k-2's buildable cell at 400 / 872 against 399 / 871. Reported for
  the lead and the mission's owner; the mission document is not edited here.
- **The six skills still say no length rule exists (R-03).** §5.8's nine edits across
  `vocab-core`, `vocab-draft`, `vocab-fetch`, `vocab-new`, `vocab-render` and `vocab-review` are
  slice 2's work per §5.10, and this slice's `hacf_touches` do not include them. Until slice 2
  lands, the chain can tell a person not to shorten a definition the linter will now refuse, and
  `vocab-draft` does not yet run `lint.py --allow-draft` before the seal (R-02's order). The rule
  exists and gates the renderer; the skills that route to it do not yet name it.
- **R-10's schema gap is carried, not closed** — `qitem-20270101035611-f1596fc91a2f6932`.
- **A rendered deck on a pair the table never measured is refused, by design** (R-06). That makes
  20 of the 25 legal `(grid, type_scale)` pairs unrenderable in v0.6.0 until each is measured; a
  preview on such a deck is refused too.
- **`definition_license` still cannot record a human-authored definition**, and no value was
  invented for it here.
- **The proof runs §5.11 lists beyond the tests** — the one-card re-seal of a 48-card deck and
  one rendered deck per band with `fit_report.json` `pass: true` — belong to the deck slices
  (3–8), whose decks do not exist yet.
