# Provenance and policy strings are constrained in the schema

**Finding:** R-06 (Medium) — `definition_url` accepted `javascript:`/`data:` schemes,
`definition_dump_date` accepted anything, licence fields could be empty, and `part_of_speech` could
be empty, so the only gate could not stop a deck whose attribution is blank or whose URL is unsafe
to render.

**Decision:** `definition_url` `^https://`; `definition_dump_date` a `YYYY-MM-DD` pattern plus a
real-date semantic check; `definition_license`, `example_license`, `source_policy.license` and
`part_of_speech` `minLength: 1`; the Wiktextract POS vocabulary is named in `description` but is
not an enum.

**Why:** The printed sheet's attribution (US-009, P0) depends on data the only gate never checked;
tightening now avoids a breaking change later.

**Owner:** resolve (mission trade-off log R-06).
