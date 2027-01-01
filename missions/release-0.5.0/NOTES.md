---
mission: OPR.0.5.0
name: release-0.5.0
created: "2027-01-01"
---

# Notes - release-0.5.0

Context and observations that help the mission but do not change its `SPEC.md` contract or its
`PROGRESS.md` acceptance checklist belong here. `hyper_lore.py note --mission <dir>` appends them.

## Notes

- 2027-01-01 - mission scaffolded.
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.1) render_duplex.py exit 1 has five causes but only four of them print a stderr line: a fit failure (pass: false) writes fit_report.json and returns 1 at :1011 in silence, so vocab-render must classify it by the artefact and never by a line. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.1) The mission calls it the nine-row mapping (R-11) but §5.6 prints eleven rows — three card-text fields, seven sourcing fields and one pinned pair; nine is the provenance block, not the table, so the reference transcribes all eleven verbatim and keeps the mission name. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.2) vocab-new: data/capacity.json has no row for the custom band, so the intake asks for grid and type_scale and requires an answer there rather than inventing a band default; every other band takes its row. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.3) disambiguate.py exits 1 with a BARE refusal line (no disambiguate.py: prefix) and exits 2 with a prefixed misuse line, so a skill quoting either must check which branch produced it. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.3) render_duplex.py refuses the placeholder deck at require_cards with "card 3 has an empty example_sentence", before require_approved ever runs; the approval line belongs to a deck whose text is complete but unsealed. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.3) lint.py on the unsealed placeholder deck exits 1 for the missing seal and only WARNS about the agent_draft example; it never mentions example_sentence, so it is not a placeholder gate. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.3) The nine-row mapping names eleven rows and not one of them supplies the word field; the candidate field that does is word_display, which the skill states on its own line rather than adding a twelfth row. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.4) Sealing a deck reflows it through ruamel: the 64-char approval_hash lands on a continuation line and an empty example_sentence is written with single quotes. The write still verifies because approval_hash.py re-reads the written bytes with the validator loader before os.replace, so diff a sealed deck as parsed YAML and not as bytes. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.4) approval_hash stdout is the state before writing: on a successful --write --re-approve run it still prints MISMATCH for the edited card while stderr carries the re-approved line and the exit code is 0. A proof that pastes stdout alone reads as a failure that did not happen. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.4) A plain --write on a deck with one edited sealed card exits 1 and leaves the file byte-for-byte unchanged (cmp of before and after), so writes nothing is literal. The re-approve path is the only way the new text gets a seal, and it needs the write flag with it: alone it is usage exit 2. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.5) review.py routing: an empty provenance VALUE is lint exit 1 (provenance_incomplete), not validate exit 1 — validate only refuses a missing key, a bad type, a URL pattern, a real-date failure or an enum; the walk needed a measured provenance diagnostic, so the deck uses a dump date and a URL, both validate-side. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.5) seal coverage measured: the ten sealed fields are the four card text fields plus definition_dump_date/_license/_url, example_id/_license/_source. definition_source, modified, modifications, n and week are OUTSIDE the seal, so renumbering a sealed deck leaves every hash matching and a wrong non-empty definition_source passes validate 0 / lint --strict 0. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.5) lint exit-3 third warning: lint.py emits the agent_draft warning only when approval_hash is null, and the same null is an exit-1 'not approved' error, so under review's --strict (no --allow-draft) that warning always travels with exit 1; it surfaces as the sole exit-3 warning only under --allow-draft --strict, which review never passes. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.5) correction to the first note of this slice: 'review.py' should read 'vocab-review' (no such file as review.py exists); the routing facts in it stand. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.6) A fit failure is the one renderer exit-1 with no stderr line: run_print writes fit_report.json before choosing the exit code and prints the summary on stdout only, so the classifier's first fact is the report's existence, not a line. Measured on the walk deck with card 2 at 451 chars: rc=1, stderr 0 bytes, report pass=false overflow_px=130. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.6) The fit gate is per cell, not a length rule: on the walk deck's letter 2x2 extra-large cell a 294-character definition measured overflow_px 0 and a 451-character one overflowed by 130px, with no character limit anywhere in the renderer or lint. The refusal is measured, not counted. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.6) A print-block refusal writes nothing at all, not even the output directory: require_cards and read_layout run before out_dir.mkdir, so the grid-capacity line leaves no build/ dir to inspect. A dark refusal and a no-browser refusal do write <deck>.html first, because the HTML is written before the theme check and before resolve_browser. anchors: none

## Lore capture

- replans: <filled by the lead at mission close>
- stories: <STORY ids proposed by the scribe, or none>
