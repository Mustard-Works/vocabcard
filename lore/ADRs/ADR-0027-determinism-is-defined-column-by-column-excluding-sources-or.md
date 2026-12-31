# Determinism is defined column by column, excluding sources.origin

**Finding:** R-22 (Low) - the determinism claim was broken by `sources.origin` if the same bytes were named by a different path spelling, and the claim did not say what it compared.

**Decision:** Two builds are equal when every table matches column by column, `sha256` and `bytes` included, with `sources.origin` the single excluded column. The comparison names the columns; a test asserts it.

**Evidence:** Mission OPR.0.2.0 sections 5.3, 5.8 case 5; Red Team R-22.

**Why:** Recording the input path is useful provenance and the same bytes must still compare equal, so the exclusion belongs in the definition of determinism rather than in an accident of comparison.
