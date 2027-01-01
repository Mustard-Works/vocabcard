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
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.3.0.2) Proof-contract conflict (OPR.0.3.0.2): "a two-card deck ... lints with exit 0 and prints nothing" cannot hold under SPEC 5.7 - a two-card week at cards_per_page 4 draws one page_fill warning (2 cards leave 2 slots), and the schema floor for cards_per_page is 4, so no schema-valid two-card deck is silent. Measured: rc=0, zero errors, zero provenance warnings, one true-positive page_fill line. Reported to the lead; not a code defect. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.3.0.2) Lint design (OPR.0.3.0.2): an empty licence string is reported once, as provenance_incomplete; the definition and example licence rules fire only on a non-empty value, so "one line per defect" holds when the licence is blank. The id rule treats a non-null non-string example_id as a contradiction (found boolean/integer), because the pairing clause is about the value, not its type. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.3.0.2) Cross-module confirmation (OPR.0.3.0.2): lint recomputes the real plant card (candidate 0) as bb29f65048cd30df42b5ae9de61c29ccab9bfd31e0d9b0d270606cb2982f7047, the same seal slice 01 recorded - a second, independent witness that the digest is one implementation. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.3.0.2) Amended proof item 4 re-measured (R-30): clause A two-card plant deck (candidates 0, 1) lints --allow-draft rc 0, stdout 0 bytes, stderr exactly the one 79-byte page_fill line naming week 1 and 2 empty slots; clause B four-card week (plant 0, 1, 2 + water 0) is rc 0 with stdout and stderr both 0 bytes. Both decks pass validate.py rc 0, so the warning is a true positive the schema cannot avoid. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.3.0.2) Re-execute state (OPR.0.3.0.2): no product file changed, so hypergraph_updater.py --from-diff b933b9c exits 0 and writes nothing, reporting the four mission files as unmapped; deck_linter keeps the dirty status the failed audit left, and the ledger is absent from this commit for that reason, not by omission. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.3.0.4) Slice 04 cites the decision as mission SPEC "§5.6, §5.12 D2"; in the committed mission, §5.12 D2 is R-08 (the example-term window) and records nothing about norm tables — the decision lives in §1 standing decision 2 and §5.6, and the attribution paragraph cites those two. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.3.0.3) Refusal split does not reproduce: the shipped filter puts 366 of the 3,009 refusals in all-name, 2,553 all-form_of and 90 mixed; the slice's 2,633 "inflected" / 10 "base-form" split is a hand labelling, and 7 of its 10 named base-form words (are, did, got, had, shrunk, swung, were) are now form_of because item 5's verb-be pattern is prefix-anchored. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.3.0.3) The residual redirection family is not reproducible from the tree: the prose rule plus P2-01's examples measures 57 picks (10 the only eligible candidate) against the slice's 75/19; every pick-level histogram (8,868/3,009, 1,886/6,982, margins, tops, example_match) reproduces exactly, so the difference is the family rule, not the contract. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.3.0.3) example_match over eligible candidates measures 15,749 exact and 2,818 inflected; the slice says 15,746 exact. The +3 comes from recording the bare token match on examples outside the window, which item 11 requires; pick-level counts are unchanged. anchors: none
- 2026-12-31 [field-note] (agent:hyper-execute, slice OPR.0.3.0.3) Item 12 orders scoring.band_effects ["edition_warning", "exclusion_eligibility", "content_eligibility"] while the 5.4 sample document sorts it; the build follows item 12's explicit order and leaves the sample as stale prose. anchors: none
- 2027-01-01 [held-decision] (agent:hyper-document, slice OPR.0.3.0) Held, not forgotten: a fifth slice for a fixed per-field definition cap was planned for v0.3.0 and deliberately not dispatched. The owner's later direction of 2026-12-31 is a shared text budget per band with per-field floors rather than a fixed per-field cap, so the cap question is parked pending that shape; the v0.4.0 mission withholds a fixed cap explicitly (OR-1, US10) and no cap exists in the schema, the linter or the renderer. Nothing was built, nothing was dropped silently. anchors: none
- 2027-01-01 [record-correction] (agent:hyper-document, slice OPR.0.3.0.2) Slice OPR.0.3.0.2's loop file (~/.hacf/vocabcard-hacf/loops/hacf-loop-02-deck-linter.md) reads 'Iteration: 1 of 5' after one FAIL and one PASS. The protocol increments on FAIL, so the file is the thing that is wrong, not the protocol: the run was the second iteration and the audit continued a count it did not increment. Recorded here so a later reader does not read the slice as having failed once and passed on the same iteration. anchors: none

## Lore capture

- replans: 6
- stories: STORY-0005, STORY-0006, STORY-0007, STORY-0008, STORY-0009, STORY-0010
