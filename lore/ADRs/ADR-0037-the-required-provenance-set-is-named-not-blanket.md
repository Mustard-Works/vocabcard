**Decision.** The required-provenance set is **named**, not blanket. Always non-empty: `definition_source`, `definition_dump_date`, `definition_url`, `definition_license`, `example_source`, `example_license`. `example_id` must be a non-empty string for `tatoeba-cc0` and `oewn-2026` and `null` for `wiktionary` and `agent_draft`; `modifications` is checked only when `modified` is true.

**Why.** The blanket rule — "a provenance string is empty after `strip()`" — flagged `example_id: null` and `modifications: ""`, both schema-legal and both written by `fetch_word.py` on every unmodified card, so a clean deck built by the v0.2.0 chain failed lint on **every** card. Pairing `example_id` with `example_source` is the finding the schema cannot make: a `wiktionary` card carrying a non-null id is schema-legal and provenance-false.

**Consequence.** A test lints a deck shaped exactly like `fetch_word.py`'s output and requires silence, so the false-positive class cannot return unnoticed.
