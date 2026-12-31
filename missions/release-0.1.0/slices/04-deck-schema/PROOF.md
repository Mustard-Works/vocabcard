# PROOF - OPR.0.1.0.4 Authoritative deck JSON Schema

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

[Each Proof contract item, mapped to the artifact that demonstrates it]

## Artifacts

- proof/01-qa.md - qa PASS: deck.schema.json parses (oracle rc=0); independent both-direction field/enum comparison equals handoff+§5.3; additionalProperties:false on all 5 objects; 4 invariants + R-02/R-13 in description; D4 pattern exempts null (jsonschema 4.26.0); reuse exit 1 with only 3 allow-listed unused texts, 241/241 SPDX; ruff rc=0

## Residue / caveats

[What is not covered, and where it is tracked]
