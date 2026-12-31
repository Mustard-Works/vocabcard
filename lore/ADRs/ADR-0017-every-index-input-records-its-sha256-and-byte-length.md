# Every index input records its sha256 and byte length

**Finding:** R-03 (High) - licence strings were operator assertions with no content binding, so a mislabelled archive produced confidently wrong licences in every row.

**Decision:** `sources` gains `sha256` (of the input bytes as delivered), `bytes`, `attribution` and canonical `params_json`. The fetch document repeats the source rows, so a deck build can be traced to the exact archive it read. The digest is recorded, not verified against an upstream constant, because v0.2.0 has none.

**Evidence:** Mission OPR.0.2.0 sections 5.3, 5.5; Red Team R-03.

**Why:** A record that can be compared after the fact is the only defence available when the upstream publishes no digest; asserting a check that was not performed would be worse than none.
