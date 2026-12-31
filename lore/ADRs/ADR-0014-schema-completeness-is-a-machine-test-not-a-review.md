# Schema completeness is a machine test, not a review

**Finding:** R-19 (Low) — "field-by-field review at audit" is a judgment call; a missing enum member
or a renamed field can pass a tired review while every existing test stays green.

**Decision:** One test compares the schema's top-level, `print`, `source_policy`, card and
`provenance` property-name sets and every enum list against a literal copy of the handoff's lists.
Added constraints (`additionalProperties`, `minItems`, `maxItems`, patterns) are expected and do
not fail it.

**Why:** Turns "no additions, no omissions" into a gate instead of a promise.

**Owner:** resolve (mission trade-off log R-19).
