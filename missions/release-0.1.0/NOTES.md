---
mission: OPR.0.1.0
name: release-0.1.0
created: "2026-12-31"
---

# Notes - release-0.1.0

Context and observations that help the mission but do not change its `SPEC.md` contract or its
`PROGRESS.md` acceptance checklist belong here. `hyper_lore.py note --mission <dir>` appends them.

## Notes

- 2026-12-31 - mission scaffolded.
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.1.0.1) Pillow 13.0.0 requires Python >=3.11, so uv.lock pins Pillow 12.3.0 for the declared 3.10 floor (marker python_full_version < 3.11); both are MIT-CMU. The runtime deps jsonschema and ruamel.yaml resolve on 3.10. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.1.0.1) ruff check . and ruff format --check . walk HACF's installed .agents/ toolchain (272 lint errors, 52 unformatted files, none project code), so pyproject.toml sets extend-exclude = [".agents"]; the proof gates now judge project tracks only. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.1.0.1) No ledger exists at spec/compiled/architecture.yml (mission §5.9 greenfield), so ensure-node (exit 2) and hypergraph_updater --from-diff (exit 1) refuse; no node was invented and /hyper-discover is owed after v0.1.0. anchors: none

## Lore capture

- replans: <filled by the lead at mission close>
- stories: <STORY ids proposed by the scribe, or none>
