---
mission: OPR.0.2.0
name: release-0.2.0
created: "2026-12-31"
---

# Notes - release-0.2.0

Context and observations that help the mission but do not change its `SPEC.md` contract or its
`PROGRESS.md` acceptance checklist belong here. `hyper_lore.py note --mission <dir>` appends them.

## Notes

- 2026-12-31 - mission scaffolded.
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.2.0.1) The slice-01 proof "git check-ignore --no-index -q /tmp/x.sqlite exits 1" cannot pass: git refuses any absolute path outside the worktree with exit 128 ("is outside repository"). Non-matching in-repo paths are what exit 1; outside-repo paths are never consulted. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.2.0.1) hyper_ledger.py ensure-node --from-spec on slice 01 skipped DATA_ATTRIBUTION.md ("owned by reuse_licensing") and wrote project_dependencies for pyproject.toml: the attribution edit flags reuse_licensing in the blast radius, not the slice node. .gitignore is mapped to no node and was not reported unmapped. anchors: none
- 2026-12-31 [field-note] (agent:resolve, slice OPR.0.2.0.4) Slice OPR.0.2.0.4 revised before execute reached it: --download is source-keyed with a recorded URL/licence read-date table, not an operator-supplied --url. Mission 5.9, US9, 6-8 and ADR-0028 updated after re-reading draft revision 42a4cfd, which post-dated the copy this seat first read. anchors: ADR-0028

## Lore capture

- replans: <filled by the lead at mission close>
- stories: <STORY ids proposed by the scribe, or none>
