# The exit-code table is the routing contract, and exit 3 is the normal end state

**Decision.** `lint.py` exit 1 means errors only — provenance, licence, the seal (`not approved` or
`hash_mismatch`), a duplicate `n`, and a document that will not load. Ordering and page fill are
**warnings** and live in exit 3, together with the third warning the earlier table omitted, `n_ascending`.
`render_duplex.py` exit 1 is five causes, each with its own artefact and its own re-entry: an unapproved
card and a fit failure go to `vocab-draft`, a print block that cannot be laid out goes to `vocab-restyle`,
and a missing browser or an unloaded face goes to the operator; only the fit failure writes
`fit_report.json`. Exit 3 is named as the ordinary end state for a deck whose card count is not a multiple
of `cards_per_page`, the human decides once at G4, and the acceptance is recorded in the proof's
transcript because no product field exists for it.

**Why.** The version ships the routing table, so a row that can never fire is the version's most expensive
kind of error. Measured: `n` ordering and page fill are appended to `warnings` and cannot produce exit 1,
while four of the renderer's five exit-1 causes write no report at all — so "quote the failing cards from
`fit_report.json`" has nothing to read in four cases, and a print-block refusal was routed to a skill that
owns no print field (R-06, R-07). And `lint.py --strict` exits 3 on the version's own three-word walk by
construction, so a chain that treats 3 as a pass or as a failure misreads its own proof (R-08).

**Cost.** The partial last sheet keeps its warning; suppressing it inside `lint.py` would be a script
change and is out of this version's scope. "Recorded" is a transcript, not a field, and a fresh session
asks again.

**Evidence.** R-06, R-07, R-08 (P1); `lint.py:241–264`, `:302–317`, `:358–361`;
`render_duplex.py:264–283`, `:1011`, `:1088–1089`, `:1104`, `:1111`.
