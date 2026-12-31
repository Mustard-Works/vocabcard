# PROOF - OPR.0.3.0.1 v0.3.0 approval seal — ten-field canonical SHA-256 and verified stamping

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

[Each Proof contract item, mapped to the artifact that demonstrates it]

## Artifacts

- proof/01-qa.md - qa PASS: Ten-field seal verified clause by clause (NFC-only, sorted, compact, UTF-8, 64 hex) over 999d6a1..d189fd4; the written bytes are re-read through validate.load_deck and confirmed before os.replace (fail-closed when driven to disagree), the real plant card seals bb29f650..., frozen artefacts are byte-identical to 999d6a1, and the licence gate reads 347/347.

## Residue / caveats

[What is not covered, and where it is tracked]
