# PROOF - OPR.0.5.0.4 v0.5.0 `vocab-draft` — the human gate and the fail-closed seal

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

[Each Proof contract item, mapped to the artifact that demonstrates it]

## Artifacts

- proof/04-qa.md - qa PASS: Seal gate measured fail-closed on four paths, two of them runs that never started (moved script rc 2, unreadable deck rc 1), and the seal itself stamps the placeholder at rc 0 — the gap §8 states; lint rc 1 plain / rc 0 --allow-draft and never names the field; render_duplex refuses at require_cards; a false allow_agent_draft_examples leaves a drafted card unsealable (validate rc 1, agent_draft_examples_allowed); re-seal --write rc 1 writes nothing, --write --re-approve rc 0; suite 214 passed / 1 skipped.

## Residue / caveats

[What is not covered, and where it is tracked]
