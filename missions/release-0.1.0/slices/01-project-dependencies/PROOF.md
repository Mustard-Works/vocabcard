# PROOF - OPR.0.1.0.1 Project dependencies and locked gates

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

[Each Proof contract item, mapped to the artifact that demonstrates it]

## Artifacts

- proof/01-qa.md - qa PASS: The four gates (uv sync --locked, ruff check ., ruff format --check ., 3.10 import) exit 0 under the host lock (job=v010-audit-01 rc=0) on d78037e; the diff is exactly pyproject.toml, uv.lock and .gitignore plus framework progress writes.

## Residue / caveats

[What is not covered, and where it is tracked]
