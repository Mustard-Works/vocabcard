# The agent-draft policy is enforced by the validator

**Finding:** R-03 (High) — `source_policy.allow_agent_draft_examples` was enforced nowhere: a deck
could carry `example_source: agent_draft` while the policy said `false`, and every v0.1.0 gate
passed it.

**Decision:** `validate.py` emits a structured error at `cards[i].provenance.example_source` when a
card's example is `agent_draft` under a deck that forbids it. Tests cover both directions.

**Why:** The field's only purpose is this gate; SPEC US-004/US-006 and handoff constraint 7 make it
binding, and the human sign-off is the product's trust mechanism. A decorative policy field is
worse than no field.

**Owner:** resolve (mission trade-off log R-03).
