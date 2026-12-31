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
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.1.0.1) ruff check . and ruff format --check . walk HACF's installed .agents/ toolchain without the exclusion: under the shipped pyproject.toml rule set they report 34 lint errors in 2 files and 2 files that would be reformatted (none project code), so pyproject.toml sets extend-exclude = [".agents"]; the proof gates now judge project tracks only. Corrected at mission close: the note first said 272 lint errors and 52 unformatted files, which do not reproduce under the locked ruff 0.17.8 with this project's rule set; those figures came from a different config (ruff's default line length 88). anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.1.0.1) No ledger exists at spec/compiled/architecture.yml (mission §5.9 greenfield), so ensure-node (exit 2) and hypergraph_updater --from-diff (exit 1) refuse; no node was invented and /hyper-discover is owed after v0.1.0. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.1.0.2) REUSE.toml applies the LAST matching [[annotations]] block, so the Apache-2.0 .agents/schemas/openrig/** block must follow the broader .agents/** MIT block; reuse lint --json confirms Apache-2.0 on all eight openrig files. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.1.0.2) The five LICENSES texts came from reuse download (SPDX license-list-data), not from the local copies: the openrig NOTICE body and .claude/plugins/openrig-core/LICENSE are two wording revisions of Apache-2.0 and neither matches the canonical SPDX text byte for byte. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.1.0.2) reuse 6.3.0 fails lint on unused licence texts: CC-BY-4.0, CC0-1.0 and CC-BY-SA-4.0 have no v0.1.0 file (examples/ is empty by contract, and the data dumps are never committed), while REUSE 3.3 normative text only requires a Licence File for every licence that IS used. All 236 covered files carry both fields; the slice requires the five texts anyway, so the exit-code item is handed back for a ruling. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.1.0.2) Mission 5.7 path-group table omits README.md, media/** and DATA_ATTRIBUTION.md (LICENSE is a covered-file exclusion), so they are annotated MIT / 2026 VocabCard contributors in the product group, as the slice task list directs for paths lint reports. media/ are the kernel assets named in activeContext.md. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.1.0.2) R-21 re-execute at Start 14f6a05: the amended allow-list gate holds unchanged - reuse 6.3.0 exit 1, Unused licenses only CC-BY-4.0, CC-BY-SA-4.0 and CC0-1.0, every other SUMMARY criterion zero, 236/236 files with both SPDX fields; LICENSE, LICENSES/**, REUSE.toml and DATA_ATTRIBUTION.md are byte-identical to fadb60c, so no product file needed a change. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.1.0.3) On claude 2.1.358, claude plugin validate <plugindir> --strict emits ICON_MISSING as a plugin-directory warning that the tool says does not change the result; the manifest gate still exits 0. The icon is a v1.0.0 deliverable (R-10). anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.1.0.3) The new plugins/** and .claude-plugin/** manifests fall under the existing MIT / 2026 VocabCard contributors REUSE annotations: reuse lint counted 239/239 licensed files after the build, Missing licenses 0, same three reserved unused texts; no REUSE.toml block needed. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.1.0.4) The deck schema is inline (no $defs) so slice 05's R-19 completeness test can compare property sets literally; JSON Schema pattern is ignored on null, so approval_hash type [string,null] + pattern enforces 64-hex only when a string is present. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.1.0.5) ruamel.yaml 0.19.1 raises DuplicateKeyError with the offending value raw (control characters included) in args[2] and a suppression note in str(); validate.py emits args[2] so the (document) line stays one concise line and the escaper neutralises the value. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.1.0.5) The 1000-alias cap is counted with YAML.scan AliasToken before load (same pinned loader), so an alias flood is refused without constructing it; jsonschema messages already repr-escape their values, but the one-line escaper still runs on every path and message as R-17 requires. anchors: none

## Lore capture

- replans: 1
- stories: STORY-0001
