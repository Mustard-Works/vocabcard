# A resolved word with no example is an in-deck placeholder, and the seal is fail-closed on validate

**Decision.** `vocab-fetch` writes a card for a word the fallback left exampleless with
`example_sentence: ""`, `example_source: agent_draft`, `example_id: null` and `example_license` equal to
the deck's `source_policy.license`. The deck is deliberately schema-invalid until `vocab-draft` fills the
sentence, and that window is bounded to steps 2–3 of the chain: no seal, no fit report and no PDF may be
produced from it. The seal is permitted only by a `validate.py` run that **ran and exited 0** — a
non-zero exit, a usage exit, a crash or signal, a timeout, a missing or unimportable script, and a deck
that will not load all refuse it.

**Why.** The deck has no state for "resolved word, example not yet chosen": an empty
`example_sentence` fails the schema, the fetch document's `needs_agent_draft` marker is rejected as an
additional property, and no `example_source` value means "none" (R-02, measured). A schema change would
buy a transient state with a versioned change to a frozen, audited contract; a side work list would add
a second record that can drift from the deck; drafting at fetch time would put the sentence before the
definition the human edits at G3. The placeholder needs none of those.

**Cost, stated plainly.** The closure is prose, not code. Measured: `approval_hash.py --write` on a
placeholder deck exits 0 and stamps it, and `lint.py --strict` on the sealed result exits 3 without
mentioning the field at all. Only `validate.py` refuses it, at every stage. Making the seal call the
validator is the structural fix. That script is owned by v0.3.0, which is closed and audited, so the
change cannot be made in place; it needs its own slice in a later version. It is **owed, not done**, and
carried by queue row `qitem-20270101014346-49c08c983d3a8c94`. Until it lands
the mission must not read as if the seal enforces the schema.

**Evidence.** R-02 (P0); the lead's decision of 2027-01-01 (option C with the validate-gated seal and the
bounded window); this pass's measurements of validate, lint and the seal on a placeholder deck.
