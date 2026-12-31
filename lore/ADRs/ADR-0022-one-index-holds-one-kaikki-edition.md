# One index holds one kaikki edition

**Finding:** R-08 (Medium) - a test presumed an index holding both editions, but `sources(source PRIMARY KEY)` permits one kaikki row and one `--input` builds one edition.

**Decision:** One index holds exactly one kaikki edition; two editions are two files at two paths and `--db` selects. `fetch --edition` defaults to `any` and yields `found: false` against the other edition's index. Multi-edition indices are explicitly unsupported and carried to v0.3.0.

**Evidence:** Mission OPR.0.2.0 sections 5.3, 5.5; Red Team R-08.

**Why:** Adding a composite key and an append mode to serve a test would be more machinery than the product needs; two paths are explicit, and the carry-forward is recorded rather than forgotten.
