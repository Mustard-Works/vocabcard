# Attribution is a stored per-source string, and OEWN names both parties

**Finding:** R-06 (High) - OEWN owes attribution to the Open English WordNet team and Princeton WordNet, and no field in the fetch contract could carry it, so v0.5.0 would lose the obligation.

**Decision:** `sources.attribution` holds the exact credits string per source and is emitted on every `definition` and `example`. The OEWN string names both parties; the Tatoeba string is a courtesy credit; the Wiktionary string names contributors and kaikki.org's extraction. `deck.schema.json` is unchanged; v0.4.0's footer consumes the strings.

**Evidence:** `DATA_ATTRIBUTION.md` (OEWN two-party obligation) and mission OPR.0.2.0 section 5.6.

**Why:** The obligation exists now and the carrier must exist before the version that prints it, or the later stage has nothing to copy.
