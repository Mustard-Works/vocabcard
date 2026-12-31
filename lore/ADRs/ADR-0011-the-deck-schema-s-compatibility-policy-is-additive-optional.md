# The deck schema's compatibility policy is additive-optional

**Finding:** R-13 (Medium) — every object is strict and the deck has no version field, so a later
field addition or required field would break decks users already authored, with no version marker
to migrate by.

**Decision:** New fields are optional; removal, renaming or enum narrowing requires a schema version
and a migration; the schema `description` states this policy. No top-level `deck_version` is added
in v0.1.0; it arrives with the first breaking change.

**Why:** "Every reader ships in this repository" is true for one release, not across releases.

**Owner:** resolve (mission trade-off log R-13).
