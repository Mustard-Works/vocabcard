---
mission: OPR.0.3.0
name: release-0.3.0
created: "2026-12-31"
---

# Notes - release-0.3.0

Context and observations that help the mission but do not change its `SPEC.md` contract or its
`PROGRESS.md` acceptance checklist belong here. `hyper_lore.py note --mission <dir>` appends them.

## Notes

- 2026-12-31 - mission scaffolded.
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.3.0.1) The per-card line numbers by deck position (cards[i]+1), not by the card n field: a malformed card still has a name, and n may repeat. Documented in the module docstring; recorded for the auditor to rule on. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.3.0.1) --write also prints the per-card stdout line, so SPEC 5.8 case 6 "reported match" is the same line as default mode; stderr carries only stamped/re-approved announcements. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.3.0.1) Loader __code__ identity requires one module object: two spec_from_file_location loads of validate.py produce distinct code objects, so approval_hash registers validate in sys.modules by name and returns the cached module on a second ask. A copy of load_deck still fails the assertion. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.3.0.1) Measured, R-23: --write on a CRLF deck re-emits LF only (49 CRLF -> 0, 51 LF) and drops redundant quotes ("3-5" -> 3-5, "plant" -> plant); 1465 -> 1414 bytes. Parsed values unchanged; the second run reports match. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.3.0.1) A read-only deck directory fails at mkstemp with EACCES before a temp file exists, so the fail-closed path leaves no residue and the deck sha256 is unchanged (measured). anchors: none

## Lore capture

- replans: <filled by the lead at mission close>
- stories: <STORY ids proposed by the scribe, or none>
