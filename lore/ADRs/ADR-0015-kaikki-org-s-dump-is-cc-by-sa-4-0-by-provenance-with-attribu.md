# Kaikki.org's dump is CC-BY-SA 4.0 by provenance, with attribution

**Finding:** R-01 (Blocker) - the draft's 'nothing asserted' answer had no implementable form: `sources.license` is NOT NULL and `definition_license` is `minLength: 1`, so every possible string either asserts a licence or is schema-invalid.

**Decision:** The person chose CC-BY-SA 4.0 by provenance, with attribution. The index stores `CC-BY-SA-4.0` in `sources.license` and emits it as `definition.license`; the string lives in one constant, `KAIKKI_LICENSE`, which names the person's row id. `sources.attribution` and `definition.attribution` carry the credits owed to Wiktionary contributors and kaikki.org's extraction. Nothing infers a licence from a path or a name.

**Evidence:** Person row `qitem-20261231070722-e98b036d505d83f7`, `kaikki-licence: "a"` - "CC-BY-SA 4.0 by provenance, with attribution (recommended)", answered 2026-12-31T07:12Z.

**Why:** The decision makes the blocker vanish by choosing the answer that has an implementation, and keeps the assertion in exactly one auditable place instead of scattering it through the parser.
