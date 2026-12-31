# No nullable column sits in the index's unique key

**Finding:** R-04 (High) - SQLite treats NULLs as distinct, so `UNIQUE (word, edition, pos, etymology_number, sense_index)` did not hold when `etymology_number` was NULL, and duplicate senses survived.

**Decision:** `etymology_number INTEGER NOT NULL` with `-1` meaning 'the dump gave none'; the lookup maps `-1` back to JSON `null`. `sense_index` is assigned by the builder over `(word, edition, pos, etymology_number)`, never trusted from the dump, and the dump's own value is kept in `dump_sense_index` so nothing is silently discarded.

**Evidence:** Mission OPR.0.2.0 section 5.3; Red Team R-04.

**Why:** A key that cannot contain NULL holds by construction rather than by a documented hope, and keeping the dump's index means a later version can still tell the two apart.
