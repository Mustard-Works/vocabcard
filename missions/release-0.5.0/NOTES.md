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
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.7) The renderer is looser than the schema on exactly the two print keys a restyle can break: render_duplex.py accepts cards_per_page 1 and any 2xN grid (":275-277", ":194-201") while the schema floors are 4 and 2x2..2x6. Measured, cards_per_page 3 and grid 2x7 each print or preview at rc=0 and are refused only by validate.py (rc=1). That is why a restyle re-enters review before render, not render alone. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.7) A restyle cannot rescue a fit failure, and a page-size change does not either: the same 451-character card measured overflow_px 130 on letter and 132 on a4, pass=false in both, with a valid fit_report.json and an empty stderr. Changing paper, grid or type scale is never the remedy for a long card; the fit report goes to vocab-draft. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.7) The G4 page-fill line moves with cards_per_page and with nothing else: on the walk deck it reads "week 1: 3 cards leave 1 empty slot(s) at cards_per_page=4" and "week 1: 3 cards leave 3 empty slot(s) at cards_per_page=6", while the letter-to-a4 run reproduced the first line byte for byte. So restyle re-asks after a grid or cards_per_page change and not after a page_size, type_scale or theme change, and that division is measured rather than promised. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.7) Chromium writes A4 into the PDF as 594.96 x 841.92 pt while PAGE_SIZES holds the nominal 595.28 x 841.89 (":148-160", ":149-157"): the page is the deck print.page_size, and the box is the browser quantising it. Do not measure A4 by comparing the PDF box to the CSS constant without a tolerance. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.8) The walk reproduces vocab-draft §9's seal hash for hash: the drafted sentence over beaver stamps f25eded5…, the value the skill printed, so the seal's text is the same text the skill's own transcript recorded. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.8) §5.10 check 2 cannot be satisfied as worded: vocab-render's success hands the PDF to the person (the skill says 'Success is not a successor skill'), and the mission's own §4 chain table row 5 says 'the user (print)'. Five of six step skills name exactly one skill successor; the sixth names none. Recorded as a finding, not edited to read green. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.8) The seal's gap is measurable on the walk's own deck: approval_hash.py --write exits 0 and stamps card 3 against example_sentence '', then validate.py still exits 1. The stamp moves with the text — 91a7d1f7… empty versus f25eded5… drafted — so the empty-example stamp is over text nobody could print. anchors: none
- 2027-01-01 [field-note] (agent:hyper-execute, slice OPR.0.5.0.8) On the walk's 2x2 extra-large letter cell a 352-character definition still fitted (overflow_px 0) and a 417-character one overflowed by 60 px with 0 bytes on stderr; the fit gate is per cell and there is no character limit to cite. anchors: none

## At close: what is built, what is held

**Built.** Seven `SKILL.md` files and the `skill_chain` ledger node, and no product code: every script,
the schema, the templates, the fonts and the mockup are untouched, and §5.10 check 10 is an empty
`git diff` over `scripts/`, `schemas/` and `templates/`. All eight slices are `audited` PASS. The walk
of §5.10 check 6 ran on the staged index — three `k-2` words, one of them the placeholder — and reached
a PDF with `pass: true`, `max_overflow_px=0` and the colophon clearing 0.3255in; review's exit 3 on the
short last week was accepted at G4 and re-run without `--strict`. The chain is prose over scripts that
already existed, so its refusals are the scripts' refusals and its only new artefact is the seven files.

**The placeholder window, stated plainly.** A card may exist in a deck that is **deliberately not yet
printable**: between `vocab-fetch`'s write and the end of `vocab-draft`'s last round the deck carries
`example_sentence: ""` with `example_source: agent_draft`, no seal and no fit report. That is a normal
state of this chain, not a defect. In that window `validate.py` refuses the deck; `lint.py` exits **1**
plainly and **0** only under `--allow-draft`, and never names the field; `render_duplex.py` refuses at
`require_cards`, one check before `require_approved`; and `vocab-draft` may not seal it, because the
seal is permitted only by a `validate.py` run that **ran and exited 0**. The gate is prose:
`approval_hash.py --write` stamps the empty example and exits 0, measured, and making the seal validate
is owed on queue row `qitem-20270101014346-49c08c983d3a8c94`, not done here.

**The text budget is still UNASSIGNED.** v0.5.0 is skills-only and carries no budget text anywhere: no
constant, no floor, no per-field cap, and no code that would enforce one. The **definition length is
OPEN** and the example's **4–18-token window is SETTLED** (v0.3.0 §5.3, and the ranker's scoring rule
reads it). A length rule is not a fit rule: the renderer refuses a card that overflows its cell and
never shrinks the type to rescue one.

**Two replans, two STORYs.** R-14 (`0ba0f8d`, slice `02`) corrected three intake sentences a run of the
script contradicted — the header-only deck's `lint.py` exit, the count of defaults quoted back, and the
label on the ten-word example — and their four mission restatements. R-15 (`c4187f6`, slice `03`) moved
the placeholder's renderer refusal to `require_cards` after measuring it on the walk's own deck, scoped
the two `lint.py` numbers to the decks they were measured on, and fixed four pointers. Both are
PROPOSED as `STORY-0013` and `STORY-0014`; no seat approves lore.

**Held, recorded, not fixed.** §5.10 check 2 cannot be satisfied as worded — `vocab-render` hands the
PDF to the person who prints, so five of the six step skills name exactly one *skill* successor and the
sixth names none, which the mission's own chain table already says. v0.4.0 remains untagged and no tag
for v0.5.0 is decided; nothing in this version depends on either.

## Lore capture

- replans: 2
- stories: STORY-0013, STORY-0014
