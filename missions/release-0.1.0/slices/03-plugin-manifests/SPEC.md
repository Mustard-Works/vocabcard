---
id: OPR.0.1.0.3
slice: 03-plugin-manifests
mission: release-0.1.0
status: active
stage: wip
verified: "2026-12-31 against scaffold (hyper_scope slice create)"
created: "2026-12-31"
intent: "Make the repository load as a Claude Code plugin, gated by the strict manifest validator."
depends_on: []
hacf_schema: 1
hacf_type: MiniPRD
hacf_status: compiled
node_id: plugin_manifests
parent: vocabcard
hacf_touches: [".claude-plugin/marketplace.json", plugins/vocabcard/.claude-plugin/plugin.json]
hacf_oracle: [[claude, plugin, validate, plugins/vocabcard, "--strict"], [claude, plugin, validate, ".claude-plugin/marketplace.json", "--strict"]]
lore_refs: []
hacf_legacy_source: null
hacf_legacy_order: null
---

# MiniPRD: Claude Code plugin manifests

## Intent

Make the repository load as a Claude Code plugin, gated by the strict manifest validator.

## Covers

US2

## 1. The Confidence Mandate

**Score: 9/10.** The two manifests are transcribed from mission §5.6 and were validated against throwaway copies on Claude Code 2.1.358. Names and descriptions are fixed; `author.name`/`owner.name` come from `git config user.name` at build time. The only variation is a newer CLI changing a warning into an error, which is why the version is recorded.

## Mini-requirements

1. `plugins/vocabcard/.claude-plugin/plugin.json` has `name: vocabcard`, `version: 0.1.0`, `license: MIT`, a `description`, and `author.name` from `git config user.name`.
2. `.claude-plugin/marketplace.json` has `name: vocabcard`, a `description`, `owner.name` from git, and lists `{name: vocabcard, source: ./plugins/vocabcard, description: ...}`.
3. Both files pass `claude plugin validate <path> --strict` with exit 0 on the building host.
4. No `icon` field and no `icon.png`.

## 3. Implementation Plan (Task List)

- [ ] Read `git config user.name`; use it for `author.name` and `owner.name`.
- [ ] Write `plugins/vocabcard/.claude-plugin/plugin.json`.
- [ ] Write `.claude-plugin/marketplace.json`.
- [ ] Run `python3 -m json.tool` on each.
- [ ] Run `claude plugin validate plugins/vocabcard --strict` and `claude plugin validate .claude-plugin/marketplace.json --strict`.
- [ ] Record `claude --version` and the exact commands in the proof.

## 4. The Negative Space (Constraints)

- **DO NOT** run `--profile directory` or add a README/icon to satisfy it; those are v1.0.0.
- **DO NOT** invent an author or owner name; use the configured git name.
- **DO NOT** add an `icon` field pointing at a missing file.
- **DO NOT** let the marketplace and plugin descriptions drift.

## Proof contract

- [ ] `python3 -m json.tool plugins/vocabcard/.claude-plugin/plugin.json` exits 0.
- [ ] `python3 -m json.tool .claude-plugin/marketplace.json` exits 0.
- [ ] `claude plugin validate plugins/vocabcard --strict` exits 0; proof records `claude --version`.
- [ ] `claude plugin validate .claude-plugin/marketplace.json --strict` exits 0.
- [ ] The plugin's name is `vocabcard`, version `0.1.0`, and the marketplace source is `./plugins/vocabcard`.
- [ ] No `icon` field and no `icon.png` exist.

## Source material

- `missions/release-0.1.0/SPEC.md` §5.6
- `docs/handoff/v0.1.0.md` ("Files to Create / Update")

## Intent visual

N/A — non-visual slice.

## Status

- compiled

## Dependencies

- (none)
