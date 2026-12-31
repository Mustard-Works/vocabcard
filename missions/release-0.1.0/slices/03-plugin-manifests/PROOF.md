# PROOF - OPR.0.1.0.3 Claude Code plugin manifests

> A slice is not done until this file maps every `## Proof contract` item of its SPEC.md to
> evidence under `proof/`. Add each C1 artifact with `hyper_spec.py proof`, which writes the
> artifact's header and lists it under "Artifacts"; never place evidence by hand.

## What this proves

Range built: `5588258fb9d363b097cd2e84b5f6e85b7e131fba` (Start, the audit's close-out of slice
02) to the build commit on `feature/v0.1.0`. The product change is exactly the two manifests the
slice names; no other product file is touched.

**The oracle.** `claude plugin validate <path> --strict`, run on the building host. Verifying
CLI: **`claude --version` → `2.1.358 (Claude Code)`**.

Exact commands and exit codes:

```text
python3 -m json.tool plugins/vocabcard/.claude-plugin/plugin.json   → exit 0
python3 -m json.tool .claude-plugin/marketplace.json                → exit 0
claude plugin validate plugins/vocabcard --strict                   → exit 0
claude plugin validate .claude-plugin/marketplace.json --strict     → exit 0
```

`author.name` and `owner.name` are `graymustard`, read from `git config user.name` at build time
(not hardcoded from history).

**Proof contract, item by item** (all boxes ticked in SPEC.md):

1. `python3 -m json.tool plugins/vocabcard/.claude-plugin/plugin.json` → exit 0.
2. `python3 -m json.tool .claude-plugin/marketplace.json` → exit 0.
3. `claude plugin validate plugins/vocabcard --strict` → exit 0; the proof records
   `claude --version` = `2.1.358 (Claude Code)` above. The validator prints one **plugin
   directory** warning, `ICON_MISSING` (no `icon` field and no `icon.png`/`icon.svg`). It is a
   *plugin directory* check, which the tool states "do not change the result below"; the
   manifest validation passes with `--strict`. The slice's negative space and R-10 forbid an
   icon in v0.1.0, so the warning is expected, not a defect.
4. `claude plugin validate .claude-plugin/marketplace.json --strict` → exit 0.
5. `plugin.json` carries `name: vocabcard`, `version: 0.1.0`, `license: MIT`; the marketplace
   entry is `{name: vocabcard, source: ./plugins/vocabcard}`.
6. No `icon` field in either manifest (`grep '"icon"'` finds nothing, exit 1) and no
   `.claude-plugin/icon.png` or `icon.svg` on disk.

**Project full check** (protocol's per-slice rule; heavy commands through the host runner):

```text
job=v010-manifests-03-ruff    rc=0   (uv run ruff check . → "All checks passed!")
job=v010-manifests-03-fmt     rc=0   (uv run ruff format --check . → 52 files already formatted)
job=v010-manifests-03-sync    rc=0   (uv sync --locked → checked 18 packages)
job=v010-manifests-03-pytest  rc=0   (uv run pytest → collected 0 items; tests land in slice 5)
job=v010-manifests-03-reuse   rc=1 by contract (reuse 6.3.0; see residue)
```

**Licence coverage of the new paths.** `reuse lint` reports `Missing licenses: 0` and
`Files with license information: 239 / 239` (was 236; the three new paths are the two manifests
plus this round's progress records). The new `plugins/**` and `.claude-plugin/**` files fall
under the existing MIT / `2026 VocabCard contributors` annotation groups, so no `REUSE.toml`
block was added. `Unused licenses:` is unchanged — the same three reserved texts
(`CC-BY-4.0`, `CC-BY-SA-4.0`, `CC0-1.0`) — so no new unused text appeared.

**Ledger steps** (the ledger is absent by design; lead note 2026-12-31; slice-02 ruling D4):

```text
python3 .agents/scripts/hyper_ledger.py show plugin_manifests            → exit 2 (usage; show takes no positional id)
python3 .agents/scripts/hyper_ledger.py ensure-node --from-spec … --dimension Module
                                                                          → exit 2 (no ledger at spec/compiled/architecture.yml)
python3 .agents/scripts/hypergraph_updater.py --from-diff 5588258 --apply --slice OPR.0.1.0.3 --json
                                                                          → exit 1 (CRITICAL: Hypergraph not found at spec/compiled/architecture.yml)
```

`init` was not run and `--apply` was not forced; no node was invented.

## Artifacts

No C1 artifact yet. This round's evidence is the validator run recorded above; the slice's `qa`
artifact is the audit's, written with `hyper_spec.py proof` when the slice is judged.
- proof/01-qa.md - qa PASS: claude 2.1.358 plugin validate --strict exits 0 on both manifests (ICON_MISSING is a plugin-directory warning the tool says does not change the result); json.tool, uv sync --locked, ruff check and ruff format --check exit 0; reuse exits 1 by contract with only the three allow-listed unused texts and 239/239 files carrying both SPDX fields.

## Residue / caveats

- **The `ICON_MISSING` warning is deliberate.** It is emitted by the plugin-directory check, not
  the manifest check, and does not change the exit code. Supplying an icon is a v1.0.0 deliverable
  (mission §5.6, R-10); a newer CLI that promoted this warning to a manifest error would change
  the gate's result, which is why the CLI version is recorded.
- **pytest collects no tests**, by design: `tests/` holds only `.gitkeep` files until slice 5
  adds `tests/test_schema.py`. This is not a passing test run; it is an empty collection, and the
  slice's proof contract does not depend on it.
- **The ledger is absent**, so the node `plugin_manifests` is not registered and the blast radius
  is not flagged. Slice 01 (D4) and slice 02 already ruled this; the ledger arrives with
  `/hyper-discover` after v0.1.0.
- **The `reuse` exit 1** is the slice-02 allow-list contract, not a defect: the three reserved
  licence texts remain unused, every other criterion is zero, and all 239 linted files carry both
  SPDX fields.
