# CC-BY-SA 4.0 deck data is the person's exception to the safe list

**Finding:** R-04 (High) — the safe list has no CC-BY-SA 4.0 (share-alike data is research-use by
default), while the handoff mandates CC-BY-SA 4.0 for Wiktionary-derived decks and PDFs.

**Decision:** The person accepted CC-BY-SA 4.0 for deck data. `REUSE.toml` reserves
`plugins/vocabcard/skills/vocab-core/examples/**` as CC-BY-SA 4.0 from v0.1.0, and
`DATA_ATTRIBUTION.md` states the obligation. A separate closest-path block keeps future decks out
of the MIT layer.

**Evidence:** Person answer row `qitem-20261231022216-bde6cb0f1a81b1a0`, `ccbysa-decks: "a"`,
answered 2026-12-31T05:48Z.

**Why:** The handoff is the person's own mandate; recording the exception now prevents a catch-all
MIT block from mislabelling v0.6.0's decks and stops the strict reading from blocking them.
